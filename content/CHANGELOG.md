# Changelog

This changelog summarizes Typologue's public releases, major feature milestones, language-pack updates, and retired early prototype designs. Point-in-time benchmark logs and platform verification archives live under [Testing and Verification](DEVELOPMENT_PROGRESS.md).

## Sliding Focus Typing Strip and Per-Language Pack Architecture (2026-12)

- Top-of-passage sliding focus typing strip: Replaced cramped inline key hints beneath passage words with a large, dedicated monospace sliding key sequence strip above the passage in both Standard Study Mode and Focus Mode (Web and Flutter, portrait and widescreen). The window caps visible keys to `<= 6` letters on portrait phones and `<= 12` letters on widescreen desktops, keeps the next expected key centered and highlighted at full opacity, fades letters approaching clipped left or right edges, and updates live for lenient Japanese romaji paths.
- Per-language Language Packs and optional Corpus Packs (`r38`): Retired the early monolithic `starter` and `expanded` cross-language bundles and restructured `typologue-resources` releases strictly by language into full Language Packs (`typologue-lang-ja.typopack`, `typologue-lang-en.typopack`, `typologue-lang-ko.typopack`) and optional Corpus Packs (`typologue-corpus-ja.typopack`, `typologue-corpus-en.typopack`, `typologue-corpus-ko.typopack`). Updated the Rust engine (`Pack::open_many`, multi-DB SQLite dictionary/translation layering, and multi-pack active set persistence) so multiple per-language Language Packs and Corpus Packs load and stay active simultaneously.
- iOS CI archive destination hardening: Updated the GitHub Actions iOS build workflow to pair the selected Xcode `iphoneos` SDK against available iOS runtimes and verify an eligible `Any iOS Device` archive destination before building.

## `v0.1.0` — Initial Public Release across Three Repositories (2026-12)

- Three-repository open-source release under [github.com/Typologue](https://github.com/Typologue):
  - `typologue-app`: Cross-platform Rust core engine paired with selectable TypeScript Web and Dart Flutter frontends across Windows, Linux, macOS, Android, and iOS (plus desktop `127.0.0.1` browser archives), with pinned five-platform GitHub Actions builds and automated tag releases.
  - `typologue-resources`: External `.typopack` language packs (`starter`, `expanded`, and single-language exchange packs), Git-LFS-tracked `CTranslate2` INT8 `OPUS-MT` offline sentence translation archives (`ja-en`, `en-zh-CN`, `ko-en`), and `Sherpa-ONNX` VITS neural speech archives (`en` VCTK, `ko` Mimic 3 KSS) with automated pack builds and `SHA256SUMS` verification.
  - `typologue-docs`: Full English and Simplified Chinese bilingual documentation site covering the User Guide, Product Design, Technical Implementation, and Testing and Verification.
- Core reading and typing capabilities:
  - Standard Study Mode and distraction-free Focus Mode with instant optimistic typing preview (`< 9 ms`), word-aligned multi-layer Japanese ruby, non-breaking CJK trailing punctuation clusters, and unified light/dark themes.
  - Complete IME-grade lenient Japanese romaji matching (`romaji/japanese-romaji.json`, covering Hepburn, Kunrei-shiki, Nihon-shiki, `x-`/`l-` small kana, sokuon, and contextual `n`/`nn` across 563,649 units), Korean `Dubeolsik` Hangul-to-jamo decomposition, and English IPA display.
  - Multi-format text import (pasted text, `.txt`, `.md`, multi-chapter `.epub` preserving authored `<ruby>`, cleaned public HTTPS pages, and RSS/Atom/Wikipedia Featured feeds) with immutable revisions and long-work daily portion planning.
  - Indexed `< 5 ms` offline SQLite dictionaries (`JMdict` / `Tomoshi`, `ECDICT` / `WordNet 3.1` / `CMUdict`, `KRDict`), `KanjiVG` radical breakdowns, `KANJIDIC2` character references, grammar and level catalogs, three-tab completion review, mistake drills, cross-article `Language Elements` and relationship graphs, favorites, notes, and portable `.zip` backups.

## Local Small-Model Runtime and Optional Public Dictionary Lookup (2026-12)

- Added lazy warm local inference (`WarmServer` managing `llama-server` on desktop `127.0.0.1` with `60 s` automatic idle unload and zero startup RAM footprint).
- Added pack-versioned local model rules (`harness/` inside `.typopack`): decomposed 1-token GBNF word-sense selection (lifting `Qwen2.5-1.5B` from `0/14` to `13/14` and `Qwen3-4B` to `14/14`), deterministic dictionary pinning for readings/IPA/romaji, fact-checklist guided sentence translation with brace-free repair (`11/11` on `Qwen2.5-1.5B`), and numeral/weekday/physical-unit translation checks.
- Added opt-in allowlisted public dictionary lookup (`Jisho.org`, `Free Dictionary API`, `Wiktionary` REST, `Tatoeba` — disabled by default, word-only HTTPS queries, 30-day local SQLite cache).

## Optional Remote LLM Profiles and Per-Task Routing (2026-12)

- Added client-direct remote provider profiles supporting `OpenAI`-compatible, `Anthropic`, and `Google Gemini` protocols via API keys or OAuth 2.0 subscription sign-in (PKCE loopback and device code), keeping credentials isolated from `.zip` backups.
- Enforced strict JSON Schema structured output and default thinking suppression (`reasoningControl: "off"`) across five independently routable tasks (`sentenceTranslation`, `articleSummary`, `contextualAnalysis`, `segmentationTokenization`, `wordSpelling`) with automatic fallback to local execution (`fallbackToLocal`).

## Earlier Prototype and Language-Pack History

- Language pack revisions (`r1`–`r37`): Established the Format-1 `.typopack` manifest; compiled `JMdict` / `Tomoshi` / `ECDICT` / `CMUdict` / `WordNet 3.1` / `KANJIDIC2` / `KRDict` into indexed SQLite; added `Lindera` IPADIC Japanese morphology (`r10`), grammar and level catalogs (`r11`–`r16`), `OpenJLPT` and `ECDICT` exam estimates (`r21`–`r22`), Aozora Bunko full works (*I Am a Cat* and *The Cat Office*, `r28`), 6-lesson VOA English audio sequence (`r29`–`r35`), Korean library dialogues (`r34`), Japanese café dialogues with `48 kHz` WAV audio (`r36`), and embedded IME-grade lenient Japanese romaji rules (`r37`).
- Pre-split prototype checkpoints (`v0.1.0`–`v0.1.5-rc.14`): Verified Ubuntu 22.04 `glibc 2.35` sysroot linking, Android 16 KiB ELF/ZIP alignment, CJK reading layout geometry, and 47-screen headless Chrome visual regressions (archived in [Prototype Release Checkpoints](HANDOFF.md)).
- Retired early design — bundled starter pack and `.artifacts` directory: Early single-repo prototypes (`v0.1.0`–`v0.1.5-rc.14`) bundled a `~178 MB` starter language pack directly inside every desktop and mobile installer (`TYPOLOGUE_BUNDLE_PACK`) and wrote build outputs under `app/.artifacts/`. Bundling corpora bloated every app update by `100–180 MB` and coupled code releases to dictionary revisions; `v0.1.0` replaced it with empty-pack startup (`Pack::empty`) and external imports from `typologue-resources`, and renamed the build output directory to `app/artifacts/` (historical `RC1`–`RC14` logs retain their original `app/.artifacts/` paths verbatim).
