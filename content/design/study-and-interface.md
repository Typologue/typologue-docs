# Study Workflow and Interface

Typologue organizes reading, lookup, review, and resource management around one calm workflow: choose an authentic text, read or preview a comfortable portion, type through each sentence with inline linguistic support, and revisit unfamiliar words or notes whenever you want. Every screen adapts cleanly between compact portrait viewports ($< 768\text{ px}$ on phones) and expanded widescreen viewports ($\ge 768\text{ px}$ on desktops and tablets).

## Visual Language, Icons, and Content Naming

- Responsive navigation shell: Portrait screens use a five-tab bottom bar (`Practice`, `Discover`, `Saved`, `Resources`, `Settings`); widescreen windows use a left navigation rail so passages and reference panels sit side by side. Both light and dark themes (plus `Follow System`) use low-glare paper and ink palettes that switch immediately without interrupting typing.
- Locally bundled monochrome icons: All navigation icons, action buttons, and resource indicators use monochrome Google Material Icons bundled directly with the app (never loaded from external CDNs and never replaced by colored emoji). Neutral foreground ink keeps controls understated, using the accent color only for active states.
- Contextual read-aloud buttons: Sentence, word, passage, and summary playback all use an icon-only `volume_up` speaker placed directly beside the text it plays, sized to a minimum $48 \times 48\text{ px}$ touch target. Each speaker exposes a specific localized accessible name and hover/focus tooltip (such as reading the current sentence, a named headword, or a completed portion) along with its keyboard shortcut (`Alt+S` for the current sentence, `Alt+W` for the current word). Pressing `Esc` dismisses an open tooltip without moving focus, and navigating away stops playback immediately.
- Plain content labels: User-facing tabs, headings, toggles, and accessibility labels name the study material directly — `Sentence` / `句子`, `Words` / `单词`, `Grammar` / `语法`, `Passage` / `课文`, and `Notes` / `笔记` — reserving UI jargon like "cards" for internal code. Screens never display explanatory meta-annotations or reviewer callouts inside the interface.

## Standard Study Mode and Focus Mode

The typing practice view — and only the typing practice view — offers two complementary reading modes that share the exact same live checkpoint and typed prefix.

### Standard Study Mode

Standard Study Mode is the default view for reading unfamiliar material with full reference support close at hand:

- Passage typing canvas: Untyped text appears in soft ghost ink (`opacity: 0.32`) and turns into solid dark ink as each character is accepted, accompanied by a smooth in-line caret that jumps cleanly across line breaks (and respects reduced-motion preferences). Rejected keys briefly flash the active word in red for $280\text{ ms}$ while keeping your accepted prefix intact. Typing starts as soon as the passage opens; `Space` types a space when focused on the passage and activates buttons only when you explicitly move keyboard focus to a control.
- Article overview before practice: Opening a short lesson or confirmed portion shows its one-sentence summary, reference-language translations, and an expandable `Source sentences` list citing the exact lines behind a generated summary, with a `Start Practice` action pinned within easy reach.
- Live reference panels: Alongside the passage (on the right in widescreen, or in tabs directly below the passage in portrait), learners can inspect the current sentence with toggleable translation (`Alt+T`) and retry on failed translations, view the cursor-synced word definition (plus KanjiVG component groups and KANJIDIC2 stroke counts, readings, and glosses for Japanese kanji), and scroll through matched grammar explanations for the active sentence as background analysis arrives.
- Optional calm typing statistics: A single `Typing statistics` preference controls whether current pace (`CPM` or `WPM`), accuracy, and error count appear in the Standard Study header. Pace and accuracy show a dash until at least $1\text{ s}$ of active focus and a first evaluated input exist.

### Focus Mode

Pressing `Focus Mode` (or `F11`, exiting anytime via `Esc` or the top-right exit button) strips away every analytical panel for second-pass reading or uninterrupted immersion:

