# Documentation Repository Maintainer Guidelines

This file is for repository maintainers and coding agents only. It stays at the repository root outside `content/` and is never rendered by MkDocs.

## Repository Layout

- `README.md` (English, default) and `README.zh.md` (Simplified Chinese): Reader-facing repository entry pages. Keep them concise, helpful to learners and readers, and free of internal build or tooling boilerplate.
- `content/`: All MkDocs-rendered documentation (`docs_dir: content`, `site_dir: site`).
  - `guide/`: Learner-facing user guide.
  - `design/`: Product Design specifications (`product/`, `architecture/`, `subsystems/`, `archive/`, `wireframes/`).
  - `implementation/`: Technical implementation architecture and engineering trade-offs.
  - `verification/`: Platform verification logs, benchmark datasets, and evaluation reports.
  - `screenshots/`: Canonical UI screenshots refreshed in place from `typologue-app: scripts/capture_docs_screenshots.py`.
  - `styles/`: Custom MkDocs Material CSS and MathJax configuration.
- `mkdocs.yml`, `requirements.txt`, `.github/workflows/pages.yml`: MkDocs Material configuration, pinned Python dependencies, and automated GitHub Pages deployment.

## Bilingual Parity (`en` default and `zh` suffixed)

Every rendered document under `content/` MUST exist as a complete, single-language pair using `mkdocs-static-i18n` suffix conventions (`docs_structure: suffix`):

- `<path>.md`: Pure English (`en`, default site served at `/`).
- `<path>.zh.md`: Pure Simplified Chinese (`zh`, served at `/zh/`).

Rules for maintaining bilingual parity:

- Never mix English and Chinese narrative prose inside the same document. Preserve authentic target-language study excerpts (Japanese, Korean, English), exact UI label quotes where required by specification, and code identifiers.
- Every document H1 heading and every navigation entry in `mkdocs.yml` (`nav` + `nav_translations`) must have both English and Simplified Chinese titles.
- Keep relative links inside both `<path>.md` and `<path>.zh.md` pointing to the canonical unsuffixed `.md` filename (for example `[Product Vision](vision-and-prd.md)`). `mkdocs-static-i18n` resolves links within each locale automatically.
- Use `Product Design` in English and `产品设计` in Simplified Chinese for the design section.

## Standalone Build and Verification

Keep `docs/` strictly independent of `app/` and `resources/`. Never add relative filesystem links escaping outside `content/` (such as `../../app/` or `../../resources/`); refer to files in sibling repositories with inline code (for example `` `typologue-app: README.md` ``) or inline small evaluation fixtures directly under `content/verification/`.

Before committing any documentation change, verify locally with the pinned toolchain:

```sh
pip install -r requirements.txt
mkdocs build --strict --clean -d site
rm -rf site
```

`mkdocs build --strict` must exit with status `0` and zero warnings, building both `/` (`en`) and `/zh/` (`zh`) simultaneously.
