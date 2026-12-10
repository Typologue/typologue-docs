# 00. Download and Install: Application and Offline Language Packs

Typologue is published publicly under the [Typologue GitHub Organization](https://github.com/Typologue), organized into three independent repositories:

| Repository | Purpose | Quick Links |
| --- | --- | --- |
| [Typologue/typologue-app](https://github.com/Typologue/typologue-app) | Application source code and 5-platform installers (Web & Flutter) | [Latest Release](https://github.com/Typologue/typologue-app/releases/latest) · [All Releases](https://github.com/Typologue/typologue-app/releases) · [CI Builds](https://github.com/Typologue/typologue-app/actions) · [Build Guide](https://github.com/Typologue/typologue-app#readme) |
| [Typologue/typologue-resources](https://github.com/Typologue/typologue-resources) | Offline `.typopack` language packs, translation models, and neural speech packs | [Latest Release](https://github.com/Typologue/typologue-resources/releases/latest) · [All Releases](https://github.com/Typologue/typologue-resources/releases) · [Translation Models](https://github.com/Typologue/typologue-resources/tree/main/translation-models) · [Speech Models](https://github.com/Typologue/typologue-resources/tree/main/speech-models) |
| [Typologue/typologue-docs](https://github.com/Typologue/typologue-docs) | Bilingual User Guide, Product Design, Technical Implementation, and Verification | [GitHub Repository](https://github.com/Typologue/typologue-docs) |

Typologue distributes the **application** and **offline language resources** separately. The installer stays lightweight and ships without bundled corpora or language packs: you can paste text or import an article immediately after launch, and download official language packs, offline translation models, or neural speech voices whenever you need them.

## 1. Download and Install the Application

Download the release package for your platform from [Typologue/typologue-app](https://github.com/Typologue/typologue-app):

- Latest stable or preview release: [typologue-app/releases/latest](https://github.com/Typologue/typologue-app/releases/latest)
- Browse all versions and checksums (`SHA256SUMS`): [typologue-app/releases](https://github.com/Typologue/typologue-app/releases)
- Latest automated CI builds across all 5 platforms: [typologue-app/actions](https://github.com/Typologue/typologue-app/actions)
- Building from source: [typologue-app README](https://github.com/Typologue/typologue-app#readme)

### Choosing Between Web and Flutter Editions

Every platform ships both **Web** and **Flutter** editions with identical features and the same shared Rust engine:

- Web edition (recommended for most learners): Smaller download size and native desktop font rendering.
- Flutter edition: Pixel-consistent rendering across desktop and mobile platforms.

### Platform Installation Guide

| Platform | Recommended Package | Installation and Launch |
| --- | --- | --- |
| Windows | `Typologue_*_x64-setup.exe` or `.msi` | Run the installer and launch Typologue from the Start menu, or use the portable browser `.tar` package. |
| macOS | `Typologue_*_aarch64.dmg` / `x64.dmg` | Open the disk image and drag `Typologue.app` into Applications, or use the portable browser `.tar` package. |
| Linux (Debian / Ubuntu 22.04+) | `Typologue_*_amd64-web.deb` / `-flutter.deb` | Install via `sudo apt install ./Typologue_0.1.5_amd64-web.deb` and launch from your application menu. |
| Linux / Cross-Desktop Browser Mode | `Typologue-browser-web-*.tar` | No desktop GUI runtime required. Extract and run `node typologue/launch.mjs`, then open the printed loopback URL (`127.0.0.1`) in Chrome or Firefox. |
| Android (11+ / ARM64) | `Typologue_*_aarch64-web.apk` / `-flutter.apk` | Transfer to your phone or tablet and install. Supports both Bluetooth/USB physical keyboards and virtual IMEs. |
| iOS / iPadOS (ARM64) | `Typologue_*_arm64-web.ipa` / `-flutter.ipa` | Sideload with your own signing certificate or sign and install locally via Xcode. |

Optional checksum verification before installing (using `SHA256SUMS` from the same release):

```bash
sha256sum -c --ignore-missing SHA256SUMS
```

Example for Linux portable browser mode:

```bash
mkdir typologue && tar -xf Typologue-browser-web-x86_64-unknown-linux-gnu.tar -C typologue
node typologue/launch.mjs
# Optional custom port and data directory:
node typologue/launch.mjs --port 18420 --data-dir ~/TypologueData
```

## 2. Download and Import Offline Language Packs (`.typopack`)

Offline language packs add curated graded lessons, complete public-domain literary works, indexed offline dictionaries (JMdict / Tomoshi, ECDICT / WordNet / CMUdict, KRDict), KanjiVG component decompositions, grammar catalogs, lenient Japanese romaji rules, and bundled lesson recordings.

### Step 1: Download a Language Pack

Download a `.typopack` archive and its `SHA256SUMS` file from [Typologue/typologue-resources](https://github.com/Typologue/typologue-resources):

- Latest resource release (`.typopack` packs + model archives): [typologue-resources/releases/latest](https://github.com/Typologue/typologue-resources/releases/latest)
- All resource releases: [typologue-resources/releases](https://github.com/Typologue/typologue-resources/releases)
- Pack definitions and reproducible compiler scripts (if you prefer building packs locally): [language-packs/definitions](https://github.com/Typologue/typologue-resources/tree/main/language-packs/definitions) · [scripts](https://github.com/Typologue/typologue-resources/tree/main/scripts)

Choose the edition that fits your needs:

| Edition | Typical Size | Contents and Recommended Audience |
| --- | --- | --- |
| `typologue-starter.typopack` (recommended) | ~170–180 MB | 14 curated lessons across Japanese, English, and Korean, 2 complete public-domain Japanese works, core offline dictionaries, lenient Japanese romaji rules, and lesson audio. Best for most learners. |
| `typologue-expanded.typopack` | ~840–850 MB | Everything in `starter` plus complete full-size offline dictionaries and the searchable Tatoeba parallel sentence corpus for advanced lookup. |
| Single-language exchange packs (for example `typologue-korean-starter-*.typopack`) | ~12 MB+ | Dictionary and starter lessons for a single target language to minimize disk usage. |

Optionally verify the download checksum before importing:

```bash
sha256sum -c --ignore-missing SHA256SUMS
```

### Step 2: Import Inside Typologue

1. Launch Typologue and open **Resources** in the main navigation.
2. Select **Import resource** and choose the downloaded `.typopack` file in the system file picker.
3. Review the pack title, version, integrity check, and estimated storage size, then confirm the import.
4. Restart Typologue (or reload the page in browser mode) when prompted. Your lessons, complete works, and offline dictionaries are now ready under **Practice** and **Discover**.

> Tip: You can enable automatic removal of the source archive after verified installation, or delete the original `.typopack` file manually once the import succeeds.

## 3. Optional Offline Models

Beyond language packs, Typologue supports three optional offline model families, all managed through **Resources -> Import resource**:

- Dedicated offline translation models (`TranslationModel`, `.tar`): Download directly from [typologue-resources/releases](https://github.com/Typologue/typologue-resources/releases) or via Git LFS under [typologue-resources/translation-models](https://github.com/Typologue/typologue-resources/tree/main/translation-models) (`ja-en`, `en-zh-CN`, and `ko-en` INT8 CTranslate2 archives, ~83–86 MB each). Pair with a local CTranslate2 runner to translate arbitrary sentences offline without a large language model.
- Offline neural speech packs (`SpeechModel`, `.tar`): Download directly from [typologue-resources/releases](https://github.com/Typologue/typologue-resources/releases) or via Git LFS under [typologue-resources/speech-models](https://github.com/Typologue/typologue-resources/tree/main/speech-models) (English VCTK and Korean Mimic 3 KSS Sherpa-ONNX VITS archives, ~64–77 MB each). When no neural voice is installed, Typologue automatically falls back to packaged audio or OS system voices.
- Local language models (`LanguageModel`, GGUF): Enables completely offline passage overviews, contextual sense disambiguation, and contextual grammar suggestions (Qwen2.5-1.5B or Qwen3-4B Q4_K_M recommended). Fetch and package weights using [typologue-resources/scripts/fetch.py](https://github.com/Typologue/typologue-resources/blob/main/scripts/fetch.py) and [typologue-resources README](https://github.com/Typologue/typologue-resources#download-and-run-local-models), or configure an optional remote LLM API / provider subscription under **Settings -> Remote Models** instead (see [03. Import Content, Resources, Remote Models, and Backup](03_Import_Resources_Settings_and_Backup.md)).

## Next Step

Once Typologue (and any desired language pack) is installed, continue to [01. Core Study Workflow](01_Core_Study_Workflow.md) to start your first typing session.
