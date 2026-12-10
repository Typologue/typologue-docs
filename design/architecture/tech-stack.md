# Cross-Platform Technical Stack and Zero-Cost Resource Architecture

The prototype maintains both a TypeScript frontend and a Flutter Web frontend. Each build packages one frontend in the same Tauri shell and calls the same Rust core and platform interface. Section 2 retains the original framework exploration. [Draft build contract](runtime-and-language-packs.md#runtime-and-build)

## 1. Selectable Responsive Frontends and Platform-Optimized Native Engine

Typologue uses two selectable responsive frontends over a shared Rust engine. It targets Windows, Linux, macOS, Android and iOS through a platform interface.

- UI consistency without duplicate state logic: Ghost-text rendering, three-layer `Ruby` layout, `romaji` / `jamo` keystroke matching, and responsive breakpoint switching are pure presentation and deterministic state-machine concerns. Both clients use the same Rust input plans and checkpoints. Native interaction tests exercise the same study combinations in each build.
- Compute profiles: Feed parsing, SQLite lookup, and tokenization use the CPU. Translation, TTS, and local instruction models can use supported platform acceleration. Measure each workload and device profile for latency, peak memory, and energy use.
- Native shell + local HTTP server dual delivery: Keeping the UI decoupled over an asynchronous `EngineBridge` lets desktop builds expose the exact same backend engine either through an embedded native window or through a local loopback HTTP/WebSocket daemon (`127.0.0.1`) for `Chrome` / `Firefox` users without rewriting a line of UI or NLP logic.

---

## 2. Cross-Platform Framework Candidates

### Candidate A (Recommended Primary): `Tauri v2` (`Rust` Core Engine + `TypeScript` / `React` or `Svelte` Responsive UI)

- Coverage: Native desktop (`Windows` WebView2, `Linux` WebKitGTK, `macOS` WKWebView) + native mobile (`Android` System WebView, `iOS` WKWebView) + instant support for the optional desktop `Rust` (`Axum`) local HTTP server mode in `Chrome` / `Firefox`.
- Why it excels here:
  - Native HTML `<ruby>`, `<rt>`, and CSS Grid/Flexbox handle complex multi-line CJK three-layer annotations (`romaji` + `furigana` + kanji) and responsive mobile-to-widescreen reflow with minimal layout code.
  - Tiny installer footprint ($\approx 8\text{--}15\text{ MB}$ before offline packs) compared to `Electron`.
  - A single `Rust` workspace owns `SQLite` (`rusqlite`), `RSS` & `Readability` scraping, Japanese tokenization (`Lindera` / `Vibrato`), `llama.cpp` bindings (`llama-cpp-2`), `ONNX Runtime` (`ort`), and `Sherpa-ONNX`, invoking platform GPU flags (`metal`, `vulkan`, `cuda`, `neon`) at compile time per target triple.
- Watch-out & mitigation: On older `Android` devices (such as `Android 11` / `12`), ensure `System WebView` hardware acceleration is enabled and avoid heavy DOM reflows during typing by mutating character CSS classes within pre-allocated sentence token spans.
- Android Web builds target Chromium 83 for the original Android 11 WebView. The Tauri host holds its initial library request until the shared engine has finished opening the starter pack and study database. [Android verification](../../verification/android.md) · [Vite build target](https://v7.vite.dev/config/build-options)

### Candidate B (Strong Alternative): `Flutter` (`Dart` Responsive UI + `Rust` / `C++` Core via `flutter_rust_bridge`)

- Coverage: `Windows`, `Linux`, `macOS`, `Android`, and `iOS` via `Impeller` / `Skia` self-rendered GPU canvas.
- Why consider it: Pixel-identical rendering independent of OS WebView versions, deterministic $120\text{ Hz}$ caret animations, and mature mobile IME/hardware keyboard focus management.
- Trade-off: Custom `RichText` / `CustomPainter` layout is required for three-layer wrapping `Ruby` annotations, and supporting the desktop `HTTP Server + Browser` mode requires compiling a separate `Flutter Web` bundle alongside native builds.

### Candidate C: `Compose Multiplatform` (`Kotlin` UI + `JVM` / `Kotlin Native` FFI)

- Coverage: `Android`, `iOS`, and Desktop `JVM` (`Windows`, `Linux`, `macOS`).
- Trade-off: Excellent `Android` ergonomics (direct access to `JVM` `Kuromoji` and `Android` SDKs), but desktop distributes a bundled `JRE` ($\ge 60\text{ MB}$), `C++` / `Rust` FFI bindings must be maintained separately for `JNI` and `Kotlin/Native` (`iOS`), and it does not naturally serve a lightweight HTML/DOM browser mode.

---

## 3. Platform-Specific Optimization Matrix for the Native Engine

While the `Rust` / `C++` engine exposes a single `EngineBridge` contract, build profiles enable platform-specific low-level backends:

| Subsystem | Portable Core | `Windows` & `Linux` Optimization | `macOS` & `iOS` Optimization | `Android` Optimization |
| :--- | :--- | :--- | :--- | :--- |
| Morphological NLP & Keystream | `Rust` `Lindera` (`IPADIC` / `UniDic`) + algorithmic Hangul `jamo` (`0xAC00`) | `x86_64` `AVX2` / `ARM64` native static link | Universal binary (`ARM64` + `x86_64`) static link | `ARM64-v8a` native `.so` (or `JVM` `Kuromoji` archive option) |
| Lexicon & User Store | `SQLite` (`FTS5` + `B-Tree`, `WAL` mode, memory-mapped `mmap_size`) | Local `AppData` / `XDG_DATA_HOME` with OS page-cache `mmap` | `Application Support` / `iOS` sandbox container | App-specific storage with bounded `mmap` for $4\text{--}6\text{ GB}$ RAM devices |
| Sentence translation | INT8 MarianMT or OPUS-MT via ONNX Runtime by default, with CTranslate2 as a candidate | CPU with target-specific optimizations | Evaluate compatible Core ML execution providers | Evaluate ONNX device providers or use the optional Google ML Kit integration |
| Local article and sentence analysis | llama.cpp and Qwen2.5-Instruct GGUF, with 1.5B and 0.5B Q4_K_M as evaluation tiers | Vulkan, optional CUDA, and x86 SIMD or other native CPU fallback | Metal and CPU fallback | ARM CPU fallback and optional device acceleration to validate |
| Offline `TTS` Synthesis | `Sherpa-ONNX` (`Piper` / `VITS` / `Kokoro`, $\approx 50\text{--}80\text{ MB}$/lang) | `Sherpa-ONNX` primary; `SAPI` (`Windows`) / `speech-dispatcher` (`Linux`) fallback | `Sherpa-ONNX` primary; `AVSpeechSynthesizer` zero-size fallback | `android.speech.tts.TextToSpeech` zero-size default; `Sherpa-ONNX` neural upgrade |

The Linux draft can synthesize words, sentences, and available summaries through an installed eSpeak NG voice. The player reads a passage without a whole-passage recording in bounded sentence clips. It uses the same local PCM player as packaged clips. The platform-specific providers in the table are the cross-platform rollout targets. [Draft speech binding](engine-protocol.md#24-draft-local-speech-binding)

The desktop hosts accept a local CTranslate2 companion for dedicated sentence translation. Android, iOS and iPadOS builds can link a CPU-only CTranslate2 and SentencePiece runtime into the application. The desktop and mobile setups accept the same managed model archive and retain results in the existing sentence cache. The first tested direction uses INT8 OPUS-MT Japanese to English. Desktop companion setup (`app/README.md`) · Android setup (`app/README.md`) · iOS and iPadOS setup (`app/README.md`) · [OPUS-MT conversion](https://opennmt.net/CTranslate2/guides/opus_mt.html)

---

## 4. Curated Zero-Cost Public Content & Lexicon Sources

Local linguistic assets remain free of commercial API fees and use manual file import. Release automation can publish language data in a portable exchange format such as JSON. The app builds the compact local database during import. Models retain runtime-native payloads such as `.gguf`. [Resource storage formats](storage-and-backup.md#31-published-pack-and-local-installation-formats)

- Public `RSS` & `JSON` feeds (configured in `configs/rss_sources.json`, cleaned locally via `Mozilla Readability` port):
  - Japanese: `NHK News Web Easy` (public `news-list.json` + native `<ruby>` HTML, `N4-N3`), `NHK News` official `RSS`, `Yahoo! Japan News` `RSS`.
  - English: `VOA Learning English` `RSS` (`A2-B1`), `BBC News` `RSS`, `NPR` `RSS`.
  - Korean: `Yonhap News` RSS, `Hankyoreh` RSS, and the Korean entertainment news RSS published by KBS WORLD Radio. [KBS WORLD Radio RSS catalog](https://world.kbs.co.kr/service/about_rss.htm?lang=k)
  - Wikipedia: The English and Japanese editions publish daily featured excerpts through their Atom feeds. The Korean edition's reviewed featured articles come from its Korean featured-article category in the MediaWiki Action API. Import the article lead and retain a link to the publisher. [MediaWiki category members](https://www.mediawiki.org/wiki/API:Categorymembers) · [Korean featured articles](https://ko.wikipedia.org/wiki/위키백과:알찬_글)
- Authoritative open-source offline dictionaries:
  - Japanese ($\approx 35\text{--}45\text{ MB}$ total): `JMdict` / `EDICT2` + `KANJIDIC2` (`CC BY-SA 4.0`, $200\text{k}+$ entries, $\approx 18\text{--}25\text{ MB}$ indexed `SQLite`) + `IPADIC` / `UniDic` morphological lexicon ($\approx 15\text{--}20\text{ MB}$). The current draft uses the pinned IPADIC binary from Lindera 6.2.0, with 10.5 MB in the upstream ZIP and 47.5 MB of installed morphology data per pack release. [Draft pack format](runtime-and-language-packs.md#portable-pack-format-1)
  - English ($\approx 10\text{--}45\text{ MB}$ total): `ECDICT` (`MIT`, $770\text{k}$ entries with IPA, `CET` / `IELTS` / `TOEFL` tags; core $60\text{k}$ subset $\approx 8\text{ MB}$, full $\approx 45\text{ MB}$) + `Princeton WordNet 3.1` (`BSD`, $\approx 12\text{ MB}$) + `CMU Pronouncing Dictionary` ($\approx 3\text{ MB}$).
  - Korean ($\approx 20\text{--}30\text{ MB}$ total): National Institute of Korean Language `KRDict` (`CC BY-SA`, $50\text{k}$ core entries with multilingual glosses in `ZH` / `EN` / `JA`).
  - Multilingual expansion fallback: `Kaikki.org` pre-parsed `Wiktionary` `JSONL` dumps.

---

## 5. Summary of Retained Android-Specific Optimizations

Even under a unified five-platform architecture, `Android` phones have tighter thermal envelopes, stricter background OOM killers ($4\text{--}8\text{ GB}$ shared RAM), and hybrid touch/hardware input transitions. Our platform trait preserves the key `Android` optimizations from the initial draft (archived in full at `docs/archive/android_initial_notes.md`):

- Optional `Android` native `Google ML Kit` & `TextToSpeech` providers: Exposed behind the `TranslationProvider` and `TtsProvider` traits on `Android` so low-storage users can start practicing immediately with zero neural voice download and $\approx 30\text{ MB}$ battery-cool sentence translation.
- Aggressive `LLM` lifecycle & `Q4_K_M` memory pressure guard: On `Android` (and `iOS`), `Qwen2.5` loads lazily when an eligible article analysis job starts, publishes validated results while the UI remains interactive, selects the model tier by the validated device profile, and releases model and context memory after the configured idle period.
- Minimum `Android 11` / `12` (`API 30` / `31`) compatibility & hardware keyboard listener: Retains containerized `Redroid` (`Android 11` / `12`) + `scrcpy` verification workflows and automatic soft-IME suppression whenever physical `Bluetooth` / `USB` or integrated `QWERTY` key events arrive.
  - The Android shell checks the input device before forwarding the key to the IME. A physical alphabetic key can hide the system IME while the Study editor stays focused. Both frontends limit the policy to their active typing field and shared preference. [Input device classification](https://developer.android.com/reference/android/view/InputDevice) · [System keyboard insets](https://developer.android.com/reference/android/view/WindowInsetsController)

---

## 6. Consolidated Exploration Details and Status

The initial naming and technical-stack notes were consolidated into `design/` on 2026-12-06. Sections 1 through 5 above retain the architecture, framework comparisons, portable subsystems, dictionary sources, and Android-specific provider choices. The following details preserve remaining alternatives and clarify where later specifications supersede the exploration.

- Japanese input scope: The tolerant romaji pipeline was intended to accept Hepburn and Kunrei variants. This clarifies the accepted lenient-matching requirement, including the examples in roadmap Phase 1; it does not introduce an OS IME dependency. Hangul decomposition uses the syllable offset $c - \mathtt{0xAC00}$ before deriving jamo components.
- Historical translation alternative: `Bergamot` was listed alongside `MarianMT` and `OPUS-MT` for cross-platform offline translation, with an exploratory package estimate of $30\text{--}60\text{ MB}$ per language pair. Retain `Bergamot` as an unevaluated alternative; the current planned portable path remains `CTranslate2` / `ONNX Runtime` with quantized `MarianMT` / `OPUS-MT`, plus the optional Android `Google ML Kit` provider. Package size and runtime performance require implementation measurements rather than treating exploration estimates as guarantees.
- Historical UI performance rationale: The Flutter exploration cited $60\text{--}120\text{ fps}$ custom rendering, fine-grained hardware and soft-keyboard handling, and `flutter_rust_bridge` for native NLP and inference. These remain reasons to retain Flutter as an alternative, not measured acceptance results. The Tauri rationale was shared frontend and Rust engine code between native shells and local browser delivery, native HTML ruby, and a small installer; Compose Multiplatform retained Android ergonomics at the cost of separate JNI and Kotlin/Native bindings. Their current comparative status remains defined in section 2.
- Historical keyboard example: `Ctrl+R` appeared alongside `Tab` and `Alt+S` as an example of keyboard-driven flow, without an assigned action. It is not an additional default shortcut. The current mapping is defined by `configs/default_settings.json` and roadmap Phase 4: `Tab` retries the sentence, `Alt+S` speaks the sentence, `Alt+W` speaks the word, `Alt+T` toggles translation, and `Alt+N` skips the token.
- Historical optional API proposal: The exploration retained a user-configured OpenAI-compatible endpoint alongside local `Qwen2.5-1.5B-Instruct` / `Qwen2.5-0.5B-Instruct` inference through `llama.cpp` with `GGUF` `Q4_K_M`, CPU fallback, Metal, and Vulkan. The local model path is the offline design. The proposal is recorded here as history. Active article analysis uses local providers and follows the network boundary in `design/AGENTS.md`.

### 6.1 Consolidation Coverage

The standalone source was titled `Naming Shortlist and Cross-Platform Architecture Notes`. Its content is now maintained in the following design documents, so no design requirement depends on retaining the original file outside `design/`.

| Original section | Durable destination | Acceptance or preservation status |
| --- | --- | --- |
| 1. Core Product Identity | PRD sections 1, 2, and 3; README platform scope; roadmap Phases 1 and 4. | Accepted typing-to-read interaction, calm immersion, physical-keyboard inspiration, five-platform scope, local-first privacy, optional local desktop server, and deferred standalone browser execution. |
| 2. Finalist Names and Conference-Style Expansions | [Product naming record](../product/naming.md), sections 1 through 5. | Typologue accepted; finalist etymologies, four proposed descriptions, all runner-ups, and reported name collisions preserved as history. Availability claims remain unverified historical observations. |
| 3. Competitive Landscape and Cross-Platform Rationale | PRD sections 1.1 and 1.2; naming record section 2; roadmap Phase 4. | Original comparison examples and reported gaps retained as historical rationale. Portable backups remain planned; user-managed folder transfer remains optional exploration. |
| 4. Technical Stack Adjustments for All-Platform Support | This document, sections 2 through 6; PRD responsive layouts; data contracts; resource configurations; roadmap Phases 1 through 4; [Android archive](../archive/android_initial_notes.md). | Tauri recommended, Flutter alternative, Compose candidate; Lindera / Vibrato and IPADIC / UniDic, romaji / jamo handling, compressed SQLite dictionaries, offline translation, local Qwen, speech providers, and adaptive input retained. Bergamot, timing and size estimates, legacy shortcut examples, and the optional API proposal retain the explicit status above. |

The original Android-only Kotlin / Jetpack Compose, JVM Kuromoji, Google ML Kit, and native TextToSpeech baseline remains in the Android archive. Later platform-specific refinements, such as Android native speech as the zero-download default with Sherpa-ONNX as an upgrade, take precedence over the exploration's generalized cross-platform speech wording.


---

## 7. Framework and Inference Research

### 7.1 Shared Engine, Application Builds, and Transport

Keep article parsing, SQLite, resource packs, inference scheduling, and analysis storage in a separate Rust library. The library defines the business operations and provider interfaces. Place shell-specific IPC types, plugin initialization and binding code in the calling application or its adapter. The desktop loopback HTTP host can use the same library.

| UI candidate | Shared engine and application bridge | Responsive layout and deployment |
| --- | --- | --- |
| Tauri with TypeScript Web UI | Tauri commands for requests and channels for events. Kotlin and Swift plugins connect platform facilities to the app. | CSS Grid, Flexbox, viewport and container queries support text flow. Test multi-layer ruby, keyboard input and scaling across system WebViews. A desktop local HTTP host can serve the same web assets with an HTTP adapter. |
| Flutter with Dart | A separate Rust adapter uses flutter_rust_bridge. Flutter platform channels connect Swift or Kotlin. | LayoutBuilder and MediaQuery adapt the widget tree. Shared Flutter rendering gives consistent widget behavior. Prototype multiline annotations and text selection. Browser delivery uses its own Flutter Web build. |
| Compose Multiplatform with Kotlin | Call a Rust or C++ core through JVM/JNI or Kotlin/Native C interop. Kotlin can share application code. | An alternative for teams prioritizing Kotlin. JVM desktop, native mobile, and the browser path use different runtime integrations. |
| Qt Quick with QML | QML exposes C++ through QObject properties, methods and signals. | Candidate for a C++-centered codebase. |
| Avalonia with C# and XAML | The C# host can use P/Invoke to call native libraries with a C ABI. | Candidate for a .NET-centered codebase. Verify the selected runtime and OS versions against the platform support matrix. |

Tauri remains the recommended first UI prototype for HTML ruby and browser asset reuse. Flutter is the primary comparison for rendering consistency and input behavior. The two can coexist as independent app roots under one repository with a common Cargo workspace. Each ships separately and needs its own UI and platform packaging tests. A comparison prototype can run the same article, engine contract, and data in both builds. Release coverage for a second shell remains open. [Tauri architecture](https://v2.tauri.app/concept/architecture/), [Tauri commands and channels](https://v2.tauri.app/develop/calling-rust/), [Flutter responsive layout](https://docs.flutter.dev/ui/adaptive-responsive/general), [Flutter Rust Bridge Cargo workspaces](https://cjycode.com/flutter_rust_bridge/guides/how-to/cargo-workspaces), [HTML ruby](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/ruby), [Compose platform support](https://kotlinlang.org/docs/multiplatform/supported-platforms.html), [Qt QML integration](https://doc.qt.io/qt-6/qtqml-cppintegration-overview.html), [Avalonia platforms](https://docs.avaloniaui.net/docs/supported-platforms).

### 7.2 Inference Runtime Candidates

| Candidate | Integration | Role |
| --- | --- | --- |
| llama.cpp and llama-cpp-2 | C/C++ GGUF runtime embedded in Rust through bindings. Upstream includes Android builds and an iOS XCFramework. | Baseline for shared LLM inference. Validate model profile and backend in each minimum device build. |
| Ollama | Separate, locally installed HTTP service with model management. Its runtime options include a llama.cpp path and other backends. | Desktop development comparison. Record runtime, model residency, and actual settings in measurements. |
| mistral.rs | Rust LLM runtime with an embeddable Rust SDK and Qwen2.5 GGUF support. | First Rust runtime comparison. Check Android and iOS packaging, latency, and memory before broader adoption. |
| Candle | Rust ML framework with tensor and model components. | Candidate when the app needs direct control of loading, decoding, and streaming. |
| MLC LLM | Android and iOS SDKs and their own model build workflow. | Mobile runtime comparison when the baseline misses a device target. |
| ONNX Runtime with ort or tract | ort binds ONNX Runtime. tract is a Rust graph inference library. | Evaluate operator support and performance for each exported translation or other task-specific model. |

Compare on the same device with the same model artifact and input where supported. Match context, quantization, output limit, and sampling settings, and record actual hardware backend and model residency. Measure cold and warm time to first usable result, total latency, and peak memory before comparing token throughput. These are research options and a planned baseline. The project has no comparative runtime measurements yet. The [local article analysis design](../subsystems/local-analysis.md) defines the workload and acceptance checks. [llama.cpp builds](https://github.com/ggml-org/llama.cpp/releases), [llama-cpp-2](https://docs.rs/llama-cpp-2/latest/llama_cpp_2/), [Ollama API](https://docs.ollama.com/api/introduction), [Ollama backend integration](https://github.com/ollama/ollama/blob/main/llama/README.md), [mistral.rs SDK](https://docs.mistralrs.dev/guides/rust/getting-started/), [mistral.rs GGUF support](https://docs.mistralrs.dev/reference/gguf-support/), [Candle](https://github.com/huggingface/candle), [MLC Android](https://llm.mlc.ai/docs/deploy/android.html), [MLC iOS](https://llm.mlc.ai/docs/deploy/ios.html), [ort](https://github.com/pykeio/ort), [tract](https://github.com/sonos/tract).
