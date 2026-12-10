# 02. Core Engine, Storage Architecture, and Input Pipeline

Typologue's core strength lies in zero-latency typing feedback, strongly consistent checkpoint persistence, a lenient Japanese romaji engine covering the full spectrum of standard Japanese IME variants, and dynamic segmentation of long texts paced to each learner's personal speed. This chapter breaks down how these core modules are implemented across the Rust engine and frontend preview layers.

## 2.1 SQLite Persistence and Revision Snapshot Model

The engine uses `rusqlite = "0.37"` (with the `bundled` and `hooks` features enabled), embedding a unified SQLite version to eliminate behavioral differences across OS-provided SQLite libraries. Core persistence logic is organized across `lib.rs`, `articles.rs`, `practice/sessions.rs`, `personal.rs`, `analysis_cache.rs`, `history.rs`, and `backup.rs`.

### Key Data Boundary Design

- Immutable passage revisions (`articleId + revision`): Every imported or edited passage is stored as an append-only revision that is never overwritten. Even if the learner edits the title or body of an already-practiced passage, completed records, saved item anchors (`sentenceIndex + unitRange`), and study notes from earlier versions remain bound to their original revision, guaranteeing that "View Original Sentence" never drifts.
- Decoupled checkpoints and sessions: Each passage or long-text portion maintains its own `PracticeSession` and `Checkpoint` (recording `sessionId`, `sequence`, `sentence`, `unit`, `typed`, `complete`, as well as cumulative keystrokes, error count, and elapsed time). Switching the reference language for the same passage (for example, a Japanese learner switching between Chinese and English glosses) shares the same progress checkpoint.
- Cross-pack-version checkpoint migration: When an external language pack is upgraded or switched across versions, the engine rebinds existing checkpoints by `lessonId + revision` while preserving already-typed prefix characters (for example, after typing `ira` for `いらっしゃいませ` and upgrading the language pack, restarting and typing `ltusyaimase` resumes seamlessly).
- Complete backup and lossless restore: `backup.rs` and `backup/zip.rs` package learner progress, preferences, saved items, notes, mistake records, imported passages, and revisions into a ZIP archive with verification metadata (`packId`, `packRevision`, `generation`), presenting a preview for confirmation before performing an atomic single-transaction restore.

## 2.2 Optimistic Concurrency Write Queue and Zero-Key-Loss Navigation

High-frequency typing combined with screen navigation introduces a classic race condition: if an earlier `savePracticeProgress` RPC returns late while the learner clicks "Settings" or "Back", unflushed keystrokes and the paused state can easily be lost.

The current implementation establishes three layers of protection between both clients and the engine:

