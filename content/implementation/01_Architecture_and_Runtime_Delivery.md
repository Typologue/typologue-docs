# 01. 总体架构与跨平台交付管线

Typologue 的运行时架构围绕一个核心目标构建：将全部业务逻辑、词典与分词引擎、本地数据库、离线模型及音频管线收敛进单一 Rust crate（`typologue`），让 Web 与 Flutter 两套前端成为纯展示与交互层，并能在原生桌面壳、移动端原生容器和本地浏览器模式之间无缝复用同一份前端构建产物。

## 1.1 单一核心与双交付形态

在 `app/src-tauri/Cargo.toml` 中，Rust 工程以 Rust 2024 Edition（MSRV 1.88）组织，通过 Cargo Feature 隔离出两类可执行目标：

- 原生应用二进制 `typologue`（`default = ["desktop-shell"]`）：启用 `tauri = "2"` 与 Linux 平台的 `gtk = "=0.18.2"`，将前端静态资源打包进原生 WebView 壳，并通过 Tauri Command 直接调用 Rust 核心函数，零网络开销。
- 本地守护进程二进制 `typologue-daemon`（`--no-default-features --features daemon-cli`）：剔除 Tauri 与 GTK 依赖，仅保留核心引擎与标准输入输出 JSON-RPC 通道（`app/src-tauri/src/bin/typologue-daemon.rs`），支持无 GUI 的桌面环境与浏览器模式。

在浏览器发行包中，Node.js 启动器链路（`app/scripts/browser-launcher.mjs` -> `browser-server.mjs` -> `browser-engine.mjs` -> `browser-socket.mjs`）承担宿主职责：

```mermaid
sequenceDiagram
  participant User as Browser (Chrome/Firefox)
  participant Server as browser-server.mjs (127.0.0.1)
  participant Bridge as browser-bridge.js
  participant Daemon as typologue-daemon (stdio JSON-RPC)

  Server->>Daemon: Spawn child process with data_dir & pack_dir
  User->>Server: GET /?token=<one-time-token>
  Server-->>User: HTML + browser-bridge.js
  Bridge->>Bridge: Move token from URL hash/query to sessionStorage
  Bridge->>Server: POST /api/invoke (X-Typologue-Token + Origin check)
  Server->>Daemon: JSON-RPC request line (correlated by id)
  Daemon-->>Server: JSON-RPC response / async notification
  Server-->>Bridge: JSON response or WebSocket push event
```

这套浏览器桥接实现具备以下安全与工程特性：

- 一次性令牌隔离：`browser-bridge.js` 在首屏加载后立即将 URL 中的随机令牌转移至标签页级 `sessionStorage` 并清理地址栏，避免令牌泄露到浏览器历史或 Referer。
- 严格源站与请求体限制：`browser-server.mjs` 仅监听 `127.0.0.1` 临时端口，校验 HTTP `Origin` 和 WebSocket 握手头，拒绝超大载荷、越权静态路径访问与内部错误堆栈暴露（由 `app/scripts/browser-server.test.mjs` 覆盖验证）。
- 通知与响应解耦：`browser-engine.mjs` 为每个请求分配递增 ID，当 Rust 引擎在长耗时分析或资源导入期间主动推送异步事件时，响应关联器不会因通知插队而错配 RPC 返回值。

## 1.2 `EngineBridge` 抽象与前端零感知切换

Web 前端通过 `app/web/src/bridge.ts`（538 行）调用 `window.__TAURI__.core.invoke`，Flutter 前端通过 `app/flutter/lib/bridge.dart`（224 行）以 JS Interop 桥接同一全局对象。浏览器模式下 `browser-bridge.js` 在页面脚本执行前注入同签名的 `window.__TAURI__.core.invoke` 与事件订阅接口。

前端业务代码无需分支判断当前运行在 Tauri WebView 还是 Chrome/Firefox 中。这一设计让所有端到端烟雾测试、截图采集和跨平台排错都可以直接在无头 Chrome 上复用真实守护进程运行，同时保证原生壳与浏览器包的行为完全一致。

## 1.3 编译期版本与环境元信息注入

`app/src-tauri/build.rs` 在编译期将构建身份写入独立原始环境变量，由 Rust 引擎组合成只读 `BuildInfo` 结构暴露给 `library` RPC 与诊断日志：

- Git 状态字段：`gitCommit`、`gitTimestamp`、`gitTag`、`gitDirty`（基于 `git describe` 与工作区状态计算；脱离 Git 构建时留空并发出警告）。
- 工具链与运行时基线：主编译器版本、目标架构三元组及最低 ABI 要求（如 Linux 端 `GLIBC_2.34`）。
- 打包洁净度校验：发布候选构建脚本在独立 `git worktree add --detach <tag>` 隔离目录中执行离线编译，确保 `gitDirty == "false"` 且产物不污染开发工作区。

