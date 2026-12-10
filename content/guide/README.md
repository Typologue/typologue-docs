# Typologue User Guide

Typologue is a local-first, distraction-free foreign language reading and typing study app. By typing authentic literary works, everyday dialogues, or your own imported articles sentence by sentence, you can listen to audio, look up words, study grammar, and consolidate reviews alongside immersive reading. All study progress, notes, dictionaries, and offline speech live locally on your device—no account registration required, and no speed races or leaderboards to distract you.

## 1. Installation and Launch

To suit different devices and preferences, Typologue offers two packages with identical appearance and full feature parity: the Web edition (smaller footprint with native text rendering) and the Flutter edition (pixel-consistent cross-platform rendering). The app itself ships lightweight with no mandatory bundled corpora or language packs on first launch: you can start practicing right away by pasting text or importing `.txt` / `.epub` / web pages, or load externally obtained offline language packs (`.typopack`, such as `starter` / `expanded` packs covering Japanese, English, and Korean lessons, public-domain long texts, offline dictionaries, and bundled audio), local language models, dedicated translation models, and neural TTS voice packs on demand via "Resources -> Import".

### Linux Desktop Native Installer (`.deb`)

Designed for Ubuntu 22.04 LTS and newer Debian-based desktop distributions. After installation, launch Typologue directly from your system application menu:

```bash
# Web frontend edition (~83 MB, recommended for standard desktop use)
sudo apt install ./Typologue_0.1.5_amd64-web.deb

# Or Flutter frontend edition (~108 MB)
sudo apt install ./Typologue_0.1.5_amd64-flutter.deb
```

### Linux Cross-Browser Local Package (`.tar`)

Designed for desktop users who prefer running Typologue in Chrome or Firefox without installing system dependencies. Extract the archive and run the launch script; the terminal prints a one-time local URL (listening only on `127.0.0.1`):

```bash
mkdir typologue && tar -xf Typologue-browser-web-x86_64-unknown-linux-gnu.tar -C typologue
node typologue/launch.mjs
```

To specify a custom data directory or port, pass the corresponding flags:

```bash
node typologue/launch.mjs --port 18420 --data-dir ~/TypologueData
```

### Android Phones and Tablets (ARM64 `.apk`)

Transfer `Typologue_0.1.5_aarch64-web.apk` or `Typologue_0.1.5_aarch64-flutter.apk` to an ARM64 device running Android 11 (API 30) or later and install it for offline use. Mobile builds support direct typing with external Bluetooth/USB physical keyboards as well as practicing with the system virtual keyboard and IME.

## 2. Interface Layout and Main Navigation

Typologue automatically adapts its layout to the window width: widescreen views (desktops and landscape tablets) display a 5-item navigation rail on the left, while narrow views (portrait phones) switch automatically to a bottom navigation bar.

![Typologue main screen overview showing My Practice](../screenshots/web-practice-wide.png)

Five core sections connect your daily study workflow:

- Practice: Your main workspace. Brings together your "Continue Studying" resume point, "Studied Lessons" review entries, "Available Lessons", long-text entries, and a quick button for "Mistake Drill"; switch your active study language (Japanese, English, Korean) at any time from the top-right corner.
- Discover: Browse graded short lessons, complete public-domain long texts, and public RSS/Atom feeds with keyword search and source filtering, or add your own text, TXT files, EPUB ebooks, or public web articles via "Import Text".
- Collection: Manage all saved Words, Grammar, Sentences, and personal notes from your studies in one place, and jump back to the original sentence context at any time.
- Resources: Inspect the active language pack version, narration audio, system/neural TTS voices, and optional offline models, or open "Storage Management" to view disk usage by category and clear caches.
- Settings: Configure your study language, daily study volume, reference language priority, interface language, light/dark theme, Japanese reading annotations and lenient matching, general typing options, keyboard shortcuts, third-party remote LLM API / provider-subscription sign-in with per-task model routing, and local backup and restore.

## 3. Recommended Learning Path and Chapter Guide

If you are new to Typologue, we recommend following this order to experience the full study loop:

1. [00. Download and Install: Application and Offline Language Packs](00_Download_and_Install.md): Download the installer for your platform and any `.typopack` language pack (plus optional offline translation models, neural speech packs, or local language models) and import them under "Resources -> Import resource".
2. [01. Core Study Workflow: Lesson Selection, Typing, Lenient Input, and Long-Text Segmentation](01_Core_Study_Workflow.md): Open a short dialogue or public-domain long text from "Discover" to get familiar with the lesson overview, Standard Study Mode, lenient Japanese romaji hints, Focus Mode, and drag-based long-text passage planning.
3. [02. Review, Mistake Drills, and Personal Records](02_Review_Mistakes_and_Personal_Records.md): After finishing a lesson, study Words and Grammar closely in "Lesson Review", tap to inspect kanji decompositions, eliminate tricky terms with "Mistake Drill", and build cross-lesson knowledge with "Collection", "Notes", and "Language Elements".
4. [03. Importing Custom Content, Offline Resources, Remote LLMs, and Backups](03_Import_Resources_Settings_and_Backup.md): Import your favorite TXT/EPUB/web articles and feeds, configure optional third-party LLM APIs or subscription accounts with per-task model routing and reasoning depth, adjust daily study goals, reference languages, and dark appearance, manage local storage, and export regular ZIP backups.

For underlying architecture, source modules, and engineering trade-offs, see the companion [Typologue Technical Implementation](../implementation/README.md).
