# Archived Notes: Early Android Platform Explorations

This archive preserves Android-specific engineering notes from early mobile prototyping before Typologue expanded to all five target platforms (`Windows`, `Linux`, `macOS`, `Android`, and `iOS`). While the primary runtime now shares one Rust core and selectable Web / Flutter frontends across platforms, these hardware and SDK options remain useful references when tuning Android traits or low-memory mobile builds.

## Early Android Client Candidates

Before adopting a unified five-platform `Tauri v2` + Rust core architecture, three Android-first client stacks were evaluated:

- `Kotlin + Jetpack Compose`: Direct access to JVM `Kuromoji` (`com.atilika.kuromoji:kuromoji-ipadic`), `Google ML Kit On-Device Translation`, `android.speech.tts.TextToSpeech`, and `llama.cpp` over JNI with zero cross-platform UI bridge overhead, at the cost of maintaining separate desktop and iOS codebases.
- `Flutter` (`Dart` + native FFI): Evaluated for consistent high-frame-rate custom CJK reading layout across mobile devices, and retained today as one of Typologue's two selectable frontends.
- `Capacitor + Web UI`: Evaluated for reusing web typing state machines and HTML `<ruby>` layout, which later evolved into `Tauri v2` (`Rust` + `WebView` / loopback `127.0.0.1` server) to cover all five desktop and mobile platforms in one workspace.

## Valuable Android-Specific Optimizations

### Low-Thermal On-Device Translation (`Google ML Kit`)

Running unquantized neural translation continuously on mid-range phone SoCs can trigger thermal throttling. While Typologue's portable cross-platform translation path uses `CTranslate2` INT8 `OPUS-MT` archives, Android's `TranslationProvider` boundary can optionally delegate to `Google ML Kit On-Device Translation` (~30 MB per language pack via Google Play Services / `NNAPI`) for near-zero thermal cost on storage-constrained phones (noting that non-English pairs pivot through English and should be benchmarked on `ja-zh` and `ko-zh`).

### Zero-Footprint Default Speech (`android.speech.tts.TextToSpeech`)

Android's built-in `TextToSpeech` service uses system-installed offline English, Japanese, and Korean voices without adding a single megabyte to the APK, supporting both slower learner playback (`0.85x`) and natural speed (`1.0x`). Typologue uses `android.speech.tts.TextToSpeech` as the zero-download default on Android and treats imported `Sherpa-ONNX` VITS archives (`50–80 MB`) as an optional neural-voice upgrade.

### Mobile RAM Tiers and `ARMv8` Quantization

- Memory-aware model sizing: Devices with $\ge 8\text{ GB}$ RAM fit `Qwen2.5-1.5B-Instruct` (`GGUF` `Q4_K_M`, ~1.12 GB on disk, ~1.8 GiB peak RSS), whereas $4\text{--}6\text{ GB}$ RAM phones require tighter memory budgets (such as dedicated `85 MB` `OPUS-MT` translation models and eager `30 s` idle / `onTrimMemory` unloading so Android's Low Memory Killer Daemon `lmkd` never terminates the foreground app).
- `ARM` SIMD compilation: `arm64-v8a` `llama.cpp` builds enable `ARM NEON`, `dotprod`, and `i8mm` instructions, with optional `Vulkan` compute evaluation for Qualcomm Adreno and ARM Mali GPUs.

### Physical `QWERTY` and External Keyboard Handling

Inspired by physical-keyboard Android devices (such as `Zinwa` `Q25` / `P26` / `Q27` builds) as well as Bluetooth and USB keyboards, the Android host inspects `Configuration.keyboard == KEYBOARD_QWERTY` and `InputDevice` hardware IDs on incoming key events. When a physical keyboard types into the study view, the host hides the soft `InputMethodManager` keyboard — reclaiming nearly half the vertical portrait screen for the passage — and feeds raw keystrokes straight into Typologue's lenient `romaji` or `jamo` matcher without fighting `Gboard` / `Mozc` candidate popups.

### `JVM` `Kuromoji` Reference

If an Android-only Kotlin helper module ever needs standalone JVM tokenization, `com.atilika.kuromoji:kuromoji-ipadic` (`Apache 2.0`, ~15–20 MB) produces token surfaces and readings compatible with Typologue's Rust `Lindera` (`IPADIC`) pipeline.

## Containerized Android Testing (`Redroid` + `scrcpy`)

Minimum Android support targets `Android 11` (`API 30`) / `Android 12` (`API 31`):

- Containerized verification runs against `redroid/redroid:11.0.0-latest` (`ADB` port `6511`) and `redroid/redroid:12.0.0-latest` (`ADB` port `6512`) at `1080x1920`, `480 dpi`.
- Interactive visual and audio debugging connects via `scrcpy -s localhost:6511 --audio-codec=aac` (avoiding `opus` encoder initialization issues inside `Redroid`).