## 1.4 跨平台构建编排、无包交付与 CI 流水线

项目采用三仓解耦架构（`app` / `docs` / `resources`）：`app` 仅依赖仓库内 `app/shared/`（国际化词条、默认配置、IPA 字体、KanjiVG 部件与基础规则），构建时仅暂存前端界面资产 `generated/ui`，绝不内嵌任何语言包或语料。初次启动时引擎以无包模式（`Pack::empty` / `typologue-empty`）运行，全部 4 类离线资源由用户从外部按需导入。

统一构建入口为 `app/scripts/build.mjs` 与平台辅助模块 `app/scripts/build-platform.mjs`，通过位置参数选择前端与交付形态：`npm run build -- web|flutter [--browser | --android | --ios | --no-bundle] [--debug] [--ui-only]`。自动化流水线位于 `app/.github/workflows/build.yml`，锁定全部工具链版本（Node `22.15.0`、Rust `1.100.1`、Flutter `3.50.2`、Java `17`、Android API `36` / Build-Tools `35.0.0` / NDK `30.0.16248370`、Xcode `16.2`），自动执行独立测试并构建双前端 × 5 平台（Linux / macOS / Windows / Android / iOS）产物。

### Linux x86-64：Ubuntu 22.04 Jammy `glibc 2.35` 兼容

开发宿主机若运行较新的 Linux 发行版，直接链接宿主 `libc` 会导致二进制无法在 Ubuntu 22.04 LTS 上启动。工程采用可重定位 Jammy sysroot 方案解决：

- `app/scripts/relocate_linux_sysroot.py` 与 `app/scripts/linux-sysroot-cc.sh` 将 sysroot 中的符号链接与链接器路径重定位，并在通过 `TYPOLOGUE_LINUX_SYSROOT` 指定路径时由 Cargo 接管 `CC` 与 `LINKER`。
- 每次产出 `.deb` 与浏览器 `.tar` 后，验证流程使用 `readelf --version-info` 提取全部 `GLIBC_*` 符号并断言最高版本 `$\le 2.35$`（实测最高为 `GLIBC_2.34`），再用 Jammy `ld-linux-x86-64.so.2 --list` 确认动态库完整解析。

### Android ARM64：16 KiB 页对齐与静态 C++ 运行时链接

Android 15+ 设备强制要求原生 `.so` 支持 16 KiB 内存页对齐，同时离线语音与推理需在无外网条件下随包链接：

- `app/src-tauri/build.rs` 的 `link_mobile_runtime` 在检测到 `TYPOLOGUE_ANDROID_{INFERENCE,SPEECH,TRANSLATION}_ROOT` 时，按目标 ABI 静态链接 `libtypologue_gguf.a`、`libtypologue_mobile_speech.a` 与 `libtypologue_mobile_translation.a`，并按需启用 `typologue_mobile_speech_espeak` 条件编译标志。
- 打包阶段使用 NDK `llvm-strip --strip-debug` 剥离调试符号，确保 `lib/arm64-v8a/libtypologue.so` 以 `ZIP_STORED` 未压缩方式写入 APK，再经 `zipalign -P 16 -p 4` 对齐与 `apksigner` v2 签名，最后通过 ELF `PT_LOAD` 节头校验确认 4 个加载段全部满足 16,384 字节对齐与虚拟偏移同余约束。
- Android Flutter 壳内置启动探测逻辑（由 `app/scripts/build-platform.test.mjs` 单元测试覆盖），仅在 WebView 支持 WebAssembly 编译时启动 CanvasKit 渲染器，否则向用户展示本地化 WebView 升级提示，避免低版本系统白屏崩溃。

### Windows / macOS / iOS 平台适配边界

引擎底层已通过 `app/src-tauri/src/platform/` 按操作系统拆分为 `desktop.rs`、`warm_server.rs`、`desktop_document/{macos,windows}.rs`、`desktop_speech.rs`、`windows/{file_id,translation_process}.rs`、`android/host.rs` 与 `ios/{document,network,speech}.rs`，分别抽象原生文件选择器、文件标识防误删校验、常驻预热本地推理进程、系统语音合成与移动端生命周期挂起恢复。其中 Linux 与 Android 构建与对齐校验链路均已闭环；Windows 浏览器包已在 Wine 下通过守护进程与启动流程验证；Apple Silicon macOS 交叉编译链路与 iOS 原生桥接已完成编译链接探测，签名与真机验收待对应硬件宿主机补齐。

## 1.5 主界面实机交付对照（Web vs Flutter）

两套前端通过同一 Rust 引擎渲染「我的练习」主界面，在宽屏布局下保持一致的信息层次、卡片全宽平衡与右上角学习语言选择器：

![Web 端我的练习宽屏界面](../screenshots/web-practice-wide.png)

![Flutter 端我的练习宽屏界面](../screenshots/flutter-practice-wide.png)
