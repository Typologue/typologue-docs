# 运行时与跨平台交付

Typologue 将分句分词、词典检索、SQLite 持久化、离线推理与音频合成全部收敛进单一 Rust 库（`typologue`），使 Web 与 Flutter 两套前端保持为纯粹的界面展示与交互层，从而在桌面原生窗口、移动端安装包与本地浏览器模式之间直接复用同一份前端构建产物。

## 原生窗口与桌面浏览器守护进程双形态

在 `app/src-tauri/Cargo.toml`（Rust 2024 Edition，最低编译器版本 `1.88`）中，通过 Cargo Feature 从同一核心库编译出两类可执行程序：

- 原生应用 `typologue`（默认开启 `desktop-shell`）：集成 `Tauri v2`（Linux 下绑定 `gtk = "=0.18.2"`），将编译好的前端静态资源打包进系统 WebView 窗口，直接在进程内调用 Rust 函数，无网络传输开销。
- 本地无头守护进程 `typologue-daemon`（`--no-default-features --features daemon-cli`）：剥离 Tauri 与桌面图形库依赖，仅保留核心引擎与标准输入输出上的按行 JSON-RPC 通道（`app/src-tauri/src/bin/typologue-daemon.rs`），供无图形库环境与浏览器模式使用。

在桌面便携浏览器包中，轻量 Node.js 启动链（`app/scripts/browser-launcher.mjs` -> `browser-server.mjs` -> `browser-engine.mjs` -> `browser-socket.mjs`）承担本地宿主职责：

```mermaid
sequenceDiagram
  participant User as 桌面浏览器
  participant Server as browser-server.mjs (127.0.0.1)
  participant Bridge as browser-bridge.js
  participant Daemon as typologue-daemon (stdio JSON-RPC)

  Server->>Daemon: 指定 data_dir 与 pack_dir 拉起子进程
  User->>Server: GET /?token=<一次性随机令牌>
  Server-->>User: 返回 HTML 与 browser-bridge.js
  Bridge->>Bridge: 将 URL 中的令牌移入标签页 sessionStorage
  Bridge->>Server: POST /api/invoke（校验 X-Typologue-Token 与 Origin）
  Server->>Daemon: 写入带递增 id 的 JSON-RPC 请求行
  Daemon-->>Server: 输出 JSON-RPC 响应或异步通知
  Server-->>Bridge: 返回 JSON 结果或通过 WebSocket 推送事件
```

- 一次性启动令牌隔离：`browser-bridge.js` 在首屏加载时立即把 URL 中的随机令牌转存至当前标签页的 `sessionStorage` 并清理地址栏，防止令牌残留在浏览器历史记录或 `Referer` 请求头中。
- 严格的回环与源站限制：`browser-server.mjs` 仅监听 `127.0.0.1` 随机端口，强制核验 HTTP `Origin` 与 WebSocket 握手头，拦截超大请求体与越权静态路径访问（由 `app/scripts/browser-server.test.mjs` 覆盖测试）。
- 异步通知与请求响应解耦：`browser-engine.mjs` 按递增请求 ID 关联响应，避免长耗时解读或资源导入期间主动推送的事件打乱普通调用返回值。

## 对前端透明的 `EngineBridge`

Web 前端在 `app/web/src/bridge.ts` 中调用 `window.__TAURI__.core.invoke`，Flutter 前端在 `app/flutter/lib/bridge.dart` 中通过 JS Interop 绑定同一全局接口；浏览器模式下则由 `browser-bridge.js` 在业务脚本启动前注入签名完全一致的同名接口。前端业务代码无需区分当前运行在原生窗口还是浏览器中，无头 Chrome 端到端测试与截图采集也因此可以直接驱动真实守护进程完成。

## 构建元信息注入与三仓独立流水线

