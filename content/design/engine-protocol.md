# Engine Protocol

`EngineBridge` is the transport-independent JSON protocol between the user interface (Web or Flutter) and the local Rust `typologue` engine. Every operation, payload, and error code behaves identically whether the frontend runs inside a native Tauri v2 window or in Chrome / Firefox over the desktop loopback server (`127.0.0.1`).

## Message Format, Transports, and Error Handling

- Request and response structure: Calls send `{ "operation": "<name>", "payload": { ... } }` in UTF-8 `camelCase` JSON using opaque string IDs, BCP 47 language tags, UTC epoch millisecond timestamps, and zero-based half-open UTF-8 byte spans. Responses return either the typed `result` or a structured error `{ "code": "<error_code>", "retryable": <bool>, "detail": ... }` (using stable codes such as `not_found`, `invalid_request`, `version_conflict`, `revision_changed`, `public_access_denied`, `article_access_required`, `resource_unavailable`, `busy`, and `cancelled`).
- Native Tauri IPC vs. desktop loopback daemon:
  - In native desktop and mobile apps, `window.__TAURI__.core.invoke("engine", { request })` dispatches directly onto blocking Rust worker threads so disk I/O and inference never stall UI frames, paired with native host commands for system file pickers, Trash/delete actions, and mobile hardware-keyboard detection (`set_study_keyboard_capture` on Android, `has_study_hardware_keyboard` on iOS / iPadOS).
  - In desktop browser mode, `typologue-daemon --pack PATH --data-dir PATH` speaks newline-delimited JSON (`NDJSON`, envelope `version: 1`, up to `96 MiB` per line to accommodate base64-encoded `64 MiB` `.zip` backups) over `stdin`/`stdout` behind a `127.0.0.1` Node.js HTTP/WebSocket bridge (`browser-server.mjs`). A one-time launch token moves immediately from the URL hash into tab `sessionStorage`, and every HTTP RPC and WebSocket frame validates loopback `Host`, `Origin`, and `X-Typologue-Token`.

```json
{"version":1,"id":"req-1","request":{"operation":"library"}}
```

## Operation Reference by Functional Area

### 1. Library, Public Feeds, and Article Import

| Operation | Purpose and Key Behavior |
| --- | --- |
| `library` | Returns build metadata, active language-pack identity (or `typologue-empty` when running without a pack), runtime speech/inference capabilities, study tracks, lessons, complete works, resumable/completed portions, and saved or removed custom imports. |
| `listFeeds`, `saveFeed`, `listFeedArticles`, `refreshFeeds` | Reads and edits public RSS, Atom, and Wikipedia Featured sources and refreshes up to four enabled feeds concurrently with strict HTTPS validation, private-IP/NAT64 blocking, and preserved cached snapshots on network failure. |
| `discoverPreview`, `speakDiscoverSummary` | Read-only preview of an article's opening sentences, length counts, reading-time estimate, and authored summary audio without creating a practice session. |
| `importArticle`, `loadArticle` | Idempotently imports or edits pasted text, `.txt` / `.md` files, selected `.epub` chapters (preserving navigation titles, authors, and `<ruby>` annotations), feed items, or cleaned public HTTPS pages into an immutable revision. |
| `offlineArticleCopyStatus`, `removeOfflineArticleCopy`, `recoverOfflineArticleCopy` | Checks whether a saved web article revision is free of session/note dependencies, removes its local body while keeping title/URL metadata, and re-downloads it on demand. |

### 2. Practice Sessions, Portion Planning, and Mistake Drills

| Operation | Purpose and Key Behavior |
| --- | --- |
| `previewArticleOverview` | Loads a lesson or confirmed portion, current checkpoint, and audio availability for the pre-practice overview without mutating session state. |
| `workPreview` / `previewStudyPortion`, `reviseStudyPortion`, `beginWorkPortion` | Computes deterministic (and optional local-LLM-refined) sentence-aligned portion boundaries against the learner's daily target, streams bounded 36-sentence scroll windows, and locks a confirmed `[start, end)` sentence range. |
| `open`, `beginPractice`, `resumePractice`, `listPracticeSessions`, `listPracticeAttempts` | Starts, resumes, or lists active, paused, and archived practice sessions pinned to an exact article revision, parse, portion, and input plan (including embedded `romajiRules` when lenient Japanese romaji is enabled). |
| `savePracticeProgress`, `retrySentence`, `skipWord`, `restart` | Commits batched typing progress, completed unit spellings, mistake increments, active elapsed milliseconds, and pause transitions in a single compare-and-swap SQLite transaction; returns `version_conflict` if superseded. |
| `generateMistakeDrill`, `checkMistakeWord`, `getMistakeSource`, `getPassageContext` | Builds up to 24 mistyped-word drill items for the target language, checks answers against the pinned revision's input rules without touching passage checkpoints, and fetches surrounding source sentences with speaker labels. |

