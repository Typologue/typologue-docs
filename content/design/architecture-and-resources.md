# Architecture and Offline Resources

Typologue is organized across three independent repositories — `typologue-app` (application code), `typologue-resources` (optional language packs and offline models), and `typologue-docs` (documentation) — so the application itself stays lightweight, builds cleanly with zero bundled corpora, and runs identically across `Windows`, `Linux`, `macOS`, `Android`, and `iOS`.

## Shared Rust Engine and Dual Selectable Frontends

```text
+-----------------------------------------------------------------------------------+
|                        SELECTABLE WEB OR FLUTTER FRONTEND                         |
|  - Responsive Shell: Bottom Tab Bar (< 768 px) <-> Left Navigation Rail (>= 768)  |
|  - Optimistic Input Preview, Multi-Layer Ruby Layout & Keyboard Focus Restoration |
+-----------------------------------------+-----------------------------------------+
                                          |
                              Transport-Agnostic EngineBridge
                  +-----------------------+-----------------------+
                  | Native App Mode                               | Desktop Browser Mode
                  v                                               v
    [Tauri v2 In-Process IPC]                       [Local HTTP/WS Server 127.0.0.1]
    (Windows, Linux, macOS, Android, iOS)           (Chrome / Firefox + typologue-daemon)
                  \                                               /
                   +----------------------+----------------------+
                                          v
+-----------------------------------------------------------------------------------+
|                          SHARED RUST CORE (typologue crate)                       |
|  - Practice Sessions, Kana-Graph Lenient Romaji Matcher & Hangul Jamo Splitter    |
|  - Bundled SQLite Store, Immutable Article Revisions & Portable ZIP Backups       |
|  - RSS/Atom/HTML/EPUB Importers, Lindera IPADIC Tokenizer & Offline Dictionaries  |
|  - Warm Local LLM Runner, OPUS-MT Translation, Sherpa-ONNX TTS & Remote LLM Wire  |
+-----------------------------------------------------------------------------------+
```

- Single business core, zero duplicated domain logic: Tokenization, romaji and jamo matching rules, SQLite persistence, backup archives, resource verification, and local/remote model orchestration live once in the Rust `typologue` crate. Both frontends render the same typing plans and share an isomorphic client-side input preview so keystrokes paint in under $9\text{ ms}$ without waiting for an IPC round-trip.
- Why Tauri v2 with both Web and Flutter frontends: Each application build packages one selected frontend inside the same Tauri v2 shell (Linux `.deb`, macOS `.app`/`.dmg`, Windows NSIS `.exe`, Android 11+ `APK`, and iOS/iPadOS 15+ app bundle, plus desktop `--browser` `.tar` archives served over `127.0.0.1` via `typologue-daemon`), avoiding Electron's multi-hundred-megabyte bundled Chromium overhead:
  - The TypeScript + HTML/CSS Web frontend produces the smallest installers (targeting Chromium 83 compatibility on older Android 11 System WebViews while mutating CSS classes on pre-allocated token spans to avoid heavy DOM reflows), uses native OS font rendering, and lays out multi-layer CJK `<ruby>` naturally with CSS Grid and Flexbox.
  - The Dart + CanvasKit/Skia Flutter frontend delivers pixel-identical rendering across operating systems with custom multi-layer reading layout and caret animation. On Android, the Flutter launcher probes WebAssembly compilation under the app's Content Security Policy before loading CanvasKit and displays localized offline WebView update guidance if an older system WebView blocks compilation.
  - `Compose Multiplatform` (alongside `Qt Quick` and `Avalonia`) was evaluated early on for its strong Android ergonomics, but maintaining a bundled desktop `JRE`, separate `JNI` and `Kotlin/Native` FFI bindings, and separate browser bundles added unnecessary friction compared to a single Cargo + Tauri workspace.
- Why `llama.cpp` for local LLM inference: Comparative Linux CPU benchmarks across `llama.cpp`, `mistral.rs`, `KoboldCpp`, `Ollama`, `llamafile`, and `vLLM` (as well as evaluating `Candle`, `MLC LLM`, and `ONNX Runtime`) selected `llama.cpp` for its reliable GGUF architecture coverage, predictable `~1.1–1.8 GiB` peak RSS on `1.5B` `Q4_K_M`, clean loopback server / CLI lifecycle, and controllable CPU thread bounds (defaulting to `2`–`6` threads so typing and UI rendering stay responsive).

