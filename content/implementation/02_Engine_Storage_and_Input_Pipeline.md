# Engine, Storage, and Input Matching

Fast typing feedback, durable revision-safe checkpoints, complete IME-grade Japanese romaji matching, and sentence-aligned long-book portioning all sit on the critical path of every study session. This chapter walks through how they are implemented across the Rust engine and frontend preview layers.

## Bundled SQLite Storage and Immutable Revisions

Typologue embeds `rusqlite = "0.37"` (`bundled` and `hooks` features) so every operating system runs the exact same SQLite build. Core persistence modules live in `lib.rs`, `articles.rs`, `practice/sessions.rs`, `personal.rs`, `analysis_cache.rs`, `history.rs`, and `backup.rs`:

- Append-only article revisions (`articleId + revision`): Editing the title or body of an imported text creates a new revision instead of overwriting previous text in place. Archived sessions, favorites (`sentenceIndex + unitRange`), and study notes stay bound to the exact revision where you created them, so `View article` never drifts onto wrong byte offsets.
- Reference-language-independent checkpoints: Each lesson or confirmed portion tracks `PracticeSession` and `Checkpoint` (`sessionId`, `sequence`, `sentence`, `unit`, `typed`, `complete`, keystroke/error totals, and `elapsedMs`) by learning language rather than reference language, so switching between Chinese and English glosses mid-passage preserves your exact cursor.
- Seamless pack-upgrade resume: Upgrading or switching `.typopack` revisions rebinds existing checkpoints by `lessonId + revision` while keeping half-typed prefixes intact (for example, typing `ira` on `いらっしゃいませ`, upgrading the pack, and finishing with `ltusyaimase`).
- Single-transaction `.zip` backup and restore: `backup.rs` and `backup/zip.rs` snapshot learner tables into a verified `.zip` archive (`packId`, `packRevision`, `generation`) and restore them atomically after user preview confirmation.

## Optimistic Input Preview and Drain-Before-Navigation Saves

High-speed typing paired with route changes creates a subtle race: if a batched `savePracticeProgress` RPC is still in flight when the user clicks `Settings` or `Back`, naive navigation can drop the final keystrokes or fail to record the paused state. Typologue prevents this with a three-part pipeline:

1. Isomorphic frontend input preview (`app/web/public/typologue-input-preview.js` and `app/flutter/lib/input_preview.dart`): Keystrokes advance the local cursor, solid-ink characters, error flash, and dynamic romaji hint synchronously in memory in under $9\text{ ms}$ without waiting on IPC.
2. Serialized batch queue (`app/web/src/bridge.ts` and `app/src-tauri/src/practice/progress.rs`): Batched commits send monotonic `expectedVersion` (`sequence`) numbers alongside `completedUnits` (actual typed spelling, error counts, and active milliseconds) so the engine updates checkpoints, mistake queues, and pace history atomically.
3. Pre-navigation drain barrier: Leaving the study screen or pausing waits for in-flight batch saves and flushes pending keystrokes ahead of `pause` before completing the route transition, eliminating dropped keys and `version_conflict` races.

## Kana-Graph Lenient Japanese Romaji Matcher

Japanese learners routinely mix Hepburn, Kunrei-shiki, Nihon-shiki, `x-` / `l-` small-kana spellings, doubled consonants or explicit `ltu` / `xtu` sokuon, and single-`n` vs. `nn` moraic nasals. Instead of maintaining brittle ad-hoc alias lists, Typologue ships a complete standard Japanese IME romaji table (`romaji/japanese-romaji.json` in language packs, mirrored in `app/shared/rules/japanese-romaji.json` when running without a pack) shared by `app/src-tauri/src/romaji.rs` and both frontends:

```mermaid
flowchart TD
  Unit["Japanese Word Unit"] --> Strict{"Lenient romaji off?"}
  Strict -- "Yes" --> Exact["Pinned unit.keys"]
  Strict -- "No" --> Graph["Kana-Graph Matcher"]
  Graph --> Norm["Katakana to Hiragana"]
  Norm --> Match{"Direct graph match?"}
  Match -- "Yes" --> Hint["Dynamic Next-Key Hint"]
  Match -- "No" --> Recover["Reverse-Romaji Recovery"]
  Recover --> Hint
```

