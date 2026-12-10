English | [简体中文](README.zh.md)

# Typologue Documentation

Typologue is a local-first foreign-language typing and reading app built for learners of any language through modular offline language packs (with initial experiments and packs covering English, Japanese, and Korean). You read original books, situational dialogues, and articles by typing them sentence by sentence, with readings, dictionary lookup, grammar explanations, offline speech, and personal notes right beside the text.

All documentation is available in both English and Simplified Chinese.

## Sections

- [User Guide](content/guide/README.md): Downloading and installing the app and `.typopack` language packs, daily typing practice, lenient Japanese romaji, Focus Mode, long-text portion planning, reviewing mistakes and notes, importing your own books or web pages, connecting optional remote models, and backing up your data.
- [Product Design](content/design/README.md): Why Typologue works the way it does — its calm non-competitive philosophy, how it compares to other tools, study workflow and UI design, offline and remote model architecture, data and storage formats, roadmap, and portrait/widescreen wireframes.
- [Technical Implementation](content/implementation/README.md): How the shared Rust engine, SQLite storage, kana-graph romaji matcher, offline/remote model pipelines, Web and Flutter frontends, CJK typography, and cross-platform builds are engineered.
- [Testing and Verification](content/DEVELOPMENT_PROGRESS.md): Feature and platform status across Windows, Linux, macOS, Android, and iOS, local model and dictionary benchmarks, and verification archives.
- [Changelog](content/CHANGELOG.md): Release milestones, language-pack history, and retired early designs.

## Online Documentation and Repositories

Use the language switcher in the top bar of the [documentation site](https://typologue.github.io/typologue-docs/) to switch between English and 简体中文 on any page.

- GitHub Organization: [github.com/Typologue](https://github.com/Typologue)
- Application and Installers: [Typologue/typologue-app](https://github.com/Typologue/typologue-app) ([Releases](https://github.com/Typologue/typologue-app/releases))
- Language Packs and Offline Models: [Typologue/typologue-resources](https://github.com/Typologue/typologue-resources) ([Releases](https://github.com/Typologue/typologue-resources/releases))