## Platform Capabilities Across Desktop and Mobile

| Capability | Portable Core | Windows and Linux | macOS and iOS / iPadOS | Android (`API 30+`) |
| --- | --- | --- | --- | --- |
| Tokenization and input matching | Rust `Lindera` (`IPADIC`), Hangul jamo ($c - \mathtt{0xAC00}$), kana-graph romaji matcher | Native `x86_64` / `ARM64` (Linux linked against Ubuntu 22.04 `glibc 2.35` baseline) | Native `ARM64` / `x86_64` static linkage | `arm64-v8a` native `.so` with 16 KiB ELF/ZIP page alignment |
| Dictionaries and study storage | Bundled `SQLite` (`WAL` mode, `B-Tree` + `FTS5` indexes) | Local `AppData` / `XDG_DATA_HOME` | `Application Support` / iOS app sandbox (`Documents` exposed for `Files` transfers) | Private app storage with bounded memory-map budgets |
| Offline sentence translation | `CTranslate2` INT8 `OPUS-MT` archives (`Bergamot` / `ONNX` noted as alternatives) | Managed local companion runner | Managed desktop runner / linked mobile CPU runtime | Linked CPU `CTranslate2` runtime (optional `Google ML Kit` trait noted in archive) |
| Local language models | `llama.cpp` GGUF (`Qwen2.5-1.5B` / `Qwen3-4B` `Q4_K_M`) | Lazy loopback `llama-server` subprocess (`60 s` idle unload) | Lazy `llama-server` on macOS; in-process worker thread on iOS | In-process worker thread (`30 s` idle, background & `onTrimMemory` unload) |
| Offline speech playback | Pack audio (`MP3` / `WAV`) -> `Sherpa-ONNX` VITS -> OS native TTS | `Sherpa-ONNX` + Windows `SAPI` / Linux `eSpeak NG` | `Sherpa-ONNX` + macOS `say` / iOS `AVSpeechSynthesizer` | `android.speech.tts.TextToSpeech` zero-size default + `Sherpa-ONNX` neural upgrade |
| Network & TLS retrieval | Public HTTPS feeds, article fetch (`curl` desktop / system TLS mobile), NAT64 guard | `curl` with redirect & private-IP checks | Apple `Network` framework + system trust store | Android system `SSLSocketFactory` verifying resolved endpoints |
| Hardware keyboard handling | Direct key capture + optional soft-keyboard suppression | Desktop physical keyboard by default | `GCKeyboard` detection applying `inputmode="none"` after IME commit | `InputDevice` physical QWERTY detection hiding soft IME while typing |

Additional Android-specific hardware notes from early mobile prototyping (including optional `Google ML Kit` zero-thermal translation, `TextToSpeech` defaults, and `Redroid` container testing) are preserved in [Archived Android Notes](archive/android_initial_notes.md).

## Empty First-Run Startup and Four External Resource Packages

A fresh Typologue installation starts cleanly with an empty in-memory resource shell (`typologue-empty`) — zero bundled lessons, dictionaries, or audio — plus a lightweight metadata catalog (`app/shared/configs/recommended_packs.json`, occupying `0 B` of user storage) that lists per-language Language Packs and optional Corpus Packs. Learners can paste text, import `.txt` / `.md` / `.epub` files, read public URLs, or connect a remote LLM API right away, and import any combination of per-language `.typopack` packs and offline models at any time through `Resources -> Import`:

### 1. Per-Language Language Packs and Optional Corpus Packs (`.typopack`)

A `.typopack` archive is a language-agnostic uncompressed `USTAR` tar archive starting with a UTF-8 `manifest.json` (`schemaVersion: 1`) that declares the pack `id`, optional `packKind` (`"language"` or `"corpus"`), `language` BCP 47 tag, positive integer `revision`, supported `{id, target, reference}` study tracks, publisher `sources` (with attribution, licenses, and optional `discoverGroup` sharing a Discover filter pill across multi-lesson courses), optional `lessonSequences` (linking multi-lesson courses for `Next Lesson`), and every payload file's exact byte size and lower-case `SHA-256` digest.