- Katakana normalization and particle rules: Folds katakana to hiragana while keeping `ー` (`-`), accepts `wo` and `o` for `を`, and keeps topic particle `は` accepting `ha` while pronouncing `wa`.
- Parallel kana-graph expansion: Accepts contracted palatalized syllables both as combined forms (`しゃ` -> `sha`, `sya`, `shya`) and explicit small-kana decompositions (`sixya`, `shilya`); accepts sokuon `っ` via doubled next consonants (`cchi`, `tchi`, `ssha`) or explicit `xtu` / `ltu` / `xtsu` / `ltsu`; and accepts single `n` for `ん` before consonants outside `a/i/u/e/o/y/n` while requiring `nn` or `n'` before vowels, `y`-row kana, or unit boundaries.
- Full-pack coverage audit: Across all 563,649 kana-candidate units in the multilingual pack, `99.96%` match the kana graph directly, and the remaining `222` special long-vowel or kanji-reading cases from Open JTalk and editorial annotations resolve cleanly through a reverse romaji-to-kana recovery pass with zero prefix conflicts.
- Dynamic live hint completion and mistake-drill parity: Typing `iraltusy` on `いらっしゃいませ` immediately updates the bottom hint from `irasshaimase` to `iraltusyaimase` (underlining `a`) with `0.000 px` layout shift; turning off `Lenient matching` omits `romajiRules` to enforce strict pinned keys, and `mistakes.rs` uses the exact same matcher during mistake drills.

![Live lenient Japanese romaji hint on Web](../screenshots/web-study-tea-lenient-wide.png)

![Live lenient Japanese romaji hint and kanji reference on Flutter](../screenshots/flutter-study-tea-lenient-wide.png)

## Long-Text Portion Engine and Pace Estimator

Full-length classics (*吾輩は猫である* at 9,106 sentences / 318,338 characters; *猫の事務所* at 221 sentences / 6,210 characters) are sliced on demand by `works.rs`, `boundary.rs`, and `pace.rs`:

- Sentence-boundary selection: `previewStudyPortion` scores complete-sentence endpoints near the learner's daily character or word target according to `preferOverTarget`, favoring chapter and paragraph breaks so portions stop at natural narrative pauses.
- Live boundary dragging and windowed bilingual preview: `reviseStudyPortion` updates counts and time estimates immediately as start/end handles move, while `requestPortionPreviewTranslations` translates only the visible scroll window in bilingual mode.
- Robust personal pace fitting: `pace.rs` retains up to 32 recent completed foreground sentences per language (pausing after $2\text{ minutes}$ idle and filtering high-skip outliers), blending your personal median rate with a calm language baseline when fewer than three samples exist.

![Long-work portion selector with chapter navigation on Web](../screenshots/web-portion-soseki-wide.png)

![Long-work portion selector on Flutter](../screenshots/flutter-portion-cat-wide.png)

## Multi-Format Article Ingestion

`app/src-tauri/src/articles/` (`text.rs`, `html.rs`, `korean.rs`, `feeds.rs`, `network.rs`, `offline.rs`) normalizes all four user-import channels into the same revision format:

- Plain text and Markdown: Applies NFC normalization and block/sentence segmentation, runs embedded `Lindera 6.2.0` (`IPADIC`) tokenization and furigana/romaji generation for Japanese, decomposes Hangul syllables into `Dubeolsik` jamo keys in `korean.rs`, and preserves decimal numbers across all three languages.
- EPUB chapters: `app/web/public/typologue-epub.js` parses the local ZIP central directory and OPF spine (`<= 32 MiB`), lists EPUB 3 / NCX chapter titles in reading order, and passes the chosen chapter XHTML (`<= 512 KiB`) to `html5ever` while preserving authored `<ruby>` spans and publication authors.
- Public web pages and RSS/Atom feeds: `network.rs` enforces public `HTTPS` targets while blocking loopback, private-LAN, and embedded NAT64 private IPs; `html.rs` extracts semantic `<article>` / `role="main"` / `articleBody` blocks and JSON-LD headlines/bylines into durable offline revisions.