1. Frontend instant-preview state machine (`app/web/public/typologue-input-preview.js` and `app/flutter/lib/input_preview.dart`): On each keystroke, the client synchronously advances the optimistic cursor, highlights typed characters, and updates dynamic hints locally, keeping visual response within `$< 9\text{ ms}$` without ever blocking the UI thread on an IPC round trip.
2. Serialized batch-commit queue (`app/web/src/bridge.ts` and `app/src-tauri/src/practice/progress.rs`): Each session carries a monotonically increasing `expectedVersion` (`sequence`). Each batch commit includes not only the current checkpoint, but also the list of units completed in that batch—`completedUnits` (containing the learner's actual typed `spelling`, error count, and elapsed time)—to update the mistake log and personal typing pace in real time.
3. Pre-navigation drain barrier: When the learner leaves the study screen or triggers a pause, the frontend bridge first awaits in-flight commits and flushes any pending keystrokes to the engine before `pause`, switching routes only after persistence is confirmed so that no keystrokes are lost and no sequence conflicts occur.

## 2.3 Embedded Full Lenient Japanese Romaji Engine

When practicing Japanese typing, learners frequently mix Hepburn, Kunrei-shiki, and Nihon-shiki romanizations, `x-`/`l-` small-kana decompositions, doubled consonants or explicit `ltu`/`xtu` for sokuon, and omitting the second `n` for moraic `ん` before non-vowel, non-`y` rows. Relying on scattered hard-coded aliases leaves major coverage gaps across combinations such as `chi`/`ti`, `sha`/`sya`, `tsu`/`tu`, `ji`/`zi`, and `nn`/`n`.

Typologue distributes the complete standard Japanese IME romaji rule table as a standard payload inside the Japanese language pack (`romaji/japanese-romaji.json`, 5,461 bytes, `kind: "romaji"`, SHA-256 `ba02bb3f30105a73526121bd3d3c3855c6bc8731d6eb7e2a3f1656c797273cc8`), while keeping a packless cold-start default table at `app/shared/rules/japanese-romaji.json` that is consumed uniformly by the backend engine and both frontends.

### Rule Table Structure and Dual-Algorithm Coordination (`app/src-tauri/src/romaji.rs`)

```mermaid
flowchart TD
  Unit["Japanese Unit (text, reading, romaji, keys)"] --> Strict{"lenient == false?"}
  Strict -- Yes --> Exact["Use pinned unit.keys only (omit romajiRules)"]
  Strict -- No --> Graph["Kana-Graph NFA Matcher (kana -> romaji tables)"]
  Graph --> Standard["Normalize Katakana -> Hiragana (keep long vowel mark)"]
  Standard --> Match{"Direct kana-graph match?"}
  Match -- Yes (99.96%) --> Hint["Dynamic next-key completion matching typed prefix"]
  Match -- No (222 exceptions) --> Recover["Reverse-Romaji Kana Recovery (from Open JTalk/editorial reading)"]
  Recover --> Hint
```

The core algorithm consists of five parts:

- Normalization layer: Maps katakana to hiragana while preserving the long vowel mark `ー` (mapped to `-`), and accommodates historical particle spellings (such as accepting both `wo` and `o` for particle `を`, and matching particle `は` as `wa` based on contextual reading).
- Kana-Graph Matcher: Expands the state machine in parallel with longest-mora preference and decomposed combinations. For contracted syllables (yoon, such as `しゃ`), it accepts both single-unit spellings (`sha`, `sya`, `shya`) and "base kana + `x`/`l` small kana" decompositions (`sixya`, `shilya`, etc.). For sokuon `っ`, it accepts both doubled following consonants (including multi-letter onset rules like `cchi`, `tchi`, and `ssha`) and explicit `xtu`/`ltu`/`xtsu`/`ltsu`. For moraic nasal `ん`, it allows automatic disambiguation of a single `n` before consonants (outside `a/i/u/e/o/y/n`), while requiring `nn` or `n'` before vowels, the `y` row, or at the end of a unit.
- Open JTalk reverse-romaji kana recovery: A full audit of all 563,913 Japanese typing units in the language pack showed that 99.96% of the 563,649 kana-candidate units match the kana graph directly, while the remaining 222 special long-vowel or kanji-reading exceptions originating from Open JTalk or editorial readings are automatically resolved by the reverse romaji-to-kana recovery pass with zero prefix conflicts.
- Dynamic real-time hints: When the learner types a non-default variant prefix (for example, typing `iraltusy` for `いらっしゃいませ`), both the Rust engine and the frontend previewer dynamically switch the key hint below from the default `irasshaimase` to the complete spelling matching the typed prefix—`iraltusyaimase`—and highlight the next expected key `a` to avoid visual misdirection.
- Strict-mode and mistake-review consistency: When "Lenient matching" is turned off in Settings, the `Study` payload omits `romajiRules` and strictly falls back to each unit's pinned `keys`. Mistake review (`mistakes.rs`) also invokes the same unified `romaji` rules to validate learner input, ensuring identical matching behavior across regular lessons and mistake practice.

Live capture below (after typing `iraltusy` in Standard Study Mode, the bottom hint switches in real time to `iraltusyaimase` with zero layout shift on the surface text or punctuation):

![Real-time lenient Japanese romaji hint on the Web client](../screenshots/web-study-tea-lenient-wide.png)

![Real-time lenient Japanese romaji hint and kanji reference on the Flutter client](../screenshots/flutter-study-tea-lenient-wide.png)

## 2.4 Long-Text Portion Engine and Personal Pace Estimation

Long public-domain literary works (such as Natsume Soseki's *吾輩は猫である* at 9,106 sentences / 318,338 characters, or Kenji Miyazawa's *猫の事務所* at 221 sentences / 6,210 characters) cannot be practiced in a single sitting. The engine implements interactive portion planning in `works.rs`, `boundary.rs`, and `pace.rs`:

- Whole-sentence boundary planning: `previewStudyPortion` uses the learner's configured daily target (by character or word count) and the "Prefer slightly over target" toggle to slice recommended ranges on whole-sentence boundaries, applying extra weight to chapter headings and natural paragraph breaks so complete thoughts are never abruptly cut off.
- Bidirectional draggable boundaries and lossless recalculation: `reviseStudyPortion` lets the learner drag or step-adjust both the start and end boundaries in the preview screen, recalculating sentence count, character count, and estimated time in real time; when switching to Bilingual mode, `requestPortionPreviewTranslations` generates or loads cached translations on demand only for sentences in the currently visible window.
- Personalized duration estimation: `pace.rs` combines effective typing rates from recent real study sessions in that language (filtering out long-pause outliers) to output a range estimate (for example, "about 6 to 8 minutes"), falling back to a language-calibrated default baseline speed on cold start when no history exists.

![Long-text portion selection and chapter jumping on the Web client](../screenshots/web-portion-soseki-wide.png)

![Long-text portion selection screen on the Flutter client](../screenshots/flutter-portion-cat-wide.png)

## 2.5 Passage Import and Multi-Format Parsing Pipeline

`app/src-tauri/src/articles/` (including `text.rs`, `html.rs`, `korean.rs`, `feeds.rs`, `network.rs`, and `offline.rs`) implements a unified ingestion pipeline across four source categories:

- Pasted text and local TXT files: Applies unified ICU NFC normalization along with paragraph and punctuation sentence splitting; Japanese is tokenized by the embedded Lindera 6.2.0 (IPADIC dictionary) to generate hiragana readings and romaji segments, Korean is decomposed into syllables and typing key sequences by `korean.rs`, and English preserves original word forms and punctuation.
- EPUB e-books: The shared frontend parser `app/web/public/typologue-epub.js` (312 lines) reads the ZIP directory and OPF spine locally, lists chapters for the learner to choose from, and sends the selected chapter XHTML to the backend `html5ever` sanitizer to extract body text and author metadata.
- Public web pages and RSS/Atom feeds: `network.rs` permits only explicit learner-triggered public HTTP(S) requests while blocking private-network and loopback addresses (SSRF protection); `feeds/parse.rs` properly resolves relative `xml:base` URLs, falls back across multiple `alternate` links, and prioritizes publication dates; once fetched, an offline copy is generated immediately so the learner can reopen and practice at any time without network access.
