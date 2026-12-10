# Local Storage and Backup

Typologue keeps all learner data on the local device in a bundled `SQLite` database (`study.sqlite3`), strictly separated from external read-only resource archives (language packs, language models, translation models, and neural voices).

## Four Storage Categories and Retention Rules

| Category | What It Stores | Lifecycle and Retention |
| --- | --- | --- |
| Article library | Saved feed items, imported texts/files/EPUB chapters/web pages, immutable revisions, block/sentence spans, and authored `<ruby>` readings | Retained until removed by the learner. Removing a public web article's offline body is allowed only when no checkpoint, portion, favorite, or note references that revision. |
| Learner study data | Practice sessions, checkpoints, archived attempts, mistake counts, unfamiliar-word marks, long-work portion progress, pace observations, favorites, notes, preferences, and non-secret remote profile routes | Never touched by cache cleanup. Included in portable `.zip` backups so sessions and notes move cleanly across devices. |
| Derived analysis cache | Generated summaries, sentence translations, contextual word/grammar overlays, cross-article occurrence indexes, and 30-day allowlisted public dictionary cache (`web_dictionary_cache`) | Keyed by content revision and provider/model fingerprint. Safely clearable or slimmable per article or globally to reclaim disk space. |
| External installed resources | Immutable `.typopack` language packs (`installed-packs/`), GGUF models (`installed-inference/`), `CTranslate2` translation models (`installed-translation/`), and `Sherpa-ONNX` voices (`installed-speech/`) | Stored outside `study.sqlite3` and excluded from `.zip` backups; backups record pack/revision metadata so you know which pack to import on another device. |

`study.sqlite3` runs in `WAL` (Write-Ahead Logging) mode with foreign keys enforced and a `3 s` busy timeout. Checkpoint saves use compare-and-swap sequence numbers with idempotent mutation receipts (`latestMutation`) so retried writes never double-count keystrokes or errors, and concurrent writers reload cleanly on version conflicts.

## Atomic Installation of External Resource Archives

All four external resource types follow the same crash-safe staging, verification, and lease protocol:

1. Inspection and size accounting: Selecting a local `.typopack` or `.tar` archive measures exact `sourceBytes`, validates the manifest and runtime/architecture compatibility, and estimates installed disk usage (plus temporary SQLite build workspace when compiling a `dictionary.jsonl` exchange pack on device).
2. Private staging and `SHA-256` verification: Payloads stream into a private staging directory and every file's byte length and `SHA-256` digest are verified before publication. Learners can cancel at any point before the final publish step; interrupted staging directories are cleaned up automatically on next startup.
3. Crash-recoverable commit journal and file leases: Once verified files sync to disk, `.import-pending.json` and `.import-receipts/<token>.json` record the atomic activation marker (`active-pack`, `active-inference`, `active-translation-<src>-<dst>`, or `active-speech-<lang>`). Running engines hold shared leases on active releases; uninstalling requires an exclusive lease and refuses to delete an active release or the sole installed copy needed by a saved checkpoint.
4. Optional post-install cleanup of the downloaded file: Only after installation commits and verifies, if the learner opted into `Delete original file after import`, desktop and iOS/iPadOS hosts move the verified original file to the system Trash / Recycle Bin, while Android permanently deletes the authorized document after re-checking file identity. Cancelled or failed imports never touch the original file.

## Transparent Storage Breakdown and Cache Cleanup

`Storage Manager` measures real on-disk bytes formatted in decimal units (`MB`, `GB`, `0 B` when empty) across six fixed categories (`Language packs`, `Language models`, `Translation models`, `Voices`, `Article cache`, and `Other local data`), deduplicating shared article revisions and separating parse/input-plan data required by active sessions from disposable caches:

- `Slim cache`: Removes intermediate chunk notes, verbose contextual explanations, and rebuildable graph edges while keeping final summaries and cross-article occurrence links.
- `Clear analysis`: Deletes all generated summaries, translations, contextual overlays, and occurrence indexes for the selected article or library, advancing an article cache epoch so any in-flight background job from before the clear cannot write stale data back. Reading progress, checkpoints, favorites, and notes remain untouched.

## Portable `.zip` Backups and Mistake `.csv` Export

- Atomic `.zip` snapshot and restore: Exporting a backup creates a consistent snapshot of `study.sqlite3` tables (sessions, checkpoints, archived attempts, portion progress, mistake history, unfamiliar words, imported articles and all referenced revisions, feed settings, study targets, reference-language profiles, favorites, notes, eligible final summaries, and non-secret remote provider profiles/task routes) packaged into a portable `.zip` archive (up to `64 MiB`).
- Strict secret exclusion: Raw third-party API keys and OAuth subscription access/refresh tokens live in an isolated credential table (`remote_provider_credentials`) and are **never** written into backup `.zip` files. After restoring on a new device, profiles and per-task routes appear immediately and simply prompt you to re-enter your API key or sign in again.
- Two-step verified restore: Choosing a `.zip` backup stages and validates its schema, checksums, and referenced language-pack IDs before modifying local data. Confirming restore atomically replaces the study store under a new `generation` token so in-flight background tasks from the previous state are discarded cleanly.
- Mistake `.csv` export: Learners can independently export mistyped words, readings, counts, and source-sentence citations as a standard UTF-8 `.csv` file for external review.