Typologue publishes `.typopack` archives strictly **by language** without bundling multiple languages together, and the engine layers multiple installed packs simultaneously at runtime:

- Language Pack (`typologue-lang-<lang>.typopack`, `packKind: "language"`): Complete linguistic foundation for one language — full offline dictionary (`dictionary.sqlite3`), lexical relations, classifications/exam tags, grammar catalogs, parallel `Tatoeba` example pairs (`translations.sqlite3`), and script-specific modules such as `Lindera` `IPADIC` morphology and lenient Japanese romaji rules.
- Corpus Pack (`typologue-corpus-<lang>.typopack`, `packKind: "corpus"`): Optional curated reading materials for one language — short lessons, situational dialogues (`lessons.json`), complete public-domain literary works (`works.json`), and accompanying lesson audio (`voice/`).

| Payload Kind | Path inside Pack | Contents |
| --- | --- | --- |
| `curriculum` | `lessons.json` | Graded short lessons and dialogues with speaker labels, tokenized units, readings, contextual `pronunciation`, sentence translations, grammar annotations, and optional summaries |
| `works` | `works.json` | Complete public-domain literary works (including multi-revision reading updates, zero-based `chapters`, `paragraphEnd` flags, `sourceRuby`, and verified reading slices) |
| `dictionary` | `dictionary.sqlite3` | Indexed read-only SQLite dictionary senses, inflections, reading restrictions, KANJIDIC2 kanji records, CMUdict ARPAbet pronunciations, KRDict publisher grades, OpenJLPT / ECDICT exam tags, and lexical relations |
| `morphology` | `morphology/lindera-ipadic/*` | Pinned compiled `IPADIC 2.7.0` (`Lindera 6.2.0`) morphological dictionary for offline Japanese segmentation of newly imported texts |
| `grammar` | `grammar/*.json` | Independently versioned Japanese (`japaneseSequence`, `sourceAlias`), Korean (`finalHangulWord`, `koreanProspective`, `koreanGoConnective`, `koreanJiConnective`), and English construction and expression catalogs |
| `classification` | `classification/*.json` | Independently versioned curriculum and exam level mappings linked to exact dictionary senses and grammar constructions |
| `romaji` | `romaji/japanese-romaji.json` | Complete IME-grade lenient Japanese romaji mapping table (Hepburn, Kunrei, Nihon-shiki, `x-`/`l-` small kana, sokuon, contextual `n`, and palatalized combinations) |
| `harness` | `harness/*.json` | Model capability tiers, morphosyntactic WSD cues, translation fact extractors, GBNF templates, and signed public dictionary allowlists |
| `translations` | `translations.sqlite3` | Aligned bilingual example sentence pairs with contributor attribution (queried up to 4 exact matches via `examples` inside per-language Language Packs) |
| `voice` | `voice/<lesson>/*` | Offline `48 kHz` PCM `WAV` word/sentence/summary clips (`<sentence>-<unit>.wav`, `passage.wav`, `summary.wav`) and publisher `passage.mp3` narration (up to `2 MiB`) |
| `notice` | `notices/*.txt` | Upstream dictionary, corpus, and audio attribution and license texts |

In addition to precompiled per-language packs (`typologue-lang-<lang>.typopack` and `typologue-corpus-<lang>.typopack`), Typologue accepts lightweight `typologue-language-exchange` `.typopack` archives (`exchangeVersion: 1`) carrying UTF-8 `dictionary.jsonl` rows (`target`, `reference`, `form`, `headword`, `reading`, `gloss`, `source`, `entry`, `locator`, `rank`) and compiles their indexed `SQLite` database locally on the device during installation.

### 2. Local Language Model Archives (`.tar`)

Uncompressed `USTAR` archives containing `inference/` with a `Q4_K_M` `.gguf` weights file (`Qwen2.5-1.5B-Instruct` or `Qwen3-4B-Instruct`), `NOTICE.txt` declaring target platform/architecture and `Weights file <filename>.gguf`, model license files, and `SHA256SUMS`. Desktop archives bundle the architecture-verified native `llama.cpp` executable (`ELF` on Linux, `PE32+` on Windows, `Mach-O` on macOS) and display an executable-runner notice on import; mobile builds link `llama.cpp` directly and accept data-only GGUF archives (`Typologue GGUF language model v1`).

