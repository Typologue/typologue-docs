# Typologue Documentation

Typologue is a local-first foreign-language typing and reading app designed for learning any language, with initial experiments and offline packs covering English, Japanese, and Korean. Switch between English and 简体中文 at any time using the language selector in the top bar.

All project repositories are hosted publicly under [github.com/Typologue](https://github.com/Typologue): [typologue-app](https://github.com/Typologue/typologue-app) (application and installers), [typologue-resources](https://github.com/Typologue/typologue-resources) (language packs and offline models), and [typologue-docs](https://github.com/Typologue/typologue-docs) (documentation). Ready to install? Start with [Download and Install](guide/00_Download_and_Install.md).

## Where to Go Next

- [User Guide](guide/README.md): Step-by-step walkthrough with 47 interface screenshots covering installation, daily typing practice, lenient Japanese romaji, Focus Mode, long-book portion planning, review and mistake drills, importing your own texts and offline resources, optional remote LLM routing, and portable backups.
- [Product Design](design/README.md): The design ideas behind Typologue — calm non-competitive reading, how it compares to neighboring tools, screen workflows, offline and remote model assistance, cross-platform architecture, data and storage structures, roadmap, and 72 paired portrait/widescreen wireframes.
- [Technical Implementation](implementation/README.md): Engineering walkthrough of the shared Rust engine, SQLite revision storage, kana-graph romaji matcher, local and remote model pipelines, Web and Flutter CJK typography, and key design trade-offs.
- [Testing and Verification](DEVELOPMENT_PROGRESS.md): Current feature and platform status, [Local Model Evaluation](verification/local-llm-harness-and-web-agent-eval.md), [Dictionary Lookup Benchmark](verification/phase2-dictionary-linux.md), and platform test archives.
- [Changelog](CHANGELOG.md): Release milestones, language-pack updates, and retired early designs.
