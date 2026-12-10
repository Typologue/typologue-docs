# Typologue -- Cross-Platform Design Specification

The [Runtime and Language Packs specification](architecture/runtime-and-language-packs.md) defines the packless application runtime, selectable frontends, and the portable external language pack contract. Historical release milestones and retired designs are maintained in [CHANGELOG.md](../CHANGELOG.md).

## Product Vision

Typologue is a reading app for foreign-language literature and a language-learning app built around the same act of typing. Readers work through classics in the original, typing each sentence to stay engaged with the text and learning the language in the context of the work. [Product vision and core principles](product/vision-and-prd.md#1-product-vision-and-core-principles)

Short dialogues complement long-form reading with practice in listening, pronunciation, and taking a turn in conversation. The learning design records how to choose dialogue and where to find it in textbooks, interviews, and screen works. [Speaking and listening through dialogue](product/vision-and-prd.md#13-speaking-and-listening-through-dialogue)

Qwerty Learner is the core benchmark for keyboard-driven vocabulary practice. The market research also compares Japanese typing tools, book-typing products, and contextual readers against Typologue's planned study workflow. [Competitive landscape and product positioning](product/competitive-landscape.md)

This directory contains the product requirements, naming decisions, architecture, data contracts, roadmap, configuration templates, and portrait and widescreen wireframes.

[Development progress](../DEVELOPMENT_PROGRESS.md) tracks implementation and acceptance against the roadmap. [Development handoff](../HANDOFF.md) records the current build checkpoint, known defects and next verification runs.

## 1. Product Name

The final application name is `Typologue`, confirmed by the product owner on 2026-12-06. `Typereed` is a historical candidate, retained only for the naming rationale. See [05. Product Naming and Decision Record](product/naming.md) for the decision, candidate meanings, tradeoffs, historical eliminations, and open naming decisions.

## 2. Target Platform Scope

- Primary five native platforms (active scope): Desktop (`Windows`, `Linux`, `macOS`) and Mobile/Tablet (`Android`, `iOS` / `iPadOS`).
- Dual desktop delivery capability: The decoupled engine-UI boundary allows desktop builds (such as on `Linux`, `Windows`, or `macOS`) to ship either as a standalone native desktop shell (`Backend Engine + Native/WebView UI`) or as a local headless daemon (`Backend Engine + Local HTTP/WebSocket Server` accessed via `Chrome` or `Firefox` on `127.0.0.1`).
- Deferred exploration (`TBD`): A standalone zero-install pure browser build (`Chrome` / `Firefox` running `WebAssembly` / `WebGPU` or `Node.js` inference without the native engine binary) is intentionally deferred until after the five native platforms mature.

## 3. Directory Structure

`docs/design/` holds the product design specifications and responsive wireframes, organized top-down into three logical layers (`product/`, `architecture/`, `subsystems/`). Project progress (`DEVELOPMENT_PROGRESS.md`), release handoff (`HANDOFF.md`), changelog (`CHANGELOG.md`), and verification logs (`verification/`) live at the top level of the `docs` repository alongside `guide/` and `implementation/`.

```text
docs/design/
├── README.md                              # Overview, platform scope, and directory map
├── product/
│   ├── vision-and-prd.md                  # Cross-platform PRD, responsive UI specs, and engine-UI architecture
│   ├── naming.md                          # Product name decision record and rationale
│   ├── competitive-landscape.md           # Benchmark analysis, market alternatives, and differentiation
│   └── roadmap.md                         # Core delivery plan and deferred features
├── architecture/
│   ├── tech-stack.md                      # Shared responsive UI, native backends, and zero-cost resources
│   ├── domain-schema.md                   # Articles, text units, learning data, and practice semantics
│   ├── storage-and-backup.md              # Local SQLite schema, revision retention, checkpoints, and backups
│   ├── engine-protocol.md                 # Framework-independent operations, events, and payloads
│   ├── runtime-and-language-packs.md      # Packless app runtime and portable external language pack contract
│   └── i18n-catalog.md                    # Interface message catalog contract (JSON files live in app/shared/i18n/)
├── subsystems/
│   ├── segmented-study-and-pace.md        # Daily target, long-work portions, and local pace estimates
│   ├── knowledge-graph-and-notes.md       # Vocabulary review, cross-article links, favorites, and notes
│   ├── local-analysis.md                  # Offline model tasks, scheduling, and article review
│   ├── local-agent-harness.md             # Warm inference, pack-embedded harness (H1/H2), and allowlisted public-dictionary lookup (H3)
│   └── remote-llm-and-routing.md          # Optional remote API/subscription profiles, strict JSON schemas, and per-task model routing
├── archive/
│   └── android_initial_notes.md           # Archived Android-specific low-level optimizations
└── wireframes/
    ├── preview.html                       # Paired gallery with viewport filters and scene navigation
    ├── README.md                          # Entry points, destination screens, and notes index
    ├── licenses/                          # License for the embedded Material Icons paths
    ├── notes/                             # Independent Markdown companion for every SVG
    ├── mobile/                            # Phone portrait screens (360 by 740)
    └── widescreen/                        # Corresponding 3:2 screens (1200 by 800)
```

## 4. Agent Quickstart Guide

When starting implementation in `../app/`, review `README.md`, all numbered documents under `docs/` (plus `docs/archive/android_initial_notes.md` when tuning `Android` native targets), and open `wireframes/preview.html` to inspect both portrait and `3:2` widescreen layouts before scaffolding Phase 1 from `docs/product/roadmap.md`.

## 5. Accepted Design Guidance

All subsequent assets and implementation must follow the monochrome Material Icons and contextual speaker-control decisions in [PRD section 3.0](product/vision-and-prd.md#30-shared-icon-and-read-aloud-design-decisions). Record new design feedback in the relevant active specification before completing the task.

Focus Mode is explicitly retained alongside Standard Study Mode on both portrait and widescreen. Its behavior and state-continuity requirements are maintained in [PRD section 3.1.B](product/vision-and-prd.md#b-focus-mode-01b_typing_practice_focussvg--01b_typing_practice_focus_widesvg), with delivery and verification tracked in Phase 1 of the [implementation roadmap](product/roadmap.md).

Design documentation is self-contained. Accepted on 2026-12-06: keep product requirements, design decisions, and their rationale in this directory without dependencies on local agent configuration or memory files, so the specifications remain usable independently of an agent's workspace setup.

### 5.1 Wireframe Feedback for UI Implementation

Review the specification linked for each screen alongside its portrait and widescreen wireframes. The specifications carry the accepted feedback into app implementation and acceptance checks.

| Area | Accepted feedback |
| --- | --- |
| Shared visuals and controls | Use locally bundled monochrome Material Icons, place icon-only speakers beside what they play, and keep explanatory micro-copy in documentation. Render both layouts to check readability and spacing. [Shared visual design](product/vision-and-prd.md#30-shared-icon-and-read-aloud-design-decisions) |
| User-facing content names | Label study content `句子`, `单词`, and `语法` across views and accessibility labels. Reserve card terminology for internal UI components. [User-facing content names](product/vision-and-prd.md#301-user-facing-content-names) |
| Typing and Focus Mode | Preserve the single reading sheet and lookup with the current typing state intact. Style each key in a continuous hint, align readings to the whole word, and carry verified reading slices across unavoidable line breaks. Show `nn` in the direct key hint for `ん`. [Direct-input hints](product/vision-and-prd.md#311-direct-input-progress-hints) · [Word readings and line breaks](product/vision-and-prd.md#312-word-readings-and-line-breaks) |
| Live typing statistics | Use one shared switch for pace, accuracy and errors on portrait and widescreen. Keep the live group out of Focus Mode. [Live typing statistics](product/vision-and-prd.md#313-live-typing-statistics) |
| Learning-language settings | Separate shared controls from language-specific kana, romaji and IPA options. Apply each learning language's priority order to at most two reference languages. [Settings](product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [Reference languages](product/vision-and-prd.md#341-reference-languages) |
| Daily study and long-work preview | Show an estimated duration at the learner's pace and a switch for slightly above or below the target. Use complete sentences, favor coherent stopping points, and let readers drag both boundaries. Show readable gray context, the dark selection, and one optional aligned translation. [Daily amount and portion boundaries](subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries) · [Article preview](subsystems/segmented-study-and-pace.md#22-interactive-article-preview) |
| Resources and storage | Show each item's size and use labeled colors in the overview, with cache sizes by article and component. On portrait resource cards, give `已安装` and `管理` separate rows, a visible gap and a compact button. [Resource cards](product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [Storage management](product/vision-and-prd.md#331-storage-management) |
| Resource import | Open a locally obtained file, show its measured size and estimated installed size, and let the learner opt in to deletion of that original after a verified install. [Import flow](product/vision-and-prd.md#332-importing-local-resource-files) · [Storage formats](architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats) |
| Sample text and study states | Use checked-in original articles for passage, lookup and review examples. Keep ready summaries, words and grammar visible as new results arrive. Preserve passage and card review for completed portions. [Practice and review specifications](product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · Article fixtures (`resources/language-packs/definitions/ja/corpus/README.md`) |

## 6. Schema and Protocol Ownership

Maintain standalone contracts for domain records, their persistence and transfer, and their protocol. Record changes to application-owned schemas before changing their implementation. The [domain schema](architecture/domain-schema.md) owns identities and semantics. The [local storage schema](architecture/storage-and-backup.md) owns persistence and portability. The [engine protocol](architecture/engine-protocol.md) owns operations, messages, compatibility, and adapter behavior. The product requirements, runtime options, and implementation plan reference these contracts.

## 7. Wireframe Verification Sources

Use the [wireframe gallery](wireframes/preview.html) to compare portrait and widescreen versions of each state. The gallery covers reference-language priorities, the daily study target, single-language and bilingual portion previews, the overview before practice, streaming analysis states, Focus Mode, passage and card review, optional personal study features, resource installation, the storage overview, and per-article cache sizes. The reference articles (`resources/language-packs/definitions/ja/corpus/README.md`) contain the original texts used in the reading and cross-article examples. Keep cited source material with proposed new wireframe content.

Use the [wireframe routes and notes index](wireframes/README.md) to follow each control to its destination. Every image has its own Markdown companion with entry and exit paths, layout guidance, and the relevant accepted constraints. The gallery links directly to those notes.

Use the [Chinese and English interface catalogs](architecture/i18n-catalog.md) to carry fixed wireframe copy and accessible names into implementation.

The embedded monochrome icon paths come from [Google Material Icons](https://github.com/google/material-design-icons). They are distributed under the [Apache License 2.0](wireframes/licenses/material-icons.txt).