### 3. Offline Sentence Translation Archives (`.tar`)

Per-direction `USTAR` archives (`ja-en`, `en-zh-CN`, `ko-en`, ~83–86 MB each) containing `translation/` with `NOTICE.txt` (`Typologue CTranslate2 sentence translation model v1`, `Title`, `Direction`), `LICENSE.txt`, `config.json` (with optional validated `typologue_source_tag` such as `>>cmn_Hans<<`), `CTranslate2` INT8 `model.bin`, SentencePiece models (`source.spm`, `target.spm`), vocabularies, and `SHA256SUMS`. Each direction can be activated, updated, or uninstalled independently.

### 4. Neural Speech Voice Archives (`.tar`)

Per-language `USTAR` archives (`en` VCTK, `ko` Mimic 3 KSS, ~64–77 MB each) containing `speech/` with `NOTICE.txt` (`Typologue Sherpa-ONNX VITS speech model v1`, `Title`, `Language`), `LICENSE.txt`, `Sherpa-ONNX` VITS `model.onnx`, `tokens.txt`, either `lexicon.txt` or a bounded `espeak-ng-data/` frontend (`phondata`, `phonindex`, `phontab`, `intonations`, `ko_dict`, `en_dict`, `lang/ko`), and `SHA256SUMS`. During installation, when a runner is present, the engine synthesizes a probe phrase (using `わがはいわねこである。` for Japanese) and rejects silent or constant-PCM waveforms before activating the voice.

## Open Linguistic Data and Public Feed Sources

All dictionaries, corpora, and default feeds (`app/shared/configs/rss_sources.json`) use open licenses or learner-fetched public endpoints with zero commercial API fees. During development, we built and experimentally verified reference packs around Japanese, English, and Korean, while keeping the `.typopack` / `dictionary.jsonl`, `OPUS-MT`, `Sherpa-ONNX`, and RSS/Atom pipelines open to any language:

- Japanese: `JMdict` / `Tomoshi` and `KANJIDIC2` (`EDRDG`, `CC BY-SA 4.0`), `KanjiVG` (`CC BY-SA 3.0`), `IPADIC 2.7.0` (`Lindera`), `OpenJLPT`, public-domain `Aozora Bunko` classics (*I Am a Cat* by Natsume Soseki — 11 chapters, 9,106 sentences, 318,338 non-whitespace characters with 100% verified kanji readings — and *The Cat Office* by Kenji Miyazawa — 221 sentences, 6,210 characters) alongside two original Japanese cafe dialogues, plus `NHK News` official RSS, `Yahoo! Japan News` RSS, and Japanese `Wikipedia Featured` Atom feeds.
- English: `ECDICT` (`MIT`), `Princeton WordNet 3.1` (`BSD`), `CMU Pronouncing Dictionary`, six consecutive `VOA Learning English` Level 1 dialogues with original conversation recordings, plus `BBC News`, `NPR`, and English `Wikipedia Featured` Atom feeds.
- Korean: National Institute of Korean Language `KRDict` (`CC BY-SA 2.0 KR`, full ordinary headwords with inflections and publisher grades across English, Simplified Chinese, and Japanese glosses in `typologue-lang-ko`), original polite-register Korean dialogues in `typologue-corpus-ko`, plus `Yonhap News` RSS, `Hankyoreh` RSS, `KBS WORLD Radio` Korean news RSS, and Korean `Wikipedia` reviewed featured articles fetched via the `MediaWiki` category API (`wikipedia_category`, importing the clean article lead).
- Bilingual examples and adding new languages: `Tatoeba` (`CC BY 2.0 FR`) sentence pairs inside per-language Language Packs, paired with `Kaikki.org` pre-parsed `Wiktionary` JSONL dumps, `OPUS-MT` directional checkpoints, and `Sherpa-ONNX` VITS / `eSpeak NG` voices as the standard open resource stack for packaging French, German, Spanish, Russian, and other target languages into `.typopack` and `.tar` archives.
