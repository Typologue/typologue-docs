# Documentation Repository Maintainer Guidelines

This file is for repository maintainers and coding agents only. It stays at the repository root outside `content/` and is never rendered by MkDocs.

## Repository Layout

- `README.md` (English, default) and `README.zh.md` (Simplified Chinese): Reader-facing repository entry pages. Keep them concise, welcoming to readers, and free of internal build or maintainer instructions.
- `content/`: All MkDocs-rendered documentation (`docs_dir: content`, `site_dir: site`).
  - `guide/`: Learner-facing user guide.
  - `design/`: Product Design chapters (`README`, `positioning`, `study-and-interface`, `analysis-and-models`, `architecture-and-resources`, `data-model`, `storage-and-backup`, `engine-protocol`, `roadmap`, `archive/`, and `wireframes/`).
  - `implementation/`: Technical implementation architecture, typography algorithms, and engineering trade-offs.
  - `verification/`: Benchmarks, evaluations, and historical platform verification archives.
  - `screenshots/`: Canonical UI screenshots refreshed in place from `typologue-app: scripts/capture_docs_screenshots.py`.
  - `styles/`: Custom MkDocs Material CSS and MathJax configuration.
- `mkdocs.yml`, `requirements.txt`, `scripts/verify_site_links.py`, `.github/workflows/pages.yml`: MkDocs Material configuration, pinned Python dependencies, rendered-site link checker, and automated GitHub Pages deployment.

## Writing Style: Reader-First, Zero AI Slop

All pages under `content/` and root `README*.md` are published for external human readers, never as internal agent logs or bureaucratic process records:

- Present final decisions and clear rationale directly. Never include intermediate brainstorming lists, eliminated name candidates, internal approval timestamps ("confirmed by product owner", "accepted feedback"), or agent session handoff chatter in primary docs.
- Use plain, natural terminology. Avoid pretentious or cryptic jargon (such as `"契约"` / `"Contracts"`, `"核心子系统规格"`, `"首发定位"`, `"对外可将"`, `"工程铁律"`, `"帕累托甜点"`, `"无包冷启动"`, or `"草案"`).
- Keep chapters self-contained and easy to read top-to-bottom. Do not clutter every paragraph with circular cross-reference chains (`[See X](...) · [See Y](...)`); link only when a reader genuinely benefits from jumping to another chapter or external reference.

## Bilingual Parity (`en` default and `zh` suffixed)

Every rendered document under `content/` MUST exist as a complete, single-language pair using `mkdocs-static-i18n` suffix conventions (`docs_structure: suffix`):

- `<path>.md`: Pure English (`en`, default site served at `/`).
- `<path>.zh.md`: Pure Simplified Chinese (`zh`, served at `/zh/`).

Rules for maintaining bilingual parity:

- Never mix English and Chinese narrative prose inside the same document. Preserve authentic target-language study excerpts (Japanese, Korean, English), exact UI label quotes where needed, and code identifiers.
- Every document H1 heading and every navigation entry in `mkdocs.yml` (`nav` + `nav_translations`) must have both English and Simplified Chinese titles.
- Keep relative links inside both `<path>.md` and `<path>.zh.md` pointing to the canonical unsuffixed `.md` filename (for example `[Study Workflow and Interface](study-and-interface.md)`). `mkdocs-static-i18n` resolves links within each locale automatically.
- Use `Product Design` in English and `产品设计` in Simplified Chinese for the design section.

## Standalone Build and Verification

Keep `docs/` strictly independent of `app/` and `resources/`. Never add relative filesystem links escaping outside `content/` (such as `../../app/` or `../../resources/`); refer to files in sibling repositories with inline code (for example `` `typologue-app: README.md` ``) or inline small evaluation fixtures directly under `content/verification/`.

Before committing any documentation change, verify locally with the pinned toolchain:

```sh
mkdocs build --strict --clean -d site
python3 scripts/verify_site_links.py
rm -rf site
```

Both `mkdocs build --strict` and `python3 scripts/verify_site_links.py` must exit with status `0` and zero warnings across both `/` (`en`) and `/zh/` (`zh`).
