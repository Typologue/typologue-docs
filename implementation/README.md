# Typologue 实现文档（技术方案与工程决策）

本文档套件记录 Typologue 的完整技术实现路径、核心子系统设计与工程取舍。与 `docs/design/` 下的产品需求与契约文档不同，本套件聚焦代码落地结构、数据流、算法细节、三仓解耦构建管线（`app` / `docs` / `resources`）以及在性能、隐私、包体积和可维护性之间做出的实际取舍。历史演进与废弃设计请查阅 [CHANGELOG.md](../CHANGELOG.md)。

## 1. 代码库规模与总体架构

当前应用主体由单一 Rust 核心引擎和两套行为对等的前端构成，核心业务代码总规模约 10.4 万行：

| 子系统 | 目录 | 文件数 | 代码行数 | 核心职责 |
| --- | --- | ---: | ---: | --- |
| Rust 核心引擎与平台桥接 | `app/src-tauri/src/` | 124 | 62,172 | SQLite 持久化、分词与词典检索、日语宽容罗马音匹配、本地与远端 LLM 结构化推理路由、OAuth 订阅登录、语音合成、资源包事务、备份导入导出 |
| Web 前端（TypeScript + Vite） | `app/web/src/` 与 `app/web/public/` | 24 | 14,130 | 轻量 DOM 响应式界面、远端 API 配置与模型路由工作台、共享即时预览与键盘状态机、EPUB 前端解析、无障碍焦点恢复 |
| Flutter 前端（Dart + CanvasKit） | `app/flutter/lib/` | 38 | 27,976 | 跨平台像素级一致界面、远端 API 配置与模型路由界面、自定义排版与光标动效、与 Web 对等的全部业务路由与键盘无障碍支持 |
| 浏览器宿主、构建与自动化测试 | `app/scripts/` | 29 | 17,570 | 本地 HTTP/WebSocket 守护进程桥、双前端多目标构建编排、无头端到端烟雾与规范化截图采集套件 |

```mermaid
flowchart LR
  subgraph UI["Selectable Frontends"]
    Web["Web UI (TypeScript + Vite)"]
    Flutter["Flutter UI (Dart + CanvasKit/Skia)"]
  end

  subgraph Transport["EngineBridge Transport Layer"]
    TauriIPC["Tauri v2 Native IPC"]
    LocalHTTP["Local HTTP + WebSocket (127.0.0.1)"]
  end

  subgraph Core["Shared Rust Core (typologue crate)"]
    Practice["Practice, Romaji Graph & Pace"]
    Storage["SQLite Store, Revisions & Backup"]
    Content["External Language Packs, Dictionaries & Articles"]
    Analysis["Warm Local Agent Harness (H1/H2/H3) & OPUS-MT"]
    RemoteLLM["Remote LLM Profiles, OAuth & Grammar Schema"]
    Speech["Pack Audio, eSpeak NG & Sherpa-ONNX"]
  end

  Web --> TauriIPC
  Web --> LocalHTTP
  Flutter --> TauriIPC
  Flutter --> LocalHTTP
  TauriIPC --> Core
  LocalHTTP --> Core
```

## 2. 文档章节导航

- [01. 总体架构与跨平台交付管线](01_Architecture_and_Runtime_Delivery.md)：三仓解耦与无包冷启动、双运行形态（Tauri 原生壳与独立浏览器守护进程）、`EngineBridge` 协议解耦、双前端 × 5 平台 CI 流水线、Ubuntu 22.04 Jammy `glibc 2.35` 兼容与 Android 16 KiB 对齐方案。
- [02. 核心引擎、存储架构与输入管线](02_Engine_Storage_and_Input_Pipeline.md)：SQLite 表结构与修订版保留机制、练习乐观并发写队列、日语完整宽容罗马音匹配引擎（`romaji/japanese-romaji.json`）、双端零延迟预览同步与长文分段估算算法。
- [03. 外部离线资源、本地与远端解读及语音管线](03_Offline_Resources_Analysis_and_Speech.md)：4 类外部离线资源架构与原子安装事务、词典与语法检索、常驻预热本地语言小 Agent（`H1/H2/H3`）与白名单公开辞典查词、第三方远端 API 配置与订阅登录、强制语法约束结构化输出、思考深度抑制与按场景模型路由、离线朗读与存储空间治理。
- [04. 双前端实现、排版引擎与无头视觉回归](04_Dual_Frontend_UI_and_Typography.md)：Web 与 Flutter 双前端架构对照、响应式布局、中日韩标点集群与零基线断层排版算法、远端 API 与模型路由双端界面对等、统一深浅主题系统、键盘焦点保持与全界面无头截图对比。
- [05. 核心技术取舍与实测验证指标](05_Engineering_Tradeoffs_and_Verification.md)：汇总关键架构决策的备选方案与取舍依据、独立无包与外部资源双模式测试基线、本地小 Agent 与远端 LLM 线缆协议端到端实测指标以及跨平台真机验收路径。

## 3. 规范化 UI 截图资产策略

所有通过无头浏览器自动化访问的 UI 页面均按统一文件名自动输出至 [`docs/screenshots/`](../screenshots/)，新版本验证时直接原地覆盖同名文件，保证仓库内始终只保留当前版本的完整实机截图且避免历史二进制膨胀。

生成与刷新命令（通过 Chrome 158 与 ChromeDriver 无头采集 Web 30 张与 Flutter 17 张，共计 47 张实机截图；支持 `--candidate-dir` 或 `--web-tar` / `--flutter-tar` + `--pack-from-tar`）：

```bash
python3 app/scripts/capture_docs_screenshots.py \
  --web-tar app/artifacts/browser/web/release/Typologue-browser-web-linux-x64.tar \
  --flutter-tar app/artifacts/browser/flutter/release/Typologue-browser-flutter-linux-x64.tar \
  --out docs/screenshots
```

如需单独刷新单一前端，可附加 `--frontend web` 或 `--frontend flutter`。

## 4. 配套文档

- 面向终端用户的全流程操作手册见 [Typologue 使用说明](../guide/README.md)。
- 上游产品需求、数据契约与 72 组线框图规范见 [design/README.md](../design/README.md)。
- 版本变更与历史废弃设计归档见 [CHANGELOG.md](../CHANGELOG.md)。
