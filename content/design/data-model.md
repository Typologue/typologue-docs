# Data Model

Typologue separates an article's text from how it is tokenized, how it is typed, and what the learner records along the way. Keeping these layers distinct means you can edit an imported text, switch reference languages, or upgrade a language pack without breaking half-finished practice sessions or stranding saved notes.

## Core Identifiers and Text Spans

| Identifier | Scope and Lifecycle |
| --- | --- |
| `articleId` | Stable identity of an entry in the library (a feed item, public URL, imported file, pasted text, or packaged lesson/work). |
| `revision` | Immutable snapshot of an article's normalized UTF-8 body, title, language, block structure, and authored `<ruby>` readings. Editing a local article creates a new revision while earlier practiced revisions remain intact. |
| `parseId` | Immutable sentence and token breakdown produced for a single content revision under a pinned tokenizer and dictionary version. |
| `inputPlanId` | Immutable typing plan generated for a parse under a chosen input profile (such as lenient Japanese romaji, strict romaji, system IME, or Korean `Dubeolsik` jamo). |
| `portionId` | A non-empty contiguous range of complete sentences `[startSentence, endSentence)` within a revision, used for studying long works in daily segments. |
| `sessionId` | A single practice run pinned to an exact article revision, parse, portion, and input plan, tracking active time, checkpoints, and mistyped units. |
| `itemId` | Namespaced identifier for a dictionary sense, grammar construction, fixed expression, or temporary article-scoped word observation. |

All text anchors use zero-based, half-open UTF-8 byte spans `[start, end)` on valid Unicode scalar boundaries over NFC-normalized text with `LF` line endings. Display targets and cursor positions align to extended grapheme clusters, while UI adapters convert byte spans to native string indices as needed.

## Articles, Sentences, Tokens, and Input Plans

- Articles and blocks: Each `ArticleRevision` stores ordered non-overlapping `Blocks` (paragraphs, headings, quotes, or list items) plus optional `sourceRuby` annotations preserved from HTML or EPUB sources. `Sentences` never cross block boundaries; optional dialogue `speaker` names attach to sentences as metadata without entering the typed text slice.
- Tokens, readings, and reading slices: Each sentence is partitioned into ordered `Tokens` (words, punctuation, whitespace, numbers, or symbols) with optional morphological lemmas, part-of-speech tags, and `ReadingAnnotations`. Multi-character Japanese words can carry verified `readingFragments` mapping grapheme sub-spans to matching kana and romaji slices so narrow screens can wrap cleanly only at valid mora boundaries.
- Example (`吾輩は猫である。`, opening sentence of Natsume Soseki's *I Am a Cat*):
  - Tokens cover `吾輩` `[0, 6)`, `は` `[6, 9)`, `猫` `[9, 12)`, `で` `[12, 15)`, `ある` `[15, 21)`, and `。` `[21, 24)`.
  - `吾輩` carries reading `わがはい` (`wagahai`) split into verified fragments `吾` (`わが` / `waga`) and `輩` (`はい` / `hai`); grammar construction `である` spans two tokens `[12, 21)`.
- Separation of display readings and typing steps: Display annotations (`furigana`, `romaji`, `IPA`) control only what is shown on screen — toggling them mid-session never alters how keys are evaluated. The `InputPlan` defines ordered typing steps: a single Japanese character such as `ん` maps to two direct keys (`nn`, or contextual `n` under lenient rules), the topic particle `は` displays `ha (wa)`, accepts `ha`, and speaks `wa`, and each modern Korean syllable decomposes arithmetically from `0xAC00` into case-sensitive `Dubeolsik` jamo keystrokes.

## Practice Progress, Portions, and Pace

- Checkpoints and evaluation metrics: A `ResumeCheckpoint` stores `sessionId`, monotonic `sequence`, `(sentence, unit)` cursor, current partial key prefix `typed`, cumulative `accepted` and `errors` counts, deduplicated `skipped` and `mistyped` unit coordinates (with per-unit `mistakeCounts`), `complete` status, and active foreground `elapsedMs`.
- Completion and calm pace math: Accuracy equals $\text{accepted} / (\text{accepted} + \text{rejected})$, excluding explicit skips and uncommitted IME composition. Character pace (`CPM`) and word pace (`WPM`) count each completed target at most once across retries, pause automatically when the window loses focus or sits idle for $2\text{ minutes}$, and remain unavailable until at least $1\text{ s}$ of active time and one typed unit exist.
- Long-work coverage: Across a long work's whole-text and portion sessions, `ArticleProgress` merges sentence coverage while distinguishing sentences typed in full from sentences visited with skipped words. Restarting a completed range archives the previous run in `practice_attempts` and starts a fresh `sessionId` so earlier mistake history and archived reviews stay intact.

## Knowledge Items, Favorites, and Personal Notes

- Grounded vocabulary and grammar records: `WordCard` and `GrammarCard` entries link an `itemId` (such as `jmdict:1606640:1` or a versioned grammar catalog construction) to one or more verified `Occurrence` spans in a sentence, carrying source edition/locator citations, independent `Classifications` (part of speech, curriculum unit, estimated exam tag, or named-entity category), and optional model-generated contextual notes.
- Durable personal snapshots: Marking an unfamiliar word, saving a `Favorite`, or writing a `StudyNote` writes a self-contained `SavedItem` snapshot (headword, reading, core gloss or construction note, source attribution, typing hint, and optional source-sentence excerpt). Personal notes and favorites survive cache cleanup, language-pack switches, and article edits without losing their original revision anchors.
