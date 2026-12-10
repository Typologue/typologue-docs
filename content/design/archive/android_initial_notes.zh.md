# 过程归档：早期 Android 专属架构与底层优化

本文档归档保留了早期单平台设计草案（`../design-draft/language-typing-learn/langtype-android-design-pack/`）和容器环境配置笔记（`../../environments/SETUP.md`）中面向 `Android` 的技术决策、SDK 选型及移动硬件优化方案。即便项目已扩展至五大平台（`Windows`、`Linux`、`macOS`、`Android`、`iOS`），这些记录在调优 `Android` 后端 trait 或构建 `Android` 原生模块时仍具有重要工程参考价值。

---

## 1. 早期 `Android` 优先技术栈候选方案（历史背景）

在早期仅面向 `Android` 的探索阶段，在确立五端共享响应式 UI 策略之前，团队曾评估过以下三种 `Android` 客户端技术栈：

- `Kotlin + Jetpack Compose`（早期纯 `Android` 方案首选）：可直接调用 `JVM` `Kuromoji`（`com.atilika.kuromoji:kuromoji-ipadic`）、`Google ML Kit On-Device Translation`、`android.speech.tts.TextToSpeech`，并通过 `Android` `JNI` 调用 `llama.cpp`，无需跨语言 UI 桥接开销。
- `Flutter`（`Dart` + `MethodChannel` / `FFI`）：曾因其高速自定义排版绘制能力与移动端跨平台复用潜力纳入评估。
- `Capacitor + React / Vue`：曾为复用 `Web` 打字状态机模式（`Qwerty Learner` / `Monkeytype`）而纳入评估，随后演进为跨平台能力更强的 `Tauri v2`（`Rust` + `WebView` / `Local HTTP`）候选方案，以同时覆盖 `Windows`、`Linux`、`macOS`、`Android` 和 `iOS`。

---

## 2. 保留为平台特性的高价值 `Android` 底层优化

### 2.1 零发热端侧翻译（`Google ML Kit`）

- 移动端价值：在中端移动 SoC 上持续运行未量化的神经机器翻译容易引发 CPU 降频。`Google ML Kit On-Device Translation` 采用 $\approx 30\text{ MB}$ 的紧凑语言包，并通过 Google Play Services / `NNAPI` 委托进行优化，可在离线状态下毫秒级完成句子翻译，且耗电与发热几乎可以忽略。
- 跨平台构建复用方式：在 `Windows`、`Linux`、`macOS` 和 `iOS` 上使用可移植的 `ONNX Runtime` / `CTranslate2`（`MarianMT` / `OPUS-MT` `INT8`）翻译引擎的同时，`Android` 端的 `TranslationProvider` 后端实现可通过 `JNI` 按需委托给 `ML Kit`，从而在内存受限的手机上节省存储空间并降低发热。

### 2.2 零体积占用离线朗读（`android.speech.tts.TextToSpeech`）

- 移动端价值：`Android` 系统内置 `TextToSpeech` 服务，依托可下载的 Google 英语、日语和韩语离线语音包，不增加任何 APK 或安装包体积，并支持语速缩放（`0.85x` 学习语速与 `1.0x` 自然语速）。
- 跨平台构建复用方式：在 `Android` 上将 `android.speech.tts.TextToSpeech` 作为免下载的默认 `TtsProvider`，同时将 `Sherpa-ONNX`（`Piper` / `VITS` / `Kokoro`，$50\text{--}80\text{ MB}$）作为覆盖五大平台的可选高自然度神经语音升级方案。

### 2.3 `Qwen2.5` 的移动端 `RAM` 与 `ARMv8` 量化护栏

- 按设备内存分级选型：在 $\ge 8\text{ GB}$ `RAM` 设备上默认提供 `Qwen2.5-1.5B-Instruct`（`GGUF` `Q4_K_M`，磁盘占用 $\approx 1.05\text{ GB}$，峰值 `RAM` $\approx 1.5\text{ GB}$），在 $4\text{--}6\text{ GB}$ `RAM` 手机上自动推荐 `Qwen2.5-0.5B-Instruct`（`GGUF` `Q4_K_M`，磁盘占用 $\approx 380\text{ MB}$，`RAM` 占用 $\approx 700\text{ MB}$，速度 $20\text{--}40\text{ tok/s}$）。
- `ARM` SIMD 与移动 GPU 编译选项：为 `arm64-v8a` 编译 `llama.cpp` 时启用 `ARM NEON`、`dotprod` 和 `i8mm` 指令集（同时可选启用面向高通 Adreno 和 ARM Mali GPU 的 `Vulkan` 计算后端）。
- 历史完成触发机制与延迟上下文回收（已被[现行调度设计](../subsystems/local-analysis.md#4-scheduling-and-lifecycle)取代）：在输入最后一个字符后立即渲染 6 格文章完成概览，同时在后台工作线程启动 `Qwen2.5` 推理；若用户在摘要生成完成后离开摘要界面，则在 30 秒后自动释放 `llama_context` / `KV` 缓存，避免应用被 `Android` 的 `lmkd`（Low Memory Killer Daemon）终止。

### 2.4 `Android` 实体 `QWERTY` 与外接键盘处理

- 受 `Zinwa` 实体键盘 `Android` 手机（`Q25` / `P26` / `Q27`）及 `Bluetooth` / `USB` 外接键盘启发：监听 `Configuration.keyboard == KEYBOARD_QWERTY` 与 `KeyEvent` 硬件设备 ID，自动隐藏软键盘 `InputMethodManager`（`IME`），为跟打参照文本行腾出近一半的纵向视口空间。
- 绕过系统日语 `IME` 组字流程：通过捕获原始 `QWERTY` 按键事件并直接驱动应用内置的宽容 `romaji` 状态机，学习者在沉浸式篇章练习过程中无需与 `Gboard` / `Mozc` 的汉字候选弹窗纠缠。

### 2.5 `JVM` `Kuromoji` 参考实现

- 若未来需要专为 `Android` 编译 `Kotlin` / `JNI` 辅助模块，`com.atilika.kuromoji:kuromoji-ipadic`（`Apache 2.0`，$\approx 15\text{--}20\text{ MB}$）仍是经过实战检验的 `JVM` 参考实现，其输出结构与 `Rust` `Lindera`（`IPADIC` / `UniDic`）保持一致。

---

## 3. 容器化 `Android` 验证基线（`Redroid` + `scrcpy`）

根据 `../../environments/SETUP.md`，最低 `Android` 系统支持目标为 `Android 11`（`API 30`）或 `Android 12`（`API 31`，最低 SDK 要求不得高于 `API 31`）：

- 本地容器化 `Android` 测试环境通过 `Redroid` 运行（`redroid/redroid:11.0.0-latest` 监听 `ADB` 端口 `6511`，`redroid/redroid:12.0.0-latest` 监听 `ADB` 端口 `6512`，分辨率 `1080x1920`，`480 dpi`）。
- 带音频的可视化调试通过 `scrcpy -s localhost:6511 --audio-codec=aac` 连接（以避免 `Redroid` 内部出现 `opus` 编码器初始化错误）。
