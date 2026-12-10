# Roadmap

Typologue is developed in four progressive milestones so that typing responsiveness, offline linguistic tools, AI-assisted reading, and cross-article review each build on a solid foundation across desktop (`Windows`, `Linux`, `macOS`) and mobile (`Android`, `iOS` / `iPadOS`).

## Stage 1: Responsive Typing Core and Dual Frontends

Deliver a distraction-free, zero-latency typing loop across compact portrait screens and widescreen desktops before adding network or model dependencies.

- Shared Rust core engine paired with two selectable frontends (lightweight TypeScript Web and pixel-consistent Flutter) over the same `EngineBridge` transport (native Tauri IPC and desktop `127.0.0.1` browser daemon).
- Standard Study Mode and Focus Mode (single reading sheet, hidden numeric counters, inline word lookup, and seamless mid-word switching).
- Multi-layer Japanese reading annotations (kanji, furigana, romaji, and KanjiVG/KANJIDIC2 character breakdown), full IME-grade lenient Japanese romaji matching (`chi`/`ti`, `sha`/`sya`, double-consonant and `xtu`/`ltu` sokuon, contextual `n`/`nn`), Korean Hangul-to-jamo (`Dubeolsik`) decomposition, and English IPA display.
- Optimistic client input preview with serialized checkpoint persistence, immutable article revisions, and system offline speech fallback.

## Stage 2: Public Feeds, Local Imports, Long Texts, and Offline Dictionaries

Turn the typing loop into a self-sufficient offline reader for books, articles, and daily news.

- Public RSS, Atom, and Wikipedia Featured feeds plus local HTML readability extraction, `.txt` / `.md` file import, and multi-chapter `.epub` import with preserved source ruby annotations.
- Interactive portion planning for long works (such as Soseki's *I Am a Cat*), with draggable sentence boundaries, personal reading-time estimates, and side-by-side bilingual preview.
- External `.typopack` language-pack import with SHA-256 verification, version switching, and `< 5 ms` indexed SQLite dictionary lookups (`JMdict` / `Tomoshi`, `ECDICT` / `WordNet` / `CMUdict`, `KRDict`) plus native `Lindera` IPADIC Japanese tokenization and grammar catalogs.
- Dedicated offline sentence translation via quantized `OPUS-MT` (`CTranslate2`) archives and visual storage breakdown by category and article cache.

## Stage 3: Local and Remote Text Analysis and Neural Speech

Provide grounded summaries, translations, and contextual word/grammar explanations without ever blocking typing or compromising privacy.

- Background analysis scheduler with per-revision caching, deterministic numeral/weekday/physical-unit translation checks, and cited source sentences for generated overviews.
- Reliable small-model runtime (`Qwen2.5-1.5B` / `Qwen3-4B` GGUF) using lazy warm worker processes with automatic idle unload, decomposed 1-token sense disambiguation, pinned dictionary readings, and optional allowlisted public dictionary lookup (`Jisho`, `Free Dictionary API`, `Wiktionary`, `Tatoeba`).
- Optional client-direct third-party LLM profiles (`OpenAI`-compatible, `Anthropic`, `Gemini`) with API key or OAuth 2.0 subscription sign-in, strict JSON Schema output, configurable thinking suppression, independent routing across five study tasks, and automatic fallback to local execution.
- Offline neural TTS voice archives (`Sherpa-ONNX` VITS) alongside packaged lesson recordings and OS speech synthesis.

## Stage 4: Personal Knowledge Review and Portable Backups

Connect individual study sessions into a durable, portable personal library.

- Three-tab passage completion review (`Passage`, `Words`, `Grammar`), dedicated mistake-word drills, and CSV mistake export.
- Favorites, personal study notes anchored to exact article revisions, and cross-article `Language Elements` filtering by part of speech, curriculum/exam level, and lexical or grammar relationships (list and graph views).
- One-file portable `.zip` backup and atomic restore covering study progress, preferences, imported articles, favorites, notes, and non-secret remote profile settings (while excluding raw API keys and OAuth tokens).

## Current Status and Next Steps

In `v0.1.0`, all four functional stages above are implemented in the shared Rust engine and both the Web and Flutter frontends, with automated CI builds across all five platforms and external `.typopack` / `.tar` resource releases. Ongoing work focuses on two areas:

1. Physical device sign-off across platforms: While Linux desktop/browser builds, headless Chrome visual regressions, Windows Wine daemon runs, Android 16 KiB APK packaging, and macOS/iOS cross-compilation are verified, interactive QA on physical Windows, macOS, Android, iPhone, and iPad hardware (covering native file pickers, hardware keyboard switching, thermal behavior under sustained local inference, and native TTS voices) continues as target hardware is tested.
2. Curated open reading collections: Expanding open-licensed, level-graded dialogues and contemporary reading packs with human-reviewed readings and natural audio across Japanese, English, and Korean.
