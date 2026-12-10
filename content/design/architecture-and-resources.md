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
- Why Tauri v2 with both Web and Flutter frontends: Each application build packages one selected frontend inside the same Tauri v2 shell (or serves it over `127.0.0.1` via `typologue-daemon` in desktop browser archives), avoiding Electron's multi-hundred-megabyte bundled Chromium overhead:
  - The TypeScript + HTML/CSS Web frontend produces the smallest installers, uses native OS font rendering, and lays out multi-layer CJK `<ruby>` naturally with CSS Grid and Flexbox.
  - The Dart + CanvasKit/Skia Flutter frontend delivers pixel-identical rendering across operating systems and WebView versions with custom multi-layer reading layout and caret animation.
  - `Compose Multiplatform` was also evaluated early on for its strong Android ergonomics, but maintaining separate JVM desktop runtimes (`JRE`), JNI vs. Kotlin/Native FFI bindings, and browser builds added unnecessary friction compared to a single Cargo + Tauri workspace.

## Platform Capabilities Across Desktop and Mobile

| Capability | Portable Core | Windows and Linux | macOS and iOS / iPadOS | Android (`API 30+`) |
| --- | --- | --- | --- | --- |
| Tokenization and input matching | Rust `Lindera` (`IPADIC`), Hangul jamo algorithm, kana-graph romaji matcher | Native `x86_64` / `ARM64` (Linux linked against Ubuntu 22.04 `glibc 2.35` baseline) | Native `ARM64` / `x86_64` static linkage | `arm64-v8a` native `.so` with 16 KiB ELF/ZIP page alignment |
| Dictionaries and study storage | Bundled `SQLite` (`WAL` mode, `B-Tree` + `FTS5` indexes) | Local `AppData` / `XDG_DATA_HOME` | `Application Support` / iOS app sandbox | Private app storage with bounded memory-map budgets |
| Offline sentence translation | `CTranslate2` INT8 `OPUS-MT` archives | Managed local companion runner | Managed desktop runner / linked mobile CPU runtime | Linked CPU `CTranslate2` runtime (optional `Google ML Kit` trait noted in archive) |
| Local language models | `llama.cpp` GGUF (`Qwen2.5-1.5B` / `Qwen3-4B` `Q4_K_M`) | Lazy loopback `llama-server` subprocess (`60 s` idle unload) | Lazy `llama-server` on macOS; in-process worker thread on iOS | In-process worker thread (`30 s` idle, background & `onTrimMemory` unload) |
| Offline speech playback | Pack audio (`MP3` / `WAV`) -> `Sherpa-ONNX` VITS -> OS native TTS | `Sherpa-ONNX` + Windows `SAPI` / Linux `eSpeak NG` | `Sherpa-ONNX` + macOS `say` / iOS `AVSpeechSynthesizer` | `Sherpa-ONNX` + `android.speech.tts.TextToSpeech` |
| Hardware keyboard handling | Direct key capture + optional soft-keyboard suppression | Desktop physical keyboard by default | `GCKeyboard` hardware detection on iPad / iPhone | `InputDevice` physical QWERTY detection hiding soft IME while typing |

Additional Android-specific hardware notes from early mobile prototyping (including optional `Google ML Kit` zero-thermal translation, `TextToSpeech` defaults, and `Redroid` container testing) are preserved in [Archived Android Notes](archive/android_initial_notes.md).

## Empty First-Run Startup and Four External Resource Packages

A fresh Typologue installation starts cleanly with an empty in-memory resource shell (`typologue-empty`) — zero bundled lessons, dictionaries, or audio — so learners can immediately paste text, import `.txt` / `.md` / `.epub` files, read public URLs, or connect a remote LLM API. Four kinds of offline resource archives can be imported locally at any time through `Resources -> Import`:

### 1. Portable Language Packs (`.typopack`)

A `.typopack` archive is an uncompressed `USTAR` tar archive starting with a UTF-8 `manifest.json` (`schemaVersion: 1`) that declares the pack `id`, integer `revision`, supported `{target, reference}` study tracks, publisher `sources` with attribution and licenses, optional `lessonSequences` and `discoverGroup` metadata, and every payload file's exact byte size and `SHA-256` digest:

