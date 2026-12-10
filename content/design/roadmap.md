# Roadmap

Typologue's product roadmap progresses through four incremental stages — establishing a zero-latency typing reader first, adding offline lexicons and multi-format content ingestion second, layering reliable local and remote model assistance and neural voices third, and connecting cross-article review with portable backups fourth — across desktop (`Windows`, `Linux`, `macOS`) and mobile (`Android`, `iOS` / `iPadOS`).

## Stage 1: Responsive Typing Core and Dual Frontends

Deliver a calm, immediate sentence-by-sentence reading and typing loop across portrait mobile and widescreen desktop before adding network or model dependencies.

- Shared Rust core engine paired with two selectable responsive frontends (a lightweight TypeScript Web UI and a pixel-consistent Flutter UI) over `EngineBridge`, supporting both native Tauri v2 windows and a desktop `127.0.0.1` browser server.
- Standard Study Mode alongside Focus Mode: Focus Mode strips away sidebars and all numeric counters to leave a centered reading sheet and numberless progress line, preserving partial typing state and offering inline word lookup and speech without leaving the sheet.
- Multi-layer Japanese word-aligned readings (kanji, furigana, display romaji, plus bundled KanjiVG components and KANJIDIC2 character facts), complete IME-grade lenient romaji matching (`chi`/`ti`, `sha`/`sya`, geminate `っ`, contextual single/double `n`, and loanword morae such as `ファ` `fa` and `ティ` `ti`/`thi`), Korean syllable-to-`Dubeolsik` jamo decomposition, and English IPA display.
- Sub-$9\text{ ms}$ optimistic input preview, drain-before-navigation batched checkpoint saves, immutable article revisions, per-language vs. shared settings, locally bundled monochrome Material Icons with $48 \times 48\text{ px}$ contextual `volume_up` speakers, OS-native fallback TTS, and the calm six-metric completion overview.
- Stage verification scenario: Type smoothly through an authentic Japanese passage such as `富士山が雪で白くなった` (`世界では、雪がある富士山が有名です。`) on both a widescreen desktop keyboard and a portrait mobile screen with synchronized ruby highlights, audio playback, and accurate completion metrics.

## Stage 2: Public Feeds, Multi-Format Import, Portions, and Offline Dictionaries

Turn the typing loop into a standalone offline reader capable of handling full books, personal documents, and daily public news.

