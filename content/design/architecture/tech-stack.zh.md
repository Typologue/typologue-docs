# 跨平台技术栈与零成本资源架构

原型同时维护 TypeScript 前端与 Flutter Web 前端。每次构建在同一个 Tauri 外壳中打包其中一个前端，并调用相同的 Rust 核心与平台接口。第 2 节保留了早期的框架调研内容。[构建契约草案](runtime-and-language-packs.md#runtime-and-build)

## 1. 可选响应式前端与平台优化原生引擎

Typologue 在共享的 Rust 引擎之上采用两套可选响应式前端，并通过平台接口覆盖 Windows、Linux、macOS、Android 与 iOS。

- 不重复状态逻辑的界面一致性：幽灵文本渲染、三层 `Ruby` 排版、`romaji` / `jamo` 击键匹配以及响应式断点切换均属于纯表现层与确定性状态机职责。两套客户端共用相同的 Rust 输入方案与检查点，原生交互测试会在每个构建中验证相同的学习组合。
- 计算负载分布：订阅源解析、SQLite 查询与分词使用 CPU；翻译、TTS 与本地指令模型可调用平台支持的硬件加速。需针对每类负载与设备档位实测延迟、峰值内存与能耗。
- 原生外壳 + 本地 HTTP 服务器双交付模式：通过异步 `EngineBridge` 解耦界面与引擎后，桌面端构建既可以通过嵌入式原生窗口承载后端引擎，也可以面向 `Chrome` / `Firefox` 用户以本地回环 HTTP/WebSocket 守护进程（`127.0.0.1`）方式提供完全相同的后端能力，无需重写任何界面或 NLP 逻辑。

---

## 2. 跨平台框架选型

### 方案 A（推荐主选）：`Tauri v2`（`Rust` 核心引擎 + `TypeScript` / `React` 或 `Svelte` 响应式界面）

- 平台覆盖：原生桌面端（`Windows` WebView2、`Linux` WebKitGTK、`macOS` WKWebView）+ 原生移动端（`Android` System WebView、`iOS` WKWebView）+ 开箱即用地支持桌面端可选的 `Rust`（`Axum`）本地 HTTP 服务器模式（通过 `Chrome` / `Firefox` 访问）。
- 核心优势：
  - 原生 HTML `<ruby>`、`<rt>` 以及 CSS Grid/Flexbox 仅需极少排版代码，即可处理复杂的多行中日韩三层注音（`romaji` + `furigana` + 汉字）以及移动端到宽屏端的响应式重排。
  - 相较 `Electron`，安装包体积非常轻巧（不含离线资源包时 $\approx 8\text{--}15\text{ MB}$）。
  - 单一 `Rust` 工作区即可统一管理 `SQLite`（`rusqlite`）、`RSS` 与 `Readability` 正文抓取、日语分词（`Lindera` / `Vibrato`）、`llama.cpp` 绑定（`llama-cpp-2`）、`ONNX Runtime`（`ort`）以及 `Sherpa-ONNX`，并在编译期按目标三元组启用平台 GPU 加速标志（`metal`、`vulkan`、`cuda`、`neon`）。
- 注意事项与应对：在较旧的 `Android` 设备（如 `Android 11` / `12`）上，需确保启用 `System WebView` 硬件加速，并在预分配的句子词元 span 内仅切换字符 CSS 类名，以避免打字过程中触发高开销的 DOM 重排。
- Android Web 构建面向原生 Android 11 WebView 将目标环境设为 Chromium 83。Tauri 宿主会暂缓初始文库请求，直至共享引擎完成入门包与学习数据库的打开流程。[Android 验证](../../verification/android.md) · [Vite 构建目标](https://v7.vite.dev/config/build-options)

### 方案 B（强力备选）：`Flutter`（`Dart` 响应式界面 + 通过 `flutter_rust_bridge` 调用 `Rust` / `C++` 核心）

- 平台覆盖：通过 `Impeller` / `Skia` 自绘 GPU 画布覆盖 `Windows`、`Linux`、`macOS`、`Android` 与 `iOS`。
- 考量理由：不受操作系统 WebView 版本影响的像素级一致渲染、确定性的 $120\text{ Hz}$ 光标动画，以及成熟的移动端输入法与实体键盘焦点管理。
- 权衡取舍：多行折行的三层 `Ruby` 注音需要自定义 `RichText` / `CustomPainter` 排版，且支持桌面端 `HTTP Server + Browser` 模式时需在原生构建之外单独编译 `Flutter Web` 产物。

### 方案 C：`Compose Multiplatform`（`Kotlin` 界面 + `JVM` / `Kotlin Native` FFI）

- 平台覆盖：`Android`、`iOS` 以及桌面端 `JVM`（`Windows`、`Linux`、`macOS`）。
- 权衡取舍：`Android` 端开发体验极佳（可直接调用 `JVM` `Kuromoji` 与 `Android` SDK），但桌面端需随包分发 `JRE`（$\ge 60\text{ MB}$），`C++` / `Rust` FFI 绑定需分别为 `JNI` 与 `Kotlin/Native`（`iOS`）独立维护，且难以自然支持轻量级 HTML/DOM 浏览器模式。

---

## 3. 原生引擎的平台专项优化矩阵

尽管 `Rust` / `C++` 引擎对外暴露统一的 `EngineBridge` 契约，各构建配置会按平台启用对应的底层后端：

| 子系统 | 跨平台便携核心 | `Windows` 与 `Linux` 优化 | `macOS` 与 `iOS` 优化 | `Android` 优化 |
| :--- | :--- | :--- | :--- | :--- |
| 形态学 NLP 与击键流 | `Rust` `Lindera`（`IPADIC` / `UniDic`）+ 算法化韩文 `jamo` 分解（`0xAC00`） | `x86_64` `AVX2` / `ARM64` 原生静态链接 | 通用二进制（`ARM64` + `x86_64`）静态链接 | `ARM64-v8a` 原生 `.so`（或归档的 `JVM` `Kuromoji` 备选方案） |
| 词典与用户存储 | `SQLite`（`FTS5` + `B-Tree`、`WAL` 模式、内存映射 `mmap_size`） | 本地 `AppData` / `XDG_DATA_HOME` 配合系统页缓存 `mmap` | `Application Support` / `iOS` 沙盒容器 | 应用专属存储，面向 $4\text{--}6\text{ GB}$ 内存设备设置受限 `mmap` |
| 句子翻译 | 默认通过 ONNX Runtime 运行 INT8 MarianMT 或 OPUS-MT，CTranslate2 作为候选方案 | 针对目标架构优化的 CPU 推理 | 评估兼容的 Core ML 执行提供程序 | 评估 ONNX 设备端提供程序，或使用可选的 Google ML Kit 集成 |
| 本地文章与句子分析 | llama.cpp 与 Qwen2.5-Instruct GGUF，以 1.5B 与 0.5B Q4_K_M 作为评估档位 | Vulkan、可选 CUDA 以及 x86 SIMD 或其他原生 CPU 回退 | Metal 与 CPU 回退 | ARM CPU 回退以及待验证的可选设备加速 |
| 离线 `TTS` 合成 | `Sherpa-ONNX`（`Piper` / `VITS` / `Kokoro`，单语种 $\approx 50\text{--}80\text{ MB}$） | `Sherpa-ONNX` 为主；`SAPI`（`Windows`）/ `speech-dispatcher`（`Linux`）回退 | `Sherpa-ONNX` 为主；`AVSpeechSynthesizer` 零体积回退 | `android.speech.tts.TextToSpeech` 零体积默认；`Sherpa-ONNX` 神经语音升级 |

Linux 草案版本可通过系统已安装的 eSpeak NG 语音合成单词、句子及可用摘要。当段落没有整段录音时，播放器会按有界句子片段顺序朗读，并复用与内置音频片段相同的本地 PCM 播放器。上表中的各平台专属提供程序为跨平台正式落地目标。[本地语音绑定草案](engine-protocol.md#24-draft-local-speech-binding)

桌面端宿主可接入本地 CTranslate2 伴随进程以提供专用句子翻译；Android、iOS 与 iPadOS 构建可将纯 CPU 版本的 CTranslate2 与 SentencePiece 运行时直接链接进应用。桌面端与移动端方案均支持相同的受管模型归档，并将翻译结果保留在现有句子缓存中。首个实测方向为 INT8 OPUS-MT 日译英。桌面端伴随进程配置（`app/README.md`） · Android 配置（`app/README.md`） · iOS 与 iPadOS 配置（`app/README.md`） · [OPUS-MT 转换指南](https://opennmt.net/CTranslate2/guides/opus_mt.html)

---

## 4. 精选零成本公开内容与词典来源

本地语言资产不依赖商业 API 费用，采用手动文件导入方式获取。发布自动化流程可以 JSON 等便携交换格式发布语言数据，应用在导入时于本地构建紧凑型数据库；模型则保留 `.gguf` 等运行时原生载荷。[资源存储格式](storage-and-backup.md#31-published-pack-and-local-installation-formats)

- 公开 `RSS` 与 `JSON` 订阅源（在 `configs/rss_sources.json` 中配置，本地通过 `Mozilla Readability` 移植库清洗正文）：
  - 日语：`NHK News Web Easy`（公开 `news-list.json` + 原生 `<ruby>` HTML，`N4-N3`）、`NHK News` 官方 `RSS`、`Yahoo! Japan News` `RSS`。
  - 英语：`VOA Learning English` `RSS`（`A2-B1`）、`BBC News` `RSS`、`NPR` `RSS`。
  - 韩语：`Yonhap News` RSS、`Hankyoreh` RSS，以及 KBS WORLD Radio 发布的韩语娱乐新闻 RSS。[KBS WORLD Radio RSS 目录](https://world.kbs.co.kr/service/about_rss.htm?lang=k)
  - 维基百科：英语版与日语版通过各自的 Atom 订阅源发布每日精选摘要；韩语版经评审的典范条目来自 MediaWiki Action API 中的韩语典范条目分类。导入时提取文章导语并保留指向发布方的原文链接。[MediaWiki 分类成员接口](https://www.mediawiki.org/wiki/API:Categorymembers) · [韩语维基百科典范条目](https://ko.wikipedia.org/wiki/위키백과:알찬_글)
- 权威开源离线词典：
  - 日语（总计 $\approx 35\text{--}45\text{ MB}$）：`JMdict` / `EDICT2` + `KANJIDIC2`（`CC BY-SA 4.0`，$200\text{k}+$ 词条，索引化 `SQLite` $\approx 18\text{--}25\text{ MB}$）+ `IPADIC` / `UniDic` 形态学词典（$\approx 15\text{--}20\text{ MB}$）。当前草案使用 Lindera 6.2.0 锁定的 IPADIC 二进制词典，上游 ZIP 包体积为 10.5 MB，每个发布资源包安装后的形态学数据为 47.5 MB。[资源包格式草案](runtime-and-language-packs.md#portable-pack-format-1)
  - 英语（总计 $\approx 10\text{--}45\text{ MB}$）：`ECDICT`（`MIT`，$770\text{k}$ 词条，含国际音标及 `CET` / `IELTS` / `TOEFL` 标签；核心 $60\text{k}$ 子集 $\approx 8\text{ MB}$，完整版 $\approx 45\text{ MB}$）+ `Princeton WordNet 3.1`（`BSD`，$\approx 12\text{ MB}$）+ `CMU Pronouncing Dictionary`（$\approx 3\text{ MB}$）。
  - 韩语（总计 $\approx 20\text{--}30\text{ MB}$）：韩国国立国语院 `KRDict`（`CC BY-SA`，$50\text{k}$ 核心词条，含 `ZH` / `EN` / `JA` 多语种释义）。
  - 多语种扩展兜底来源：`Kaikki.org` 预解析的 `Wiktionary` `JSONL` 转储文件。

---

## 5. 保留的 Android 专项优化摘要

即便在统一的五平台架构下，`Android` 手机仍面临更紧凑的功耗与散热预算、更严格的后台 OOM 查杀机制（$4\text{--}8\text{ GB}$ 共享内存），以及触控与实体键盘混合输入切换场景。平台抽象层完整保留了初始草案中的关键 `Android` 优化（完整记录已归档至 `docs/archive/android_initial_notes.md`）：

- 可选的 `Android` 原生 `Google ML Kit` 与 `TextToSpeech` 提供程序：在 `Android` 端挂载于 `TranslationProvider` 与 `TtsProvider` trait 之后，使存储空间有限的用户无需下载神经语音模型即可立即开始练习，并获得 $\approx 30\text{ MB}$ 的低功耗句子翻译能力。
- 激进的 `LLM` 生命周期管理与 `Q4_K_M` 内存压力防护：在 `Android`（及 `iOS`）上，`Qwen2.5` 仅在符合条件的文章分析任务启动时按需懒加载，在界面保持可交互的同时发布经校验的分析结果，依据已验证的设备档位选择模型规格，并在达到配置的空闲时长后释放模型与上下文内存。
- 最低 `Android 11` / `12`（`API 30` / `31`）兼容性与实体键盘监听：保留容器化 `Redroid`（`Android 11` / `12`）+ `scrcpy` 验证流程，以及在接收到物理 `Bluetooth` / `USB` 或一体式 `QWERTY` 键盘按键事件时自动抑制系统软键盘的能力。
  - Android 外壳会在将按键转发给输入法前检查输入设备类型。实体字母键可在学习输入框保持焦点的同时隐藏系统软键盘；两套前端均将该策略限定于当前活跃输入域及共享偏好设置内。[输入设备分类](https://developer.android.com/reference/android/view/InputDevice) · [系统键盘窗口内边距](https://developer.android.com/reference/android/view/WindowInsetsController)

---

## 6. 归并后的早期调研细节与状态

早期的命名与技术栈笔记已于 2026-12-06 归并至 `design/` 目录。上文第 1 至第 5 节保留了架构设计、框架对比、便携子系统、词典来源与 Android 专属提供程序选型；下文保留其余备选方案，并说明后续规格在哪些方面已替代早期调研结论。

- 日语输入范围：宽容罗马音管线旨在同时接受黑本式与训令式拼写变体。这进一步明确了已确认的宽容匹配需求（包含路线图第 1 阶段的示例），且不会引入操作系统输入法依赖。韩文分解则先计算音节偏移量 $c - \mathtt{0xAC00}$，再推导各 jamo 部件。
- 历史翻译备选方案：跨平台离线翻译早期曾将 `Bergamot` 与 `MarianMT`、`OPUS-MT` 并列，并给出了每语言对 $30\text{--}60\text{ MB}$ 的探索性包体积估算。此处将 `Bergamot` 保留为尚未评估的备选方案；当前规划的跨平台便携路径仍为 `CTranslate2` / `ONNX Runtime` 配合量化 `MarianMT` / `OPUS-MT`，以及 Android 端可选的 `Google ML Kit` 提供程序。包体积与运行时性能须以实现后的实测数据为准，不能将调研估算视为承诺。
- 历史界面性能考量：Flutter 调研曾列举 $60\text{--}120\text{ fps}$ 自绘渲染、精细的实体与软键盘控制，以及通过 `flutter_rust_bridge` 调用原生 NLP 与推理等优势；这些依然是将 Flutter 保留为备选方案的理由，而非实测验收结果。Tauri 的选型依据在于原生外壳与本地浏览器模式共享前端及 Rust 引擎代码、原生 HTML ruby 排版以及小巧的安装包；Compose Multiplatform 保留了 Android 开发体验，但代价是需分别维护 JNI 与 Kotlin/Native 绑定。三者当前的对比定位仍以第 2 节为准。
- 历史快捷键示例：早期文档曾将 `Ctrl+R` 与 `Tab`、`Alt+S` 一并列为纯键盘操作流示例，但并未分配具体动作，因此它不属于新增默认快捷键。当前键位映射以 `configs/default_settings.json` 及路线图第 4 阶段为准：`Tab` 重试当前句子，`Alt+S` 朗读句子，`Alt+W` 朗读单词，`Alt+T` 切换译文显示，`Alt+N` 跳过当前词元。
- 历史可选 API 提议：早期调研在基于 `llama.cpp` 运行本地 `Qwen2.5-1.5B-Instruct` / `Qwen2.5-0.5B-Instruct`（`GGUF` `Q4_K_M`，支持 CPU 回退、Metal 与 Vulkan）之外，还保留了用户自配 OpenAI 兼容端点的设想。本地模型路径为离线核心设计，该提议仅作为历史记录留存；当前活跃的文章分析功能使用本地提供程序，并遵循 `design/AGENTS.md` 中的网络访问边界。

### 6.1 归并覆盖范围

原独立文档标题为 `Naming Shortlist and Cross-Platform Architecture Notes`，其全部内容现已分别维护于以下设计文档中，因此没有任何设计需求依赖于在 `design/` 之外保留原文件。

| 原章节 | 归宿文档 | 采纳或保留状态 |
| --- | --- | --- |
| 1. Core Product Identity | PRD 第 1、2、3 节；README 平台范围；路线图第 1 与第 4 阶段。 | 已采纳跟打阅读交互、平静沉浸体验、实体键盘启发、五平台范围、本地优先隐私、可选桌面本地服务器，以及延后独立纯浏览器运行方案。 |
| 2. Finalist Names and Conference-Style Expansions | [产品命名记录](../product/naming.md)第 1 至第 5 节。 | 已确定采用 Typologue；入围名称词源、四版拟议简介、所有落选候选名及记录的重名情况均作为历史留存。可用性声明仍属于未经核验的历史观察。 |
| 3. Competitive Landscape and Cross-Platform Rationale | PRD 第 1.1 与 1.2 节；命名记录第 2 节；路线图第 4 阶段。 | 原有竞品对比案例及分析缺口保留为历史依据。便携备份仍在规划中；用户自行管理的文件夹传输保留为可选探索方向。 |
| 4. Technical Stack Adjustments for All-Platform Support | 本文档第 2 至第 6 节；PRD 响应式布局；数据契约；资源配置；路线图第 1 至第 4 阶段；[Android 归档](../archive/android_initial_notes.md)。 | 保留 Tauri 推荐主选、Flutter 备选、Compose 候选；保留 Lindera / Vibrato 与 IPADIC / UniDic、罗马音 / jamo 处理、压缩 SQLite 词典、离线翻译、本地 Qwen、语音提供程序及自适应输入。Bergamot、耗时与体积估算、旧快捷键示例及可选 API 提议维持上文所述的明确状态。 |

最初仅面向 Android 的 Kotlin / Jetpack Compose、JVM Kuromoji、Google ML Kit 与原生 TextToSpeech 基线保留在 Android 归档文档中。后续的平台专项细化方案（例如将 Android 原生语音作为零下载默认项、Sherpa-ONNX 作为升级选项）优先于早期调研中泛化的跨平台语音表述。

---

## 7. 框架与推理引擎调研

### 7.1 共享引擎、应用构建与传输层

将文章解析、SQLite、资源包、推理调度与分析结果存储保留在独立的 Rust 库中。该库定义业务操作与提供程序接口；特定外壳的 IPC 类型、插件初始化及绑定代码则置于调用方应用或其适配器中。桌面端回环 HTTP 宿主亦可直接复用该库。

| 界面候选方案 | 共享引擎与应用桥接 | 响应式布局与部署 |
| --- | --- | --- |
| Tauri 配合 TypeScript Web 界面 | 通过 Tauri 命令处理请求，通过通道推送事件；Kotlin 与 Swift 插件负责将平台能力接入应用。 | 借助 CSS Grid、Flexbox、视口与容器查询实现文本流排版；需在各系统 WebView 上测试多层 ruby、键盘输入与缩放表现。桌面本地 HTTP 宿主可通过 HTTP 适配器直接托管同一套 Web 资源。 |
| Flutter 配合 Dart | 独立 Rust 适配器使用 flutter_rust_bridge；Flutter 平台通道连接 Swift 或 Kotlin。 | 通过 LayoutBuilder 与 MediaQuery 适配组件树，共享的 Flutter 渲染管线提供一致的组件表现；需对多行注音与文本选区做原型验证。浏览器交付使用独立的 Flutter Web 构建。 |
| Compose Multiplatform 配合 Kotlin | 通过 JVM/JNI 或 Kotlin/Native C 互操作调用 Rust 或 C++ 核心；Kotlin 可共享应用层代码。 | 适合以 Kotlin 为主栈的团队作为备选；JVM 桌面端、原生移动端与浏览器路径各自采用不同的运行时集成方式。 |
| Qt Quick 配合 QML | QML 通过 QObject 属性、方法与信号暴露 C++ 能力。 | 适合以 C++ 为核心的代码库作为候选。 |
| Avalonia 配合 C# 与 XAML | C# 宿主可通过 P/Invoke 调用提供 C ABI 的原生库。 | 适合以 .NET 为核心的代码库作为候选；需对照平台支持矩阵核验所选运行时与操作系统版本。 |

凭借 HTML ruby 与浏览器资源复用优势，Tauri 仍是推荐的首个界面原型方案；Flutter 则在渲染一致性与输入行为方面作为主要对照方案。两者可在同一仓库下共用 Cargo 工作区并以独立应用根目录共存，分别独立分发，并各自维护界面与平台打包测试。对照原型可在两个构建中运行相同的文章、引擎契约与数据；第二套外壳的正式发布覆盖范围目前仍待定。[Tauri 架构](https://v2.tauri.app/concept/architecture/)、[Tauri 命令与通道](https://v2.tauri.app/develop/calling-rust/)、[Flutter 响应式布局](https://docs.flutter.dev/ui/adaptive-responsive/general)、[Flutter Rust Bridge Cargo 工作区](https://cjycode.com/flutter_rust_bridge/guides/how-to/cargo-workspaces)、[HTML ruby](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ruby)、[Compose 平台支持](https://kotlinlang.org/docs/multiplatform/supported-platforms.html)、[Qt QML 集成](https://doc.qt.io/qt-6/qtqml-cppintegration-overview.html)、[Avalonia 支持平台](https://docs.avaloniaui.net/docs/supported-platforms)。

### 7.2 推理运行时候选方案

| 候选方案 | 集成方式 | 定位 |
| --- | --- | --- |
| llama.cpp 与 llama-cpp-2 | 通过绑定将 C/C++ GGUF 运行时嵌入 Rust；上游提供 Android 构建与 iOS XCFramework。 | 共享 LLM 推理基线；需在各最低配置设备构建中验证模型档位与加速后端。 |
| Ollama | 本地独立安装的 HTTP 服务，自带模型管理；其运行时选项包含 llama.cpp 路径及其他后端。 | 桌面端开发对照；实测时需记录运行时版本、模型驻留状态与实际参数设置。 |
| mistral.rs | 提供可嵌入 Rust SDK 并支持 Qwen2.5 GGUF 的 Rust LLM 运行时。 | 首选 Rust 原生运行时对照；在扩大采用前需核验 Android 与 iOS 打包、延迟及内存占用。 |
| Candle | 提供张量与模型组件的 Rust 机器学习框架。 | 当应用需要直接控制加载、解码与流式输出时作为候选。 |
| MLC LLM | 提供 Android 与 iOS SDK 及其独立的模型构建流程。 | 当基线方案未达目标设备指标时的移动端运行时对照。 |
| ONNX Runtime 配合 ort 或 tract | ort 绑定 ONNX Runtime；tract 为纯 Rust 图推理库。 | 针对每个导出的翻译模型或其他专用任务模型评估算子支持与推理性能。 |

在支持的情况下，应在同一设备上使用相同的模型产物与输入进行横向对比；对齐上下文长度、量化精度、输出上限与采样参数，并记录实际硬件后端与模型驻留状态。在比较 token 吞吐量之前，须先测量冷启动与热启动的首个可用结果耗时、总延迟与峰值内存。以上均属于调研选项与规划基线，项目目前尚未产生跨运行时实测对比数据；具体工作负载与验收标准由[本地文章分析设计](../subsystems/local-analysis.md)定义。[llama.cpp 构建发布](https://github.com/ggml-org/llama.cpp/releases)、[llama-cpp-2](https://docs.rs/llama-cpp-2/latest/llama_cpp_2/)、[Ollama API](https://docs.ollama.com/api/introduction)、[Ollama 后端集成](https://github.com/ollama/ollama/blob/main/llama/README.md)、[mistral.rs SDK](https://docs.mistralrs.dev/guides/rust/getting-started/)、[mistral.rs GGUF 支持](https://docs.mistralrs.dev/reference/gguf-support/)、[Candle](https://github.com/huggingface/candle)、[MLC Android](https://llm.mlc.ai/docs/deploy/android.html)、[MLC iOS](https://llm.mlc.ai/docs/deploy/ios.html)、[ort](https://github.com/pykeio/ort)、[tract](https://github.com/sonos/tract)。
