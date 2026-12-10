# Typologue User Guide

Typologue is a local-first, distraction-free foreign-language reading and typing study app. Type sentence by sentence through authentic literary works, everyday dialogues, or your own imported articles while listening to audio, looking up words, reviewing grammar, and building personal notes. All study progress, notes, dictionaries, and offline voices stay locally on your device—no account required, and no speed races or leaderboards.

## Interface Layout and Main Navigation

Typologue adapts its layout automatically to your window width: widescreen views (desktop and landscape tablet) display a 5-item navigation sidebar on the left, while narrow views (portrait mobile) switch to a bottom navigation bar.

![Typologue main "My Practice" overview](../screenshots/web-practice-wide.png)

Five core sections connect your daily study workflow:

- Practice: Your main workspace. Brings together your "Continue Studying" resume point, "Studied Lessons" review entries, "Available Lessons", long-text entries, and a quick button for "Mistake Drill"; switch your active study language (Japanese, English, Korean) at any time from the top-right corner.
- Discover: Browse graded short lessons, complete public-domain long texts, and public RSS/Atom feeds with keyword search and source filtering, or add your own text, TXT files, EPUB ebooks, or public web articles via "Import Text".
- Collection: Manage all saved Words, Grammar, Sentences, and personal notes from your studies in one place, and jump back to the original sentence context at any time.
- Resources: Inspect the active language pack version, narration audio, system/neural TTS voices, and optional offline models, or open "Storage Management" to view disk usage by category and clear caches.
- Settings: Configure your study language, daily study volume, reference language priority, interface language, light/dark theme, Japanese reading annotations and lenient matching, general typing options, keyboard shortcuts, third-party remote LLM API / provider-subscription sign-in with per-task model routing, and local backup and restore.

## Recommended Learning Path

If you are new to Typologue, follow these chapters in order to experience the full study loop:

- [Download and Install](00_Download_and_Install.md): Download the application installer for your platform and any `.typopack` language pack (plus optional offline translation models, neural speech packs, or local language models) and import them under **Resources -> Import resource**.
- [Core Study Workflow](01_Core_Study_Workflow.md): Open a short dialogue or public-domain long text from **Discover** to get familiar with the lesson overview, Standard Study Mode, lenient Japanese romaji hints, Focus Mode, and drag-based long-text passage planning.
- [Review, Mistakes, and Personal Records](02_Review_Mistakes_and_Personal_Records.md): After finishing a lesson, study Words and Grammar closely in **Lesson Review**, tap to inspect kanji decompositions, drill frequently mistyped words in **Mistake Drill**, and build cross-lesson knowledge with **Collection**, **Notes**, and **Language Elements**.
- [Import Content, Resources, Remote Models, and Backup](03_Import_Resources_Settings_and_Backup.md): Import your favorite TXT/EPUB/web articles and feeds, configure optional third-party LLM APIs or subscription accounts with per-task model routing and reasoning depth, adjust daily study goals, reference languages, and dark appearance, manage local storage, and export regular ZIP backups.

For underlying architecture, source modules, and engineering trade-offs, see the companion [Technical Implementation](../implementation/README.md).
