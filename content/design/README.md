# Product Design

Typologue is a reading and language-learning application built around typing authentic foreign-language texts. Instead of drilling isolated flashcards or skimming translations passively, you read original stories, dialogues, and articles by typing them sentence by sentence, with readings, dictionary senses, grammar explanations, and audio playback directly alongside the passage. Long-form literature builds sustained reading endurance, while short situational dialogues help you notice turn-taking, spoken phrasing, and politeness shifts that you can shadow aloud.

## Why the Name Typologue

`Typologue` combines `Type` / `Typo-` (typing on a keyboard and printed type) with `-logue` (speech, text, and conversation, as in *dialogue* and *monologue*). Typing a foreign passage word by word gives you a natural reason to slow down, notice how a sentence is put together, listen to how it sounds, and understand unfamiliar expressions before moving on. We chose `Typologue` because it expresses this quiet conversation between reader and text, steering clear of speed-test or drill-oriented names.

## Design Principles

- Calm, non-competitive reading: Typologue is built for comprehension, never for racing. There are no leaderboards, countdown timers, speed challenges, or personal-best badges anywhere in the product. Typing speed and active reading time are measured locally only to estimate how long your next study portion will take, and all numbers disappear completely in Focus Mode.
- Local-first ownership and privacy: Your reading progress, mistake history, favorites, and study notes live in a local SQLite database on your device and can be exported as a portable `.zip` archive at any time. Typologue has no backend servers, user accounts, or telemetry. Network requests happen only when you refresh public feeds, fetch a public article URL, enable allowlisted public dictionary lookup for unfamiliar words, or connect your own third-party LLM endpoint.
- Language-general core with modular external resources: Typologue is built for learning any foreign language, not tied to a fixed handful of scripts. Its reading canvas, Unicode coordinates, typing plans, portion planner, SQLite store, and model routing are language-neutral, while dictionaries, tokenizers, input mappings, audio, and model rules live outside the app in optional `.typopack` language packs and model archives. You can paste or import texts immediately after installing the lightweight app, and add language packs or offline models whenever you need them. During current development, experiments and reference packs have focused on English, Japanese, and Korean because together they exercise alphabetic text with phonetic symbols, multi-layer kanji/furigana alignment with lenient romaji, and Hangul syllable-to-jamo decomposition.
- Desktop and mobile parity: A single shared Rust engine powers responsive layouts across Windows, Linux, macOS, Android, and iOS — adapting from compact portrait screens ($< 768\text{ px}$) to widescreen tablet and desktop layouts ($\ge 768\text{ px}$). On desktop systems, the same engine and UI can also run as a local loopback server on `127.0.0.1` for reading in Chrome or Firefox (a pure zero-install WebAssembly/WebGPU browser build without the native engine binary is intentionally left out of current scope).

## How This Section Is Organized

- [Similar Tools and Positioning](positioning.md): How Typologue relates to keyboard vocabulary trainers, book-typing websites, and assisted foreign-language readers, and what problems it focuses on solving.
- [Study Workflow and Interface](study-and-interface.md): How Standard Study Mode, Focus Mode, multi-script input and reading annotations, long-text portion planning, content discovery, review, personal notes, settings, and localization work together.
- [Text Analysis and Models](analysis-and-models.md): How offline dictionaries and grammar rules combine with dedicated sentence translation, constrained small local models, optional public dictionary lookup, and optional third-party LLM routing.
- [Architecture and Offline Resources](architecture-and-resources.md): Cross-platform tech stack, Web and Flutter frontends, `.typopack` language packs, offline model archives, and open linguistic data sources.
- [Data Model](data-model.md): How articles, immutable revisions, tokens, readings, typing plans, practice checkpoints, and personal study records are represented.
- [Local Storage and Backup](storage-and-backup.md): How user data, analysis caches, installed resources, and portable backups are stored and protected on disk.
- [Engine Protocol](engine-protocol.md): How the Web and Flutter frontends communicate with the local Rust engine over native IPC and loopback HTTP/WebSocket.
- [Roadmap](roadmap.md): The four product milestones, current capabilities in `v0.1.0`, and upcoming platform and content work.
- [Interface Wireframes](wireframes/README.md): Paired portrait and widescreen wireframes for every screen and state, plus [Archived Android Notes](archive/android_initial_notes.md) for optional Android-specific hardware optimizations.