1. Navigation rails and right/bottom inspector panels collapse so the passage fills the viewport.
2. Elapsed timers, `CPM` / `WPM`, and accuracy numbers disappear completely, leaving only a thin, numberless progress line pinned with the title and exit button.
3. The passage merges into a single centered, book-like reading sheet with inline furigana above kanji and a compact romaji hint under the active word.
4. Completed earlier sentences (`opacity: 0.38`) and upcoming sentences (`opacity: 0.26`) dim gently so your eyes stay naturally on the active sentence.
5. Tapping or activating lookup on a word opens a temporary inline word sheet inside the page (with read-aloud and close controls) without leaving Focus Mode; pressing `Esc` closes any open tooltip first, then the inline lookup sheet, and then Focus Mode itself, restoring Standard Study Mode with every half-typed prefix and panel state intact.

## Reading Alignment, Romaji Hints, and Dialogue Turns

- Direct-input progress hints: Below the active word, expected keys appear as a continuous string on a stable baseline: accepted prefix keys in dark ink, the next expected key underlined in accent ink, and remaining keys in lighter ink (for example, after typing `n` in `neko`, `n` is dark, `e` is accented and underlined, and `ko` is light). In lenient Japanese romaji mode, typing an alternative valid prefix (such as `iraltusy` for `いらっしゃいませ`) dynamically updates the remaining hint to match your chosen spelling (`iraltusyaimase`) without shifting surrounding text or trailing punctuation.
- Word-aligned Japanese ruby and line breaks: Furigana and display romaji align across the whole word span above the text while key hints sit below. Words stay together on one line whenever space permits; when a narrow viewport forces a wrap inside a multi-character word, it breaks only at verified reading-slice boundaries so each kanji fragment keeps its matching kana and romaji above it. Trailing punctuation clusters with its preceding word so periods and commas never wrap onto a line alone.

| Word | Full Kana and Romaji | Verified Line-Break Slices | Direct Input |
| --- | --- | --- | --- |
| `吾輩` | `わがはい`, `wa ga ha i` | `吾` with `わが` / `wa ga`, then `輩` with `はい` / `ha i` | `wagahai` |
| `先輩` | `せんぱい`, `se n pa i` | `先` with `せん` / `se n`, then `輩` with `ぱい` / `pa i` | `sennpai` |

- Particles, moraic nasal `ん`, and loanwords: The topic particle `は` displays `ha (wa)` above the text, accepts `ha` on the keyboard, and pronounces `wa` in speech. For `ん`, the default hint displays `nn` for unambiguous segmentation while lenient romaji also accepts a single `n` before non-vowel, non-`y` consonants; common loanword digraphs such as `ファ` (`fa`) and `ティ` (`ti` / `thi`) act as single morae.
- Dialogue speaker labels: When a lesson or transcript includes speaker names, each turn displays the speaker label above or beside the utterance in overview, study, Focus Mode, and review, while excluding the speaker's name from typing targets, word counts, and speech synthesis.

## Long Texts, Daily Portions, and Personal Pace

Full-length books and long imported articles are studied in user-adjustable, sentence-aligned portions rather than one overwhelming scroll:

- Daily study target: Each learning language stores a target amount in characters (default for Japanese) or words (default for English) and a `Prefer slightly over target` toggle (defaulting to slightly under). As you adjust the slider or number field, Typologue displays a rounded reading-time range computed locally from your recent active study pace (excluding idle pauses over $2\text{ minutes}$, unfocused windows, and high-skip outliers, and blending smoothly with a comfortable language baseline before you have three completed samples).
- Sentence-aligned boundaries and optional model suggestion: When opening a long work or choosing the next portion, Typologue starts at the first unvisited sentence and recommends a complete-sentence stopping point near your daily target, favoring chapter and paragraph breaks within a $\pm 15\%$ window. If a local instruction model is configured, it can refine that choice among the valid sentence boundaries in the window before you begin dragging handles, while `Reset to suggested` restores the recommendation at any time.
- Interactive monolingual and bilingual preview: Two draggable (and keyboard-steppable) start and end handles let you expand, shrink, or overlap earlier sentences while surrounding context stays visible in soft gray. Toggling `Bilingual` aligns each visible sentence with its reference-language translation (stacked vertically in portrait, side-by-side columns in widescreen), requesting uncached translations only for the visible scroll window.

