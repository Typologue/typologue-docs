# Changelog & Historical Design Archive

This changelog consolidates all historical release milestones, superseded prototype designs, directory migrations, and versioned packaging baselines so that the main design specifications, implementation documentation, and user guide always reflect the current, unified software cleanly.

Point-in-time test transcripts and platform verification logs are preserved unaltered under [`verification/`](verification/draft-linux/README.md) and [`HANDOFF.md`](HANDOFF.md).

---

## 2026-12-11 — Top-Down Documentation Reorganization & Cleanup

- Removed ad-hoc chronological discussion prefixes (`01_`–`14_`) from `design/docs/` and reorganized all design specifications top-down into three logical layers: `product/` (Vision/PRD, Naming, Competitive Landscape, Roadmap), `architecture/` (Tech Stack, Domain Schema, Storage & Backup, Engine Protocol, Runtime & Language Packs), and `subsystems/` (Segmented Study & Pace, Knowledge Graph & Notes, Local Analysis, Local Agent Harness, Remote LLM & Routing).
- Consolidated all historical version notes (`v0.1.0`–`v0.1.5-rc.14`, pack revisions `r1`–`r37`, Draft 1 prototype notes, and retired bundled-pack mechanics) into this unified `CHANGELOG.md`, keeping all primary documentation focused strictly on the final software behavior.
- Reorganized `resources/` to map 1-to-1 to the engine's four external resource kinds (`language-packs/`, `language-models/`, `translation-models/`, `speech-models/`), subdivided by language or translation direction, and replaced hardcoded test-pack subdirectory literals in `app/` with recursive `manifest.json` discovery (`Pack::discover_in`).
- Added reproducible packaging scripts (`resources/scripts/build_translation_models.py`, `resources/scripts/build_speech_models.py`) and committed verified Git LFS `.tar` archives for dedicated offline translation (`ja-en`, `en-zh-CN`, `ko-en` OPUS-MT INT8) and neural speech (`en` VCTK INT8, `ko` Mimic 3 KSS) with per-directory `SHA256SUMS` and acquisition guides.
- Fixed clean-checkout CI pipelines across repositories: staged `app/shared/{i18n,kanji}` into `app/flutter/assets/` inside `app/scripts/test.mjs` before `flutter analyze`, and moved MkDocs site sources under `docs/content/` (`docs_dir: content`, `site_dir: site`) so `mkdocs build --clean -d site` succeeds cleanly on GitHub Pages.
- Added `resources/.github/workflows/build-packs.yml` for automated script unit testing, `.typopack` compilation, `SHA256SUMS` generation, and GitHub Release publishing.

---

## 2026-12-10 — Three-Repository Decoupling, Packless Runtime & CI/Publishing

### Retired Historical Design: Bundled Starter Language Pack (`generated/pack/` & `TYPOLOGUE_BUNDLE_PACK`)

- Prior prototype builds (`v0.1.0` through `v0.1.5-rc.14`) staged a compiled `starter` language pack (`~178 MB` of lessons, dictionary subsets, and audio) directly into `app/src-tauri/generated/pack/` and bundled it inside desktop installers, Android APKs, and iOS bundles so first-time users opened preloaded passages immediately without importing a `.typopack`.
- This bundled-pack design was retired because it inflated every installer by 100–180 MB, coupled dictionary/lesson content updates to full five-platform app rebuilds, and forced learners to carry audio and corpora for languages they were not studying.
- Replaced by packless first-run startup (`Pack::empty` / `typologue-empty` with in-memory empty dictionary schema and zero bundled corpus) and strictly external runtime import of all four resource kinds (`LanguagePack`, `LanguageModel`, `TranslationModel`, `SpeechModel`) from the independent `resources` repository.

### Repository & Build Pipeline Milestones

- Decoupled workspace into three self-contained repositories (`app/`, `docs/`, `resources/`), moving build-essential metadata (`i18n/`, `configs/`, fonts, KanjiVG, core rule schemas) into `app/shared/`, keeping agent-only guidelines (`AGENTS.md`) at the workspace root, and eliminating all compile-time dependencies from `app/` onto `resources/` or `docs/`.
- Renamed the unified build artifact directory from `app/.artifacts/` to `app/artifacts/` across `.gitignore`, build/verification scripts, and living docs.
- Added `app/.github/workflows/build.yml` covering all 2 frontends (`web`, `flutter`) × 5 platforms (`linux`, `macos`, `windows`, `android`, `ios`) with pinned SDK versions (`Node 22.15.0`, `Rust 1.100.1`, `Flutter 3.50.2`, `Java 17`, `Android API 36 / Build-Tools 35.0.0 / NDK 30.0.16248370`, `Xcode 16.2`).
- Added MkDocs Material configuration (`docs/mkdocs.yml`), custom brand styles (`docs/styles/`), and automated GitHub Pages deployment (`docs/.github/workflows/pages.yml`).
- Added wildcard/extension Git LFS tracking rules (`resources/.gitattributes`) for large binary models, packs, audio, archives, fonts, and static classical corpora.

---

## 2026-12-10 — Local Language Agent Harness & Pack-Scoped Public Dictionary Lookup

