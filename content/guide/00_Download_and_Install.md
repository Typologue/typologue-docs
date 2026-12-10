# Download and Install

Typologue is open source and hosted under the [Typologue GitHub Organization](https://github.com/Typologue) across three repositories:

| Repository | Contents | Quick Links |
| --- | --- | --- |
| [Typologue/typologue-app](https://github.com/Typologue/typologue-app) | Application source code and 5-platform installers (Web and Flutter) | [Latest Release](https://github.com/Typologue/typologue-app/releases/latest) · [All Releases](https://github.com/Typologue/typologue-app/releases) · [CI Builds](https://github.com/Typologue/typologue-app/actions) · [Build Guide](https://github.com/Typologue/typologue-app#readme) |
| [Typologue/typologue-resources](https://github.com/Typologue/typologue-resources) | Per-language `.typopack` language packs, optional corpus packs, translation models, and neural voices | [Latest Release](https://github.com/Typologue/typologue-resources/releases/latest) · [All Releases](https://github.com/Typologue/typologue-resources/releases) · [Translation Models](https://github.com/Typologue/typologue-resources/tree/main/translation-models) · [Speech Models](https://github.com/Typologue/typologue-resources/tree/main/speech-models) |
| [Typologue/typologue-docs](https://github.com/Typologue/typologue-docs) | English and Simplified Chinese documentation | [GitHub Repository](https://github.com/Typologue/typologue-docs) |

The application and offline language resources are distributed separately so the installer stays small. Right after installing the app, you can paste text or import your own files to start reading, and import official language packs, offline translation models, or neural voices whenever you want them.

## Install the Application

Download the installer for your operating system from [Typologue/typologue-app](https://github.com/Typologue/typologue-app):

- Latest release: [typologue-app/releases/latest](https://github.com/Typologue/typologue-app/releases/latest)
- All versions and `SHA256SUMS` checksums: [typologue-app/releases](https://github.com/Typologue/typologue-app/releases)
- Automated 5-platform CI artifacts: [typologue-app/actions](https://github.com/Typologue/typologue-app/actions)
- Compiling from source: [typologue-app README](https://github.com/Typologue/typologue-app#readme)

### Web vs. Flutter Editions

Every platform offers both Web and Flutter packages powered by the exact same Rust engine and feature set:

- Web edition (recommended for most users): Smaller download size and native OS font rendering.
- Flutter edition: Pixel-identical typography and layout across desktop and mobile systems.

### Platform Packages

| Platform | Package | How to Install and Run |
| --- | --- | --- |
| Windows | `Typologue_*_x64-setup-web.exe` / `-flutter.exe` | Run the installer and launch Typologue from the Start menu, or use the portable browser `.tar` archive. |
| macOS | `Typologue_*_aarch64-web.dmg` / `-flutter.dmg` | Open the disk image and drag `Typologue.app` into `Applications`, or use the portable browser `.tar` archive. |
| Linux (Debian / Ubuntu 22.04+) | `Typologue_*_amd64-web.deb` / `-flutter.deb` | Run `sudo apt install ./Typologue_*_amd64-web.deb` and launch from your desktop application menu. |
| Desktop Browser Mode | `Typologue-browser-web-*.tar` | Requires no desktop WebView libraries. Extract and run `node typologue/launch.mjs`, then open the printed `127.0.0.1` URL in Chrome or Firefox. |
| Android (11+ / ARM64) | `Typologue_*_aarch64-web.apk` / `-flutter.apk` | Copy to your phone or tablet and install; works with both Bluetooth/USB physical keyboards and touch IMEs. |
| iOS / iPadOS (ARM64) | `Typologue_*_arm64-web.ipa` / `-flutter.ipa` | Sign and install locally via Xcode or your preferred sideloading tool. |

To verify a downloaded installer against `SHA256SUMS` from the release page:

```bash
sha256sum -c --ignore-missing SHA256SUMS
```

Running the portable desktop browser archive on Linux:

```bash
mkdir typologue && tar -xf Typologue-browser-web-x86_64-unknown-linux-gnu.tar -C typologue
node typologue/launch.mjs
# Optional custom port and local data directory:
node typologue/launch.mjs --port 18420 --data-dir ~/TypologueData
```

## Download and Import Per-Language Packs and Corpus Packs (`.typopack`)

Offline packs are published strictly **by language** — never bundled across languages — and split cleanly into two complementary kinds that can be installed simultaneously in any combination:

- **Language Pack (`typologue-lang-<lang>.typopack`)**: Full offline dictionary, lexical relations, exam/level tags, grammar catalogs, parallel example sentences, and language-specific rules (such as Japanese `Lindera` IPADIC morphology and IME-grade lenient romaji rules).
- **Corpus Pack (`typologue-corpus-<lang>.typopack`, optional)**: Curated short lessons, situational dialogues, complete public-domain books, and lesson audio for that language.

### Choose Your Packs by Language

Download the `.typopack` files you want (and optional `SHA256SUMS`) from [typologue-resources/releases/latest](https://github.com/Typologue/typologue-resources/releases/latest) (or browse [all releases](https://github.com/Typologue/typologue-resources/releases); source definitions and build scripts live under [language-packs/definitions](https://github.com/Typologue/typologue-resources/tree/main/language-packs/definitions) and [scripts](https://github.com/Typologue/typologue-resources/tree/main/scripts)):

| Artifact | Kind | Language | What It Includes |
| --- | --- | --- | --- |
| `typologue-lang-ja.typopack` | Language Pack | Japanese (`ja`) | Full `JMdict` (`ja/en`), `Tomoshi` (`ja/zh-CN`), `KANJIDIC2`, `OpenJLPT`, `Lindera` IPADIC morphology, Japanese grammar & expression catalogs, lenient romaji rules, and `Tatoeba` Japanese pairs. |
| `typologue-corpus-ja.typopack` | Corpus Pack | Japanese (`ja`) | *I Am a Cat* and *The Cat Office* (complete Aozora Bunko works), short lessons, Japanese café dialogues, and Open JTalk lesson audio. |
| `typologue-lang-en.typopack` | Language Pack | English (`en`) | Full `ECDICT` (`en/zh-CN`), `Princeton WordNet 3.1` (`en/en`), `CMUdict` pronunciations, exam tags, and `Tatoeba` English pairs. |
| `typologue-corpus-en.typopack` | Corpus Pack | English (`en`) | `VOA Learning English` Level 1 Lessons 1–6 (with original publisher MP3s and Piper clips), *Welcome!*, and Kirkham's *English Grammar in Familiar Lectures*. |
| `typologue-lang-ko.typopack` | Language Pack | Korean (`ko`) | Full NIKL `KRDict` (`ko/en`, `ko/zh-CN`, `ko/ja`), inflections, lexical relations, and Korean grammar & expression catalogs. |
| `typologue-corpus-ko.typopack` | Corpus Pack | Korean (`ko`) | Beginner Korean library dialogue sequence (*도서관에 가요*, *책을 빌려요*). |

### Import Inside Typologue

1. Open Typologue and select `Resources` in the main navigation.
2. Click `Import resource` and pick a downloaded `.typopack` file (you can import both a Language Pack and its optional Corpus Pack, plus packs for additional languages — they layer together automatically).
3. Check the pack name, version, checksum status, and estimated installed size on the preview screen (you can optionally check `Delete original file after import`), then confirm.
4. Restart Typologue (or reload the browser tab) when prompted. Your imported dictionaries, rules, lessons, and books will be active under `Practice` and `Discover`.

## Optional Offline Translation, Voice, and Language Models

Three additional offline resource archives can be imported anytime through `Resources -> Import resource`:

- Offline sentence translation models (`.tar`): Available on [typologue-resources/releases](https://github.com/Typologue/typologue-resources/releases) and under [typologue-resources/translation-models](https://github.com/Typologue/typologue-resources/tree/main/translation-models) (`ja-en`, `en-zh-CN`, and `ko-en` quantized `OPUS-MT` archives, ~83–86 MB each) for fast offline sentence translation without loading a large language model.
- Offline neural voice packs (`.tar`): Available on [typologue-resources/releases](https://github.com/Typologue/typologue-resources/releases) and under [typologue-resources/speech-models](https://github.com/Typologue/typologue-resources/tree/main/speech-models) (English VCTK and Korean Mimic 3 KSS `Sherpa-ONNX` VITS archives, ~64–77 MB each). Without a neural voice installed, Typologue uses packaged lesson recordings or OS voices automatically.
- Local language models (GGUF `.tar`): Used for offline summaries, contextual word-sense selection, and grammar notes (`Qwen2.5-1.5B` or `Qwen3-4B` `Q4_K_M` recommended; packaging scripts live in [typologue-resources/scripts/fetch.py](https://github.com/Typologue/typologue-resources/blob/main/scripts/fetch.py)). If you prefer not to run local models, you can connect third-party LLM APIs under `Settings -> Article analysis` instead (see [Import Content, Resources, Remote Models, and Backup](03_Import_Resources_Settings_and_Backup.md)).

## Next Step

Continue to [Core Study Workflow](01_Core_Study_Workflow.md) to begin your first reading and typing session.