## Discovering Feeds and Importing Content

- Public feeds and URL lookup: `Discover` filters lessons, full works, custom imports, and public RSS/Atom/Wikipedia Featured feeds by learning language and source, showing sentence/character counts and estimated reading time. Pasting a known article URL into the search bar reopens its saved offline revision directly; pasting a new HTTPS URL opens the import preview.
- Text, file, and EPUB import: `+ Import Text` accepts pasted UTF-8 text, `.txt` / `.md` files, multi-chapter `.epub` books (listing chapters in publication spine order and preserving authored `<ruby>` readings and bylines), and cleaned public web pages. Editing a local text or file creates a new immutable revision while keeping earlier practiced revisions accessible in `Practice`.
- Offline copy management: Downloaded public web articles can remove their local body text when no active checkpoint or saved note depends on that revision, leaving a lightweight card that can re-download the offline copy later.

## Review, Mistake Drills, Vocabulary Links, and Personal Notes

- Completion and three-tab review: Finishing a lesson or portion opens a calm six-metric summary (pace, active focus duration, accuracy/errors, characters, words, and sentences) with `Next Lesson` or `Select Next Portion` actions, followed by `Passage`, `Words`, and `Grammar` tabs. Words group repeated occurrences by dictionary sense and filter by unfamiliar status, session mistakes, part of speech, and curriculum or estimated exam level (`JLPT`, `CET`, `IELTS`, `TOEFL`). Every word and grammar entry jumps straight back to its highlighted source sentence with surrounding passage context.
- Mistake-word drills: `Practice` provides dedicated drills built from words you mistyped in earlier sessions (even if you later finished a retry cleanly), checking answers with the same input rules (including lenient Japanese romaji) without altering your passage checkpoints, plus one-click `.csv` export.
- Cross-article `Language Elements`, `Saved`, and `Notes`: From review or the `Saved` tab, learners can browse words and grammar across the current text or all studied texts, inspect source-backed lexical and grammar relationships (synonyms, antonyms, inflections, WordNet synsets, and paired polite vs. casual constructions) in either a list or relationship graph, bookmark favorites, and write personal notes. Favorites and notes store self-contained snapshots so they remain readable offline even if derived analysis caches are later slimmed or cleared.

## Resources, Storage, Settings, and Interface Localization

- External resources and transparent storage: `Resources` imports and switches `.typopack` language packs, local GGUF language models, `CTranslate2` translation archives, and `Sherpa-ONNX` voice packs, showing measured archive size, estimated installed size, and an opt-in checkbox to trash or delete the downloaded archive after verified installation. `Storage Manager` charts disk usage across six labeled categories (`Language packs`, `Language models`, `Translation models`, `Voices`, `Article cache`, `Other local data`) and lets you slim, clear, or rebuild per-article analysis caches without touching reading progress or notes.
- Per-language settings and reference languages: `Settings` separates language-specific options (Japanese furigana, romaji hints, lenient matching, and direct romaji vs. system IME; English IPA; Korean Hangul settings) from shared typing shortcuts, soft-keyboard suppression when a physical keyboard types, appearance, backup/restore, and analysis routing. A global `Reference languages` priority list lets each target language inherit or customize up to two ordered reference languages (for example, studying Korean through Japanese first and English second) while keeping UI language (`English` or `简体中文`) completely independent.
- Interface message catalogs: All fixed UI strings and accessible labels live in flat dot-keyed ICU MessageFormat JSON catalogs (`app/shared/i18n/en.json` and `app/shared/i18n/zh-CN.json`), keeping English and Simplified Chinese interfaces strictly aligned across portrait and widescreen layouts.

| Key | Simplified Chinese | English |
| --- | --- | --- |
| `practice.word_tab` | 单词 | Words |
| `practice.metrics.accuracy` | 正确率 {percent} | Accuracy {percent} |
| `resource_import.source_size` | 资料包文件大小 | Pack file size |
| `resource_import.estimated_size_range` | 约 {min, number} 至 {max, number} {unit} | About {min, number} to {max, number} {unit} |