- Completed 186 controlled CPU (`Intel i5-12500H` AVX2) benchmark runs across `Qwen2.5-0.5B`, `Qwen2.5-1.5B`, and `Qwen3-4B-Instruct-2507` (`Q4_K_M`) establishing the Four Harness Iron Laws (see [`design/verification/local-llm-harness-and-web-agent-eval.md`](verification/local-llm-harness-and-web-agent-eval.md)).
- Implemented desktop lazy-started warm resident inference worker (`WarmServer` managing `llama-server` on loopback with `0600` key file, `--cache-reuse 64`, 60 s idle TTL auto-unload, and `llama-completion` fallback).
- Implemented decomposed 1-token GBNF enum WSD (`H1`, lifting `Qwen2.5-1.5B` WSD from `0/14` to `13/14`), Fact-Sheet + brace-free translation with bounded 1-shot repair (`H2`, lifting `1.5B` to `11/11`), and opt-in pack-allowlisted public dictionary lookup (`H3`, default off, 6 HTTPS public sources, deterministic reading/IPA/romaji key pinning, 30-day SQLite cache).

---

## 2026-12-10 — Optional Third-Party Remote LLM API & OAuth Subscription Routing

- Implemented unified remote provider profiles (`openai_compatible`, `anthropic`, `gemini`), API-key and OAuth 2.0 (PKCE loopback + Device Code) subscription authentication with isolated credential tables excluded from portable backups.
- Enforced strict structured JSON outputs (`json_schema` strict / forced tool use / `responseSchema`) and default thinking suppression (`reasoningControl: "off"`) across all five independently routable task categories (`sentenceTranslation`, `articleSummary`, `contextualAnalysis`, `segmentationTokenization`, `wordSpelling`) with transparent `fallbackToLocal`.

---

## 2026-12-06 – 2026-12-10 — Prototype Releases (`v0.1.0` – `v0.1.5-rc.14`) & Language Pack Evolution (`r1` – `r37`)

### Language Pack Revision Milestones

- `r1`–`r28`: Established Format-1 `.typopack` manifest, JMdict / Tomoshi / ECDICT / CMUdict / WordNet 3.1 / KANJIDIC2 / KRDict SQLite compilation, Lindera IPADIC Japanese morphology (`r10`), published grammar & level catalogs (`r11`–`r15`), OpenJLPT mappings (`r22`), reading-restricted Japanese senses (`r24`), and complete Aozora Bunko works (*I Am a Cat* and *The Cat Office*) with editorial readings (`r28`).
- `r29`–`r36`: Expanded VOA Learning English Level 1 sequence through Lesson 6 with original recordings (`r29`, `r30`, `r33`, `r35`), added two-lesson Korean library dialogue sequence (`r34`), and added two-lesson Japanese café dialogue sequence with 65 synthetic Open JTalk WAVs (`r36`).
- `r37`: Embedded the complete standard Japanese IME lenient romaji table (`romaji/japanese-romaji.json`, `kind: "romaji"`, 5,461 bytes, SHA-256 `ba02bb3f30105a73526121bd3d3c3855c6bc8731d6eb7e2a3f1656c797273cc8`), achieving 99.96% direct kana-graph coverage across 563,649 Japanese units plus reverse-romaji recovery for all 222 editorial/Open JTalk exceptions with zero prefix conflicts.

### Prototype Application Milestones (`v0.1.0` – `v0.1.5-rc.14`)

- `v0.1.0`–`v0.1.2`: Initial Linux Tauri Web/Flutter prototype; introduced relocatable Ubuntu 22.04 Jammy `glibc 2.35` sysroot from `v0.1.1` (bounding ELF imports to `<= GLIBC_2.34`).
- `v0.1.3`–`v0.1.4`: Added local GGUF overview generation, complete long-work portion selection, live typing statistics, and cross-article review.
- `v0.1.5-rc.1`–`rc.14`: Hardened EPUB import, backup/restore, Android 16 KiB ZIP/ELF alignment, extended translation physical-unit validation, cross-frontend reading typography (trailing punctuation clustering, zero baseline gap, `StudyPalette` parity), and automated 47-screen headless Chrome 158 visual regression.

Historical `v0.1.5-rc.14` candidate checksum baseline (clean tag `4a6edf6d12cc819fcd654a9953f8af3f3240ccef`, prior to the packless three-repository split; bundled `starter-r37` 1,074 payloads):

| Historical RC14 Deliverable | Platform | Bytes | SHA-256 (first 16 hex) |
| --- | --- | ---: | --- |
| `Typologue_0.1.5_amd64-web.deb` | Linux x86-64 Web | 83,132,142 | `e14300171d165da9` |
| `Typologue_0.1.5_amd64-flutter.deb` | Linux x86-64 Flutter | 107,856,856 | `a6785da227669076` |
| `Typologue-browser-web-x86_64-unknown-linux-gnu.tar` | Linux x86-64 Web Browser | 193,863,680 | `7ed7b23b5aee7aca` |
| `Typologue-browser-flutter-x86_64-unknown-linux-gnu.tar` | Linux x86-64 Flutter Browser | 253,102,080 | `769dfb99d2cfe267` |
| `Typologue_0.1.5_aarch64-web.apk` | Android ARM64 Web | 149,424,894 | `6b1624f6271c3226` |
| `Typologue_0.1.5_aarch64-flutter.apk` | Android ARM64 Flutter | 178,014,974 | `92cda98dd8391f9a` |