- Public RSS, Atom, and Wikipedia Featured feeds plus clean HTML extraction (preserving JSON-LD/Open Graph headlines, bylines, and publisher terms links on restricted pages), raw text paste, `.txt` / `.md` file import, and multi-chapter `.epub` import preserving spine order and authored `<ruby>` readings.
- Interactive portion planning for full-length books (such as Natsume Soseki's *I Am a Cat*) and long imported articles, with sentence-aligned boundary recommendations, draggable/keyboard-steppable start and end handles, personal pace time estimates, and monolingual or bilingual side-by-side preview.
- External `.typopack` language-pack import (both precompiled and on-device-compiled `dictionary.jsonl` exchange archives) with `SHA-256` verification, post-install source archive cleanup, `< 5 ms` indexed SQLite dictionary lookups (`JMdict` / `Tomoshi`, `ECDICT` / `WordNet 3.1` / `CMUdict`, `KRDict`), pinned `Lindera` IPADIC Japanese morphology, and versioned grammar and level catalogs.
- Dedicated offline sentence translation via quantized `OPUS-MT` (`CTranslate2`) archives and six-category `Storage Manager` accounting.
- Stage verification scenario: Refresh public feeds (`BBC`, `NHK` main RSS, or `Wikipedia Featured`) online, disconnect from the network, and complete entire saved articles offline with instant dictionary definitions, furigana, and sentence translations.

## Stage 3: Local and Remote Text Analysis and Neural Speech

Layer grounded overviews, translations, contextual explanations, and natural offline voices without blocking typing or compromising local-first privacy.

- Prioritized background analysis scheduler and revision-scoped SQLite cache (with mobile background/memory-pressure pause and resume), chunked long-portion summarization with cited source sentences and dialogue speaker-attribution checks, and deterministic numeral, date, weekday, speed, and physical-unit validators.
- Reliable local small-model execution (`Qwen2.5-1.5B` / `Qwen3-4B` GGUF) driven by pack-embedded `harness/` rules: lazy crash-isolated `WarmServer` with `60 s` idle unload (`30 s` on mobile), 1-token GBNF word-sense selection, dictionary-pinned readings/IPA/keys, fact-checklist translation with brace-free repair, and opt-in allowlisted free public dictionary lookup (`Jisho.org`, `Free Dictionary API`, `Wiktionary`, `Tatoeba`, `KRDict`).
- Optional client-direct third-party LLM profiles (`OpenAI`-compatible, `Anthropic`, `Gemini`) with API key or OAuth 2.0 subscription sign-in, strict JSON Schema structured outputs, default thinking suppression, independent routing across all five AI tasks, and automatic local fallback.
- Managed `Sherpa-ONNX` VITS offline neural voice archives layered between pack recordings and zero-byte OS system speech.
- Stage verification scenario: Open an unanalyzed offline passage and begin typing immediately while validated summaries, translations, and contextual word/grammar notes arrive asynchronously; finish and reopen offline after restart to confirm instant cache reuse without redundant inference.

## Stage 4: Cross-Article Review, Keyboard Ergonomics, and Portable Backups

Connect individual reading sessions into a durable, portable personal knowledge library across desktop, browser, and hardware-keyboard mobile workflows.

- Five customizable study shortcuts (`Tab`, `Alt+S`, `Alt+W`, `Alt+T`, `Alt+N`), automatic soft-keyboard suppression when typing on a physical keyboard on Android and iOS/iPadOS, `Follow System` / `Light` / `Dark` appearance, and the desktop `--browser` loopback bundle for Chrome and Firefox.
- Three-tab completion review (`Passage`, `Words`, `Grammar`), 7-day `My Practice` activity summary, read-only `Earlier Practice` archive review, and dedicated `Mistake Words` drills with `.csv` export.
- Durable `Saved` favorites and item- or occurrence-anchored `Notes` (backed by self-contained offline snapshots), `Language Elements` across `This article` and `Studied articles` with `List` and `Graph` relationship views (plus optional `Cross-article review` pause), `8 MiB / 128 MiB` automatic cache budgets, idle SQLite incremental vacuum, and epoch-fenced `Slim`, `Clear`, and `Rebuild` controls.
- Single-file `.zip` portable backup (`<= 64 MiB`) and generation-fenced atomic restore preserving all study history, custom texts, preferences, favorites, notes, and non-secret remote routing while excluding credentials.
- Stage verification scenario: Locate the same verified word sense across two studied articles and jump to each original sentence; run `Slim` and full `Clear` on article caches, restart, and restore from a `.zip` backup to confirm all favorites, notes, and checkpoints survive intact without silently repopulating cleared caches.

## Current Status in `v0.1.0` and Ongoing Work

In `v0.1.0`, the core engine capabilities and responsive screens across all four stages are implemented in the shared Rust workspace and both Web and Flutter frontends, paired with automated five-platform CI release workflows and external `.typopack` / `.tar` resource archives. Ongoing engineering and content work focuses on two areas:

1. Physical target-device qualification: Linux native and browser builds, headless Chrome visual geometry checks, Windows Wine daemon runs, Android 16 KiB-aligned APKs, and macOS / iOS Mach-O link probes are verified in automation; hands-on qualification continues across physical Windows PCs, Macs, Android phones/tablets (with current System WebViews and Bluetooth/USB keyboards), and signed iPhone/iPad devices (covering `Files` / Trash coordination, pure IPv6 feed retrieval, system voices, and sustained inference thermals), alongside improving Japanese local neural voice intelligibility.
2. Expanding language packs and open graded reading collections: Because initial development used English, Japanese, and Korean as experimental testbeds, ongoing content work expands both graded reading and natural dialogue collections in those packs (beyond the initial 6 `VOA` lessons, 2 Japanese cafe lessons, 2 Korean dialogues, and Aozora Bunko classics *I Am a Cat* and *The Cat Office*) and new `.typopack` / model archives for additional target languages (such as French, German, Spanish, Russian, and others) built from open `Wiktionary` / `Kaikki.org`, `Tatoeba`, public-domain literature, and open audio sources.