| Payload Kind | Path inside Pack | Contents |
| --- | --- | --- |
| `curriculum` | `lessons.json` | Graded short lessons and dialogues with speaker labels, tokenized units, readings, sentence translations, grammar notes, and optional summaries |
| `works` | `works.json` | Complete public-domain literary works with chapter/paragraph boundaries, source ruby, and verified reading slices for portion study |
| `dictionary` | `dictionary.sqlite3` | Indexed read-only SQLite dictionary senses, inflections, KANJIDIC2 kanji records, CMUdict ARPAbet pronunciations, OpenJLPT / ECDICT exam tags, and lexical relations |
| `morphology` | `morphology/lindera-ipadic/*` | Pinned compiled `IPADIC 2.7.0` morphological dictionary for offline Japanese segmentation of newly imported texts |
| `grammar` | `grammar/*.json` | Versioned Japanese, Korean, and English grammar construction and expression catalogs |
| `classification` | `classification/*.json` | Versioned curriculum level mappings linked to exact dictionary senses and grammar constructions |
| `romaji` | `romaji/japanese-romaji.json` | Complete IME-grade lenient Japanese romaji mapping table (Hepburn, Kunrei, Nihon-shiki, `x-`/`l-` small kana, sokuon, contextual `n`, and palatalized combinations) |
| `harness` | `harness/*.json` | Model capability tiers, morphosyntactic WSD cues, translation fact extractors, GBNF templates, and signed public dictionary allowlists |
| `translations` | `translations.sqlite3` | Aligned bilingual example sentence pairs with contributor attribution (included in `expanded` packs) |
| `voice` | `voice/<lesson>/*` | Offline `48 kHz` PCM `WAV` word/sentence clips and publisher `MP3` passage narration |
| `notice` | `notices/*.txt` | Upstream dictionary, corpus, and audio attribution and license texts |

In addition to precompiled packs (`typologue-starter.typopack` and `typologue-expanded.typopack`), Typologue also accepts lightweight `typologue-language-exchange` `.typopack` archives carrying UTF-8 `dictionary.jsonl` rows and compiles their indexed `SQLite` database locally on the device during installation.

### 2. Local Language Model Archives (`.tar`)

Uncompressed `USTAR` archives containing `inference/` with a `Q4_K_M` `.gguf` weights file (such as `Qwen2.5-1.5B-Instruct` or `Qwen3-4B-Instruct`), license notices, `SHA256SUMS`, and — on desktop builds — the matching architecture-verified `llama.cpp` runner binary (`Linux`, `Windows`, or `macOS` `x86_64` / `ARM64`). Mobile builds link `llama.cpp` directly and accept data-only GGUF archives.

### 3. Offline Sentence Translation Archives (`.tar`)

Per-direction `USTAR` archives (`ja-en`, `en-zh-CN`, `ko-en`, ~83–86 MB each) containing `translation/` with `CTranslate2` INT8 `model.bin`, SentencePiece models (`source.spm`, `target.spm`), vocabularies, optional `typologue_source_tag` (such as `>>cmn_Hans<<`), license notices, and `SHA256SUMS`. Each direction can be activated or updated independently.

### 4. Neural Speech Voice Archives (`.tar`)

Per-language `USTAR` archives (`en` VCTK, `ko` Mimic 3 KSS, ~64–77 MB each) containing `speech/` with a `Sherpa-ONNX` VITS `model.onnx`, `tokens.txt`, either `lexicon.txt` or a bounded `espeak-ng-data/` frontend, notices, and `SHA256SUMS`. During installation, the engine synthesizes a short probe phrase when a runner is present and rejects silent or constant-waveform models before activating the voice.

## Open Linguistic Data and Public Feed Sources

All dictionaries, corpora, and default feeds use open licenses or learner-fetched public endpoints with zero commercial API fees:

- Japanese: `JMdict` / `Tomoshi` and `KANJIDIC2` (`EDRDG`, `CC BY-SA 4.0`), `KanjiVG` (`CC BY-SA 3.0`), `IPADIC` (`Lindera`), `OpenJLPT`, public-domain `Aozora Bunko` classics (*I Am a Cat* by Natsume Soseki and *The Cat Office* by Kenji Miyazawa), plus `NHK News` RSS, `Yahoo! Japan News` RSS, and Japanese `Wikipedia Featured` Atom feeds.
- English: `ECDICT` (`MIT`), `Princeton WordNet 3.1` (`BSD`), `CMU Pronouncing Dictionary`, `VOA Learning English` dialogues and narration, plus `BBC News`, `NPR`, and English `Wikipedia Featured` feeds.
- Korean: National Institute of Korean Language `KRDict` (`CC BY-SA 2.0 KR`, with English, Simplified Chinese, and Japanese glosses, inflections, and level metadata), plus `Yonhap News`, `Hankyoreh`, `KBS WORLD Radio`, and Korean `Wikipedia` featured articles.
- Bilingual examples: `Tatoeba` (`CC BY 2.0 FR`) sentence pairs bundled in the expanded pack.
