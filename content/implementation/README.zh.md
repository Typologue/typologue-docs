# 技术实现

本章节面向开发者与对底层技术感兴趣的读者，拆解 Typologue 的源码组织与关键工程实现：包括单一 Rust 核心引擎、SQLite 版本化存储、日语假名图宽容罗马音匹配、本地与远端模型管线、Web 与 Flutter 双前端的中日韩注音排版、五平台打包流水线，以及各项设计背后的现实取舍。

## 代码结构概览

软件主体由单一 Rust 核心库（`typologue`）与两套功能对等的前端（TypeScript Web 与 Dart Flutter）组成，应用与自动化测试脚本合计约 10.4 万行代码：

| 模块 | 所在目录 | 文件数 | 代码行数 | 主要职责 |
| --- | --- | ---: | ---: | --- |
| Rust 核心引擎与平台适配层 | `app/src-tauri/src/` | 124 | 62,172 | 内置 SQLite 存储、分词与词典检索、日语宽容罗马音图匹配、本地与远端结构化大模型路由、OAuth 订阅登录、离线语音合成、外部资源原子安装与 `.zip` 备份 |
| Web 前端（TypeScript + Vite） | `app/web/src/` 与 `app/web/public/` | 24 | 14,130 | 无框架轻量 DOM 响应式界面、共享即时输入预览、浏览器端 EPUB 解析、远端 API 与模型路由界面、键盘焦点恢复 |
| Flutter 前端（Dart + CanvasKit） | `app/flutter/lib/` | 38 | 27,976 | 跨平台像素级一致渲染、自定义中日韩注音排版与光标动效、与 Web 对等的全部页面路由与无障碍键盘操作 |
| 本地浏览器宿主、构建与自动化测试 | `app/scripts/` | 29 | 17,570 | `127.0.0.1` HTTP/WebSocket 守护进程桥、双前端五平台构建脚本、无头浏览器端到端交互与截图回归测试 |

```mermaid
flowchart LR
  subgraph UI["可选前端"]
    Web["Web 前端 (TypeScript)"]
    Flutter["Flutter 前端 (Dart)"]
  end

  subgraph Transport["EngineBridge 传输层"]
    TauriIPC["Tauri v2 原生 IPC"]
    LocalHTTP["本地 HTTP + WebSocket (127.0.0.1)"]
  end

  subgraph Core["共享 Rust 核心 (typologue crate)"]
    Practice["练习状态、罗马音图匹配与节奏估算"]
    Storage["SQLite 存储、文章修订版与备份"]
    Content["外部语言包、离线词典与文章导入"]
    Analysis["按需热启动本地模型与 OPUS-MT 句译"]
    RemoteLLM["远端 API 配置、OAuth 与结构化 Schema"]
    Speech["随包录音、Sherpa-ONNX 与系统语音"]
  end

  Web --> TauriIPC
  Web --> LocalHTTP
  Flutter --> TauriIPC
  Flutter --> LocalHTTP
  TauriIPC --> Core
  LocalHTTP --> Core
```

## 章节导读

- [运行时与跨平台交付](01_Architecture_and_Runtime_Delivery.md)：三仓独立架构、Tauri 原生窗口与 `127.0.0.1` 浏览器守护进程双运行形态、`EngineBridge` 协议解耦、双前端五平台 CI 构建、Ubuntu 22.04 `glibc 2.35` 兼容链接与 Android 16 KiB 页对齐。
- [核心引擎、存储与输入匹配](02_Engine_Storage_and_Input_Pipeline.md)：不可变文章修订版存储、前端即时预览与序列化批量写队列、日语假名图宽容罗马音算法、长文分段与用时估算，以及多格式文章导入解析。
- [离线资源、模型解读与朗读](03_Offline_Resources_Analysis_and_Speech.md)：外部 `.typopack` 与模型归档的原子安装事务、毫秒级词典与语法检索、数字与物理单位译文校验、本地小模型稳定运行机制（`WarmServer`、单 Token 选义、白名单公开辞典查词）、第三方远端大模型结构化输出与三层离线语音。
- [双前端与中日韩排版](04_Dual_Frontend_UI_and_Typography.md)：Web 与 Flutter 双前端实现对照、行尾标点防孤立绑定、空注音轨道折叠、统一深浅色主题，以及纯键盘焦点状态机。
- [技术取舍与实测数据](05_Engineering_Tradeoffs_and_Verification.md)：汇总核心架构选型与备选方案的对比依据、自动化测试与延迟实测指标，以及多平台真机验证进展。

## 自动化界面回归与截图刷新

无头浏览器回归脚本 `app/scripts/capture_docs_screenshots.py` 通过 Chrome 158 与 ChromeDriver 连接真实守护进程，自动遍历 Web（30 个视图）与 Flutter（17 个视图）的核心界面，断言中日韩注音与标点排版几何指标，并就地刷新 `content/screenshots/` 下的 47 张界面截图：

```bash
python3 app/scripts/capture_docs_screenshots.py \
  --web-tar app/artifacts/browser/web/release/Typologue-browser-web-linux-x64.tar \
  --flutter-tar app/artifacts/browser/flutter/release/Typologue-browser-flutter-linux-x64.tar \
  --out docs/content/screenshots
```

附加 `--frontend web` 或 `--frontend flutter` 可单独刷新其中一套前端的截图。

## 相关章节

- 面向学习者的操作指南：[使用说明](../guide/README.md)
- 产品理念、界面交互、数据格式与线框图：[产品设计](../design/README.md)
- 版本里程碑与已退役历史方案：[变更日志](../CHANGELOG.md)