### 3. Dictionary Lookup, Speech, and Knowledge Review

| Operation | Purpose and Key Behavior |
| --- | --- |
| `lookup` / `lookupWord`, `lookupKanji` | Resolves context-compatible dictionary senses (including inflected lemmas and reading-specific JLPT/exam tags) in under `5 ms`, plus KANJIDIC2 stroke counts, readings, and glosses for distinct kanji in the selected unit. |
| `speak`, `speakOverview` | Returns `WAV` / `MP3` audio data for a pinned word, sentence, passage, or summary, routing automatically from packaged recordings to imported `Sherpa-ONNX` neural voices to OS offline TTS. |
| `reviewVocabulary`, `getArticleReview`, `setReviewUnfamiliar` | Groups an article or portion's words by sense and grammar by construction with occurrence anchors, filter metadata, and persistent unfamiliar-word toggles. |
| `Language Elements`, `Favorites`, and `Study Notes` operations | Queries words, fixed expressions, and grammar across `Current Text` or `Studied Texts`, resolves verified lexical/WordNet/grammar relationships (and optional bounded local-model grammar contrasts), and saves durable favorite and note snapshots. |

### 4. Asynchronous Local and Remote Text Analysis

| Operation | Purpose and Key Behavior |
| --- | --- |
| `overviewAnalysis`, `waitForOverview` | Prepares or retrieves a single-sentence summary (chunking longer passages and synthesizing cited 0-based source line indices) plus up to two ordered reference-language translations, supporting per-language translation retry by `summaryDigest`. |
| `sentenceTranslations`, `contextualSentenceCards`, `preparePassageAnalysis`, `waitForAnalysis` | Schedules and streams sentence translations (with numeral, weekday, and physical-unit verification), decomposed 1-token word-sense selections, and grounded grammar notes, prioritizing the active sentence ahead of background lookahead scans. |
| `listRemoteProviderProfiles`, `saveRemoteProviderProfile`, `deleteRemoteProviderProfile`, `fetchRemoteProviderModels`, `testRemoteProviderProfile` | Manages `openai_compatible`, `anthropic`, and `gemini` remote profiles with write-only credentials, masked hints, model discovery, and 32-token JSON Schema connection probes. |
| `startProviderSubscriptionAuth`, `pollProviderSubscriptionAuth`, `signOutProviderSubscription` | Runs OAuth 2.0 PKCE loopback or device-code subscription sign-in flows and manages isolated token refresh and sign-out. |
| `getTaskModelRouting`, `saveTaskModelRouting`, `resolveWordSpelling` | Configures per-task local vs. remote routing (plus `fallbackToLocal` and `localAgentWebLookup`) across all five AI tasks and resolves readings, IPA, romaji keys, and source attribution for unfamiliar words on demand. |

### 5. External Resources, Storage Inventory, and Portable Backups

| Operation | Purpose and Key Behavior |
| --- | --- |
| `listResourcePacks`, `choose_resource_file` / `inspectResourceImport`, `commitResourceImport`, `getResourceImportProgress`, `getResourceImportResult`, `cancelResourceImport` | Inspects, stages, `SHA-256`-verifies, activates, switches, and removes `.typopack` language packs, GGUF language models, `CTranslate2` translation archives, and `Sherpa-ONNX` voice packs with crash-recoverable receipts and optional original-file cleanup. |
| `Storage Manager` and cache cleanup operations | Reports measured bytes across the six storage categories and per-article cache components, estimates reclaimable bytes, and runs `Slim`, `Clear`, or `Rebuild` under epoch guards. |
| `exportStudy` / `save_study_export`, `choose_study_backup` / `stageBackup`, `restoreBackup`, `acknowledgeRestore`, `cancelBackup` | Exports portable `.zip` study backups (excluding raw API keys and OAuth tokens) and `.csv` mistake lists, previews staged backups, and atomically restores local study data under a new store `generation`. |