- 编译期版本信息：`app/src-tauri/build.rs` 通过 `git rev-parse --git-dir` 动态定位仓库 `.git` 目录，在编译阶段将 Git 提交哈希、时间戳、标签、工作区洁净状态、编译器版本、目标三元组及最低 ABI（如 Linux `GLIBC_2.34`）写入独立编译常量，由引擎拼装为只读 `BuildInfo` 供 `library` 查询与问题排查。
- 零外部语料编译依赖：`typologue-app` 仅依赖仓库内 `app/shared/` 下的界面文案、默认配置、IPA 音标字体、`KanjiVG` 汉字部件及基础罗马音规则表；未安装外部语言包时，桌面与移动全平台（含未打包 `assets/pack` 时的 Android `StarterPack.kt`）均以 `Pack::empty`（`typologue-empty`）干净启动，所有 `.typopack` 语言包与模型归档均独立维护于 `typologue-resources`。
- 双前端五平台自动构建：统一入口 `app/scripts/build.mjs` 与 `app/scripts/build-platform.mjs` 支持 `npm run build -- web|flutter [--browser | --android | --ios | --no-bundle]`（浏览器包采用相对路径调用 `tar`，避免 Windows `D:\` 盘符被 GNU `tar` 误识别为远端主机）。GitHub Actions 流水线（`app/.github/workflows/build.yml`）锁定 Node `22.15.0`、Rust `1.100.1`、Flutter `3.50.2`、Java `17`、Android SDK `36` / Build-Tools `35.0.0` / NDK `30.0.16248370` 与 Xcode `16.2`，自动执行测试并产出带前端后缀的五大平台安装包（`*.deb`、`*.dmg`、`*-setup-*.exe`、已签名 `*.apk`、未签名 `*.ipa` 与 `Typologue-browser-*.tar`）。

### Linux `x86-64`：Ubuntu 22.04 `glibc 2.35` 兼容链接

若直接在滚动更新的新版 Linux 开发机上链接系统 `libc`，生成的二进制将无法在 Ubuntu 22.04 LTS 上启动。工程通过 `app/scripts/relocate_linux_sysroot.py` 与 `app/scripts/linux-sysroot-cc.sh` 支持重定位的 Jammy sysroot 交叉链接；打包后使用 `readelf --version-info` 检查全部 `GLIBC_*` 符号版本上限不超过 `2.35`（实测最高为 `GLIBC_2.34`），并通过 Jammy 动态链接器校验依赖解析。

### Android `ARM64` 与 iOS `ARM64` 打包细节

- Android 15+ 16 KiB 页对齐与 APK 签名：`app/src-tauri/build.rs` 按目标架构静态链接可选移动端推理、语音与句译库，打包时经 `llvm-strip` 去除调试符号，以 `ZIP_STORED` 未压缩方式写入 `lib/arm64-v8a/libtypologue.so` 并满足 16,384 字节 `PT_LOAD` 段对齐；CI 流水线在构建完成后通过 `apksigner`（v1/v2/v3，优先使用仓库签名密钥，未配置时生成 PKCS#12 证书签名并校验）输出可在 Android 11+ 设备直接安装的 `.apk`。
- Flutter WebAssembly 启动探测：Android Flutter 启动页在加载 CanvasKit 渲染器前先检测当前系统 WebView 是否允许编译 WebAssembly；若旧版系统组件受限，则直接展示内置的本地化 WebView 更新提示，避免白屏闪退。
- iOS XcodeGen 框架去重：`app/src-tauri/tauri.ios.conf.json` 仅声明应用额外依赖的系统框架（`AVFAudio`、`GameController`、`Network`、`UniformTypeIdentifiers`），不重复声明 Tauri XcodeGen 模板已内置的 `Security`、`UIKit`、`WebKit`、`Metal` 等框架，生成供本地 Xcode 签名或侧载使用的未签名 `arm64` `.ipa` 归档。

### 分平台宿主适配模块

底层平台差异隔离在 `app/src-tauri/src/platform/` 下，按系统拆分为文件选择器与原文件防误删身份核验（`windows/file_id.rs`、`ios/document.m`、`android/host.rs`）、按需热启动 `llama-server` 管理（`warm_server.rs`）、系统语音合成（`desktop_speech.rs`、`ios/speech.m`）以及移动端生命周期与原生 TLS 网络栈（`ios/network.m`）。

## 双前端主界面实机对照

Web 与 Flutter 两套前端基于同一 Rust 引擎渲染“我的练习”页面：

![Web 端我的练习宽屏界面](../screenshots/web-practice-wide.png)

![Flutter 端我的练习宽屏界面](../screenshots/flutter-practice-wide.png)
