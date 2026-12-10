# 早期 Android 方案归档

本文归档保留了项目在早期单平台移动原型阶段整理的 `Android` 技术选型与硬件调优笔记。虽然 Typologue 现已演进为覆盖五大平台（`Windows`、`Linux`、`macOS`、`Android`、`iOS`）的单一 Rust 核心与 Web / Flutter 双前端架构，这些针对移动芯片散热、小内存设备与实体全键盘手机的底层探索在调优 `Android` 原生适配层时仍具实用参考价值。

## 早期 Android 客户端技术栈评估

在确立五端统一采用 `Tauri v2` + Rust 核心之前，早期曾重点对比过三种 `Android` 客户端路线：

- `Kotlin + Jetpack Compose`：可直接调用 JVM 版 `Kuromoji`（`com.atilika.kuromoji:kuromoji-ipadic`）、`Google ML Kit` 端侧翻译、`android.speech.tts.TextToSpeech` 以及通过 JNI 绑定的 `llama.cpp`，在纯 Android 场景下调用链最短，但无法直接复用到桌面端与 iOS。
- `Flutter`（`Dart` + 原生 FFI）：凭借高帧率自绘排版与跨移动端一致性进入评估，现已保留为 Typologue 的两套可选前端之一。
- `Capacitor + Web 界面`：最初用于复用网页打字状态机与原生 HTML `<ruby>` 注音排版，随后升级为跨平台能力更完整的 `Tauri v2`（`Rust` + `WebView` / 本地 `127.0.0.1` 服务），实现单一工作区同时覆盖桌面与移动五大平台。

## 值得保留的 Android 平台级优化

### 零发热端侧句译（`Google ML Kit`）

在中端手机芯片上长时间运行未量化的神经机器翻译容易触发 CPU 发热降频。除全平台通用的 `CTranslate2` INT8 `OPUS-MT` 离线翻译归档外，`Android` 端的翻译接口还可通过 JNI 可选委托给 `Google ML Kit On-Device Translation`（单语种包约 30 MB，借助系统服务与 `NNAPI` 硬件加速），在存储吃紧的手机上实现极低功耗的离线句译（需注意其非英语语对通过英语中转，日译中与韩译中需单独评估质量）。

### 零安装包增量的系统朗读（`android.speech.tts.TextToSpeech`）

`Android` 系统自带的 `TextToSpeech` 可直接调用手机已安装的离线英、日、韩语音包，不增加任何 APK 体积，并支持慢速跟读（`0.85x`）与自然语速（`1.0x`）。因此 Android 端默认将其作为免下载的基础语音来源，并将导入的 `Sherpa-ONNX` VITS 归档（`50–80 MB`）作为追求更高自然度时的可选升级包。

### 移动设备内存分级与 `ARMv8` 量化策略

- 按内存容量匹配模型：内存 $\ge 8\text{ GB}$ 的手机与平板适合运行 `Qwen2.5-1.5B-Instruct`（`GGUF` `Q4_K_M`，磁盘约 1.12 GB，峰值内存约 1.8 GiB）；而 $4\text{--}6\text{ GB}$ 内存机型则优先推荐单方向仅 `85 MB` 的专用 `OPUS-MT` 翻译模型，并配合 `30 s` 空闲卸载与 `onTrimMemory` 立即释放策略，避免触发 Android 低内存查杀守护进程（`lmkd`）。
- `ARM` 指令集加速：为 `arm64-v8a` 编译 `llama.cpp` 时默认开启 `ARM NEON`、`dotprod` 与 `i8mm` 向量指令集，并保留针对高通 Adreno 与 ARM Mali GPU 的 `Vulkan` 后端探索空间。

### 实体全键盘手机与外接蓝牙 / USB 键盘适配

受 `Zinwa` 改装实体全键盘 Android 手机（`Q25` / `P26` / `Q27`）以及平板外接蓝牙、USB 键盘场景启发，Android 宿主在分发按键事件前会检查 `Configuration.keyboard == KEYBOARD_QWERTY` 与 `InputDevice` 硬件标识：一旦检测到实体字母键在练习页输入，便自动收起系统屏幕软键盘，为原文阅读区腾出近一半的纵向屏幕空间，并将物理按键直接送入内置的宽容罗马音或韩语双拼状态机，免去与 `Gboard` / `Mozc` 候选词浮窗反复周旋的麻烦。

### `JVM` `Kuromoji` 对照实现

若未来需要单独编译纯 `Android` `Kotlin` 辅助工具，`com.atilika.kuromoji:kuromoji-ipadic`（`Apache 2.0`，约 15–20 MB）仍是成熟可靠的 JVM 分词参考，其词面与假名输出可与现有的 Rust `Lindera`（`IPADIC`）管线直接对齐。

## 容器化 Android 测试环境（`Redroid` + `scrcpy`）

Android 最低系统兼容基线定为 `Android 11`（`API 30`）/ `Android 12`（`API 31`）：

- 本地无真机容器测试通过 `Redroid` 运行（`redroid/redroid:11.0.0-latest` 对应 `ADB` 端口 `6511`，`redroid/redroid:12.0.0-latest` 对应 `ADB` 端口 `6512`，分辨率 `1080x1920`、`480 dpi`）。
- 画面与音频联调通过 `scrcpy -s localhost:6511 --audio-codec=aac` 连接（使用 `aac` 可避开容器内 `opus` 音频编码器初始化报错）。
