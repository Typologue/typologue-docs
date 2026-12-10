# Procedural Archive: Initial Android-Specific Architecture and Low-Level Optimizations

This archive preserves the `Android`-specific technical decisions, SDK choices, and mobile hardware optimizations from the initial single-platform design draft (`../design-draft/language-typing-learn/langtype-android-design-pack/`) and container setup notes (`../../environments/SETUP.md`). Even as the project targets five platforms (`Windows`, `Linux`, `macOS`, `Android`, `iOS`), these notes serve as an engineering reference whenever tuning the `Android` backend trait or building `Android`-native modules.

---

## 1. Original `Android`-First Stack Options (Historical Context)

In the initial `Android`-only exploration, three `Android` client stacks were evaluated prior to adopting the five-platform shared responsive UI strategy:

- `Kotlin + Jetpack Compose` (original `Android`-only primary pick): Directly consumed `JVM` `Kuromoji` (`com.atilika.kuromoji:kuromoji-ipadic`), `Google ML Kit On-Device Translation`, `android.speech.tts.TextToSpeech`, and `llama.cpp` via `Android` `JNI` with zero cross-language UI bridge overhead.
- `Flutter` (`Dart` + `MethodChannel` / `FFI`): Evaluated for fast custom typography painting and cross-mobile reuse.
- `Capacitor + React / Vue`: Evaluated for reusing `Web` typing state-machine patterns (`Qwerty Learner` / `Monkeytype`), which subsequently evolved into the stronger cross-platform `Tauri v2` (`Rust` + `WebView` / `Local HTTP`) candidate for covering `Windows`, `Linux`, `macOS`, `Android`, and `iOS` simultaneously.

---

## 2. Valuable `Android` Low-Level Optimizations Retained as Platform Traits

### 2.1 Zero-Thermal On-Device Translation (`Google ML Kit`)

- Why it matters on phones: Continuous neural machine translation on mid-range mobile SoCs can cause CPU throttling if run unquantized. `Google ML Kit On-Device Translation` uses compact $\approx 30\text{ MB}$ language packs optimized via Google Play Services / `NNAPI` delegates, translating sentences offline in milliseconds with negligible battery drain or heat.
- How to leverage in cross-platform builds: While `Windows`, `Linux`, `macOS`, and `iOS` use the portable `ONNX Runtime` / `CTranslate2` (`MarianMT` / `OPUS-MT` `INT8`) translation engine, the `Android` backend implementation of `TranslationProvider` can optionally delegate to `ML Kit` via `JNI` to save storage and thermals on memory-constrained phones.

### 2.2 Zero-Footprint Offline Speech (`android.speech.tts.TextToSpeech`)

- Why it matters on phones: `Android` ships a built-in system `TextToSpeech` service backed by downloadable offline Google voice packs for English, Japanese, and Korean at zero APK/bundle size cost, supporting speech-rate scaling (`0.85x` learner rate vs. `1.0x` natural rate).
- How to leverage in cross-platform builds: Expose `android.speech.tts.TextToSpeech` as the zero-download default `TtsProvider` on `Android`, with `Sherpa-ONNX` (`Piper` / `VITS` / `Kokoro`, $50\text{--}80\text{ MB}$) offered as an optional high-naturalness neural voice upgrade unified across all five platforms.

### 2.3 Mobile `RAM` & `ARMv8` Quantization Guardrails for `Qwen2.5`

- Tiered model selection by device memory: Offer `Qwen2.5-1.5B-Instruct` (`GGUF` `Q4_K_M`, $\approx 1.05\text{ GB}$ disk, $\approx 1.5\text{ GB}$ peak `RAM`) as default on $\ge 8\text{ GB}$ `RAM` devices, and automatically recommend `Qwen2.5-0.5B-Instruct` (`GGUF` `Q4_K_M`, $\approx 380\text{ MB}$ disk, $\approx 700\text{ MB}$ `RAM`, $20\text{--}40\text{ tok/s}$) on $4\text{--}6\text{ GB}$ `RAM` phones.
- `ARM` SIMD & mobile GPU flags: Compile `llama.cpp` for `arm64-v8a` with `ARM NEON`, `dotprod`, and `i8mm` instructions enabled (plus optional `Vulkan` compute backend for Qualcomm Adreno and ARM Mali GPUs).
- Historical completion trigger and delayed context eviction (superseded by [the active scheduling design](../subsystems/local-analysis.md#4-scheduling-and-lifecycle)): Render the 6-cell passage-completion overview immediately upon typing the final character while spawning `Qwen2.5` inference on a background worker thread; automatically free the `llama_context` / `KV` cache 30 seconds after summary completion if the user leaves the summary screen so `Android`'s `lmkd` (Low Memory Killer Daemon) does not terminate the app.

### 2.4 Physical `QWERTY` & External Keyboard Handling on `Android`

- Inspired by `Zinwa` physical-keyboard `Android` phones (`Q25` / `P26` / `Q27`) and `Bluetooth` / `USB` keyboards: listen to `Configuration.keyboard == KEYBOARD_QWERTY` and `KeyEvent` hardware device IDs to suppress the soft `InputMethodManager` (`IME`) automatically, reclaiming almost half the vertical viewport for ghost-text lines.
- Bypassing OS Japanese `IME` composition: By capturing raw `QWERTY` key events and driving the app's internal lenient `romaji` state machine directly, learners never wrestle with `Gboard` / `Mozc` kanji candidate selection popups during immersive passage practice.

### 2.5 `JVM` `Kuromoji` Reference

- If a `Kotlin` / `JNI` helper module is ever compiled specifically for `Android`, `com.atilika.kuromoji:kuromoji-ipadic` (`Apache 2.0`, $\approx 15\text{--}20\text{ MB}$) remains a battle-tested `JVM` reference matching the output schema of `Rust` `Lindera` (`IPADIC` / `UniDic`).

---

## 3. Containerized `Android` Verification Baseline (`Redroid` + `scrcpy`)

Per `../../environments/SETUP.md`, minimum `Android` OS support targets `Android 11` (`API 30`) or `Android 12` (`API 31`, never requiring higher than `API 31` as minimum SDK):

- Local containerized `Android` test targets run via `Redroid` (`redroid/redroid:11.0.0-latest` on `ADB` port `6511` and `redroid/redroid:12.0.0-latest` on `ADB` port `6512` at `1080x1920`, `480 dpi`).
- Audio-enabled visual debugging connects via `scrcpy -s localhost:6511 --audio-codec=aac` (avoiding `opus` encoder initialization errors inside `Redroid`).
