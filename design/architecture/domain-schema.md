# Domain Schema for Articles, Language Analysis, and Practice

The first executable draft pins authored sentence and unit indexes to a lesson revision. [Draft lesson and checkpoint contract](runtime-and-language-packs.md#engine-binding-and-study-state)

This specification defines data meaning, identity, relationships, and lifecycle. It is shared by all UI and engine implementations. The [local storage schema](storage-and-backup.md) defines persistence and the [engine protocol](engine-protocol.md) defines exchange. Field names identify concepts. The protocol defines their wire representation. Standalone schema ownership is a project requirement. The records below form the proposed version 1 baseline for implementation.

## 1. Identity and Coordinates

| Identifier | Scope and lifecycle |
| --- | --- |
| Article ID | Stable identity of one library item. For a feed item, resolve the source key and external item ID first, then the source and canonical URL when an item ID is absent. A manual import gets a new ID unless the user edits an existing item. Store the origin separately from the body. |
| Content revision ID | Immutable version of an article's canonical title, body, language, block layout, and authored annotations. Updating them creates a new revision under the same article ID. A content digest on a versioned canonical representation detects unchanged content within that article. Feed metadata refreshes leave the revision intact. |
| Parse ID | Immutable analysis of one content revision with a pinned parser and tokenizer profile. A new tokenizer or alignment policy can create a new parse for the same text. Block IDs belong to the revision. Sentence and token IDs belong to the parse. |
| Input plan ID | Immutable executable input plan for one parse and a pinned input profile. A plan captures language mode, accepted variants, normalization rules, punctuation policy, and automaton version. |
| Study item ID | Namespaced identity for a dictionary sense, a verified named entity, a fixed expression, or a grammar construction. Pack versions remain on evidence references. Unknown word senses use a provisional key scoped to the article parse and normalized form plus reading when known. |
| Study portion ID | Immutable article revision, parse, and selected sentence range, with a counting profile. An input plan can be reused by different portions of its parse. |
| Practice session ID | Identity of one practice run pinned to an article, content revision, parse, input plan and selected portion. A later practice run has its own ID. |

Use opaque IDs. Ordered lists carry a zero-based ordinal or an explicit ordered sequence. All document anchors use zero-based, half-open UTF-8 byte spans into the same canonical article body. Each boundary must land at a valid Unicode scalar boundary. Editable display selections, cursor targets, and input-step boundaries respect extended grapheme clusters. Fine linguistic alignment can name a sub-grapheme part with an explicit index in the token or reading layer. It always carries the enclosing body span. UI adapters convert offsets to their native string indices. [Unicode Text Segmentation](https://www.unicode.org/reports/tr29/)

## 2. Article and Text Structure

| Record | Required fields and relationships |
| --- | --- |
| Article | ID, origin kind (feed, URL, file, pasted text, or bundled sample), current revision ID, creation time, and availability. Optional origin metadata includes source ID, external item ID, source URL, publication timestamp, and imported filename label. |
| Article revision | Article ID, revision ID, authoring language, optional title, canonical body, content digest, canonicalization profile, extraction profile, ordered blocks, authored annotations, and creation time. Preserve original authored readings as annotations when present. |
| Block | ID, ordinal, kind (paragraph, heading, quote, or list item), and body span. Blocks are ordered and disjoint. Layout separators between blocks remain in the body. |
| Authored annotation | Type, anchor span, value, and provenance within the source. Author-supplied ruby is a reading annotation attached to the base text. It is separate from generated reading and pronunciation layers. |
| Article parse | Parse ID, revision ID, parser profile and version, language, and ordered sentences. A parser profile records segmenter, tokenizer, Unicode data, and lexical resource versions used to construct the parse. |
| Sentence | ID, ordinal, parent block ID, body span, ordered tokens, and an optional source speaker name for a transcribed dialogue. Its display text is the exact slice of the canonical body. The speaker name stays outside that slice and its input plan. Sentences stay within one block. The parser accounts for inter-sentence whitespace as layout, and retains punctuation in each sentence where present. |

Canonicalize plain text to NFC and LF using a versioned extraction policy. Define block boundaries and separators at extraction time and preserve internal spacing and punctuation. Save the readable body and a source locator so the article remains available offline. Raw HTML, EPUB containers, and original binaries are optional import artifacts with separate retention. Avoid storing the same body or summary with each session. Use time values in UTC epoch milliseconds and BCP 47 language tags. [Unicode Normalization Forms](https://www.unicode.org/reports/tr15/)

On source change, keep old revisions referenced by practice history or saved items. Sessions opened on an earlier revision continue with their pinned parse and input plan. A new session uses the current revision. Parser reprocessing does not modify the underlying article or automatically move existing session positions.

## 3. Tokens, Readings, and Input Plans

Draft Korean practice applies NFC before parsing and maps modern Hangul syllables to their initial, medial and final jamo. The pinned plan stores case-sensitive Dubeolsik keystrokes and retains the original source span. Uppercase keys represent the shifted consonants and vowels.

Draft Japanese imports with IPADIC pin the Lindera dictionary edition and the resulting source-aligned units. Display readings use kana and direct-input steps preserve the accepted romaji forms. Contextual particles can have separate typed and spoken forms. For example, topic は accepts `ha` and sounds as `wa`. Unresolved spans use the local reading path and retain their source text.

| Record | Fields and invariants |
| --- | --- |
| Token | ID, ordinal, body span, kind (lexical, punctuation, whitespace, number, symbol, or unknown), and optional lexical normalization. Surface text is obtained from the body span. Ordered tokens partition the sentence span, including punctuation and whitespace. |
| Lexical analysis | Lemma, optional normalized lookup form, part of speech, source tagset, optional inflection and register, and dictionary sense candidates. Preserve alternatives when multiple analyses fit. Record analyzer provenance. |
| Morphological unit | Optional span or explicit sub-token alignment, original form, normalized form, and features. Units describe stems, particles, endings, or compounds without changing the primary token sequence. |
| Reading annotation | Body span, display reading, optional display romanization, optional pronunciation hint, source (authored, lexical, or generated), and optional ordered reading slices. An annotation can cover one or more tokens. Several display layers may share a span. |
| Input plan | ID, parse ID, profile, plan-format version, and ordered per-sentence input steps. Each step has an ID, body span, optional subunit index, input policy (required, auto-advance, or optional), and deterministic acceptance rules. A display target has a per-plan ID, a grapheme span and a mapping to one or more steps. Multiple typing steps can therefore count as one written character. |
| Input profile | Language mode, text normalization and case rules, variant policy, punctuation and skip settings, and pinned matching algorithm version. Display and shortcut preferences remain independent. Resolve input-mode and matching defaults for the article language when creating a plan. Showing or hiding kana, romaji or IPA changes presentation. A saved session continues to use the same accepted input rules. |

Input steps define how to advance through the text. A Japanese reading can have several steps for one written span and accept multiple romanized sequences. A Korean typing profile can use jamo steps for one display syllable. IME mode consumes committed text, and accepted direct-input sequences follow the plan's transition rules. Convert alternatives that share prefixes into a deterministic state machine with explicit terminal and ambiguity handling. The plan defines accepted input symbols, boundary handling, and which display targets count as entered. Ruby describes how text is presented. The plan independently describes how it is typed.

### 3.1 Example of Text and Token Anchors

The first sentence of Natsume Soseki's *I Am a Cat* is rendered here with authored ruby extracted into the reading layer. The example assumes the source's paragraph indent is handled as layout and this sentence starts at byte zero of the example body. [Aozora Bunko edition](https://www.aozora.gr.jp/cards/000148/files/789_14547.html)

| Sentence text | Token spans and ruby |
| --- | --- |
| 吾輩は猫である。 | A valid primary segmentation is 吾輩 at `0,6)`, は at `[6,9)`, 猫 at `[9,12)`, で at `[12,15)`, ある at `[15,21)`, and 。 at `[21,24)`. The authored reading わがはい covers `[0,6)`. A grammar occurrence for である may cover `[12,21)` across two tokens. |

### 3.2 Reading Alignment and Japanese Input

A reading slice maps a grapheme-aligned body span to a UTF-8 byte span in the parent display reading and, where available, to a span in its display romanization. Keep the verified slices in source order. Allow a line break only where the renderer can partition the word's base text and every visible annotation layer into matching contiguous fragments, using boundaries between whole reading units. Resolve the contextual reading before layout and slice those same strings for display after wrapping. Missing alignment leaves the whole group indivisible. Presentation spaces between morae are added after alignment.

For `吾輩` at body span `[0,6)`, the aligned body spans `[0,3)` and `[3,6)` use `わが` and `はい`. Their byte spans in `わがはい` are `[0,6)` and `[6,12)`. The corresponding spans in `wagahai` are `[0,4)` and `[4,7)`. Both fragments retain their parent reading and word identity. [I Am a Cat fixture (`resources/language-packs/definitions/ja/corpus/soseki-i-am-a-cat.txt`)

In the draft, the engine projects both verified examples as optional `readingFragments` on the existing word unit. Each fragment carries its base text, kana, and displayed romanization. The resolver checks the whole contextual reading against the approved alignment before projecting the slices. The stored word and its expected key patterns supply the typing cursor and lookup address.

The pinned direct romaji plan maps the Japanese reading unit `ん` to the two keys `nn`. The first `n` creates a resumable partial matcher state and the second completes the single reading unit. Display romanization can retain `n` at that position. For the topic particle は, the plan stores `ha` as the key string and the reading annotation adds the contextual pronunciation in `ha (wa)`. Reflow keeps the plan, step identities, cursor, and partial matcher state. Kana entry and IME input continue to use their own input-profile rules. [Word readings and line breaks](../product/vision-and-prd.md#312-word-readings-and-line-breaks)

Treat recognized loanword kana combinations as one mora when producing direct keys for a new Japanese import. For example, `ファ` uses `fa`, `ティ` uses `ti` with the tolerant alternative `thi`, and `ッチェ` uses `tche`. Keep the complete original kana span under those keys. If a tokenizer boundary falls inside the mora, use the local reading rule for that span. The app defines its direct keys independently of the system IME. [Agency for Cultural Affairs tables for loanword kana](https://www.bunka.go.jp/kokugo_nihongo/sisaku/joho/joho/kijun/naikaku/gairai/honbun01.html)

## 4. Learning Knowledge and Derived Results

| Record | Fields and relationships |
| --- | --- |
| Vocabulary card | Study item ID, lemma or form, reading, optional dictionary sense ID, source-backed glosses, contextual note and its language, classifications, and evidence. Distinct senses retain distinct IDs. |
| Grammar card | Study item ID, construction ID, display label, explanation and its language, classifications, and evidence. Context-specific explanations stay attached to their occurrences. |
| Occurrence | Parse ID, sentence ID, optional token IDs, and one or more body spans. Several cards can overlap and a discontinuous construction can use several spans. Enforce each anchor against its sentence and revision. |
| Evidence reference | Pack ID, release version, entry ID, source ID, and edition, lesson, page, or entry locator. Copy the human-readable attribution needed to review a visible result offline. |
| Classification | Scheme, label, source and source version, optional curriculum unit, and status (mapped, estimated, uncertain, or inferred). Curriculum, exam alignment, entity, and lexical tags are independent axes. An unknown value is represented by absence. Conflicting mappings remain source-scoped. |
| Learner item state | Learner-local study item ID, familiarity state, and updated time. Favorites and notes have independent records. User state is independent of generated cards. A provisional key can acquire a confirmed sense through explicit reconciliation. |

An exact level assignment binds a named scheme and catalog revision to a source sense or construction. A locally authored gloss can inherit an assignment from its explicitly linked source sense while retaining its original identity and definition. Favorite snapshots preserve the assignment's display label, source name, edition, locator and status independently of later resource changes.

An analysis result is a typed, versioned overlay. Summary stores one sentence and its evidence anchors, scoped to a full short article or an exact study portion. A summary translation names the exact summary digest it translates. Sentence translation names the parse and sentence and stores the target language and text. Vocabulary and grammar results carry card occurrences for a sentence. Record provider, model/profile, prompt or rule version, and dependent pack versions. Keep validated empty results distinct from failures and pending work. Store base lookups and model enrichment separately, then merge only supported updates. Article review groups vocabulary by sense and grammar by construction while preserving all occurrences and their explanations. Learner familiarity and session mistakes remain separate filters.

## 5. Practice Progress

| Record | Fields and lifecycle |
| --- | --- |
| Practice session | ID and pinned article/revision/parse/plan/portion IDs, state (in progress, paused, completed, or abandoned), start and update time, optional terminal time, active elapsed milliseconds, and monotonically increasing saved version. |
| Resume checkpoint | Session ID, cursor address, direct-input matcher state where applicable, current attempt ordinal, accepted and explicitly skipped step IDs for that attempt, checkpoint time, and saved version. A cursor uses sentence ID and next input-step ID or an end marker. A matcher checkpoint stores the minimum versioned state needed to resume committed input. Restore live highlighting from the current attempt and its matcher state. Lifetime progress and prior attempts remain available for review. Transient IME composition and raw keystrokes stay outside the checkpoint. |
| Sentence progress | Session ID, sentence ID, highest attempt ordinal, latest cursor within the sentence when relevant, and a durable completion record once reached. Keep typed and explicitly skipped target counts. Retrying resets the active attempt cursor and preserves prior successful completion and accumulated mistake counts. |
| Mistake observation | Session ID, sentence and input-step anchors, optional token ID and stable study item ID, and error count. Upsert counts from committed batches. Word-level review uses a projection over these records. |
| Practice totals | Cumulative accepted and rejected input units and active elapsed time. Derive completed sentences and distinct typed targets from saved sentence progress. Keep explicitly skipped targets distinguishable. Display typing pace and accuracy as optional session indicators. |

A session completes when each required sentence in the session's selected portion has a completion record. Within a sentence, approved automatic and explicit skip actions count toward reaching the end and retain their own counts. Repeated attempts contribute to cumulative input and mistakes. Count completed sentences once. The plan defines the unit of input accounting. For direct input it is a normalized input symbol. For IME input it is a committed grapheme assessed by the plan. Accuracy is accepted units divided by accepted plus rejected units. Skip actions and provisional IME text are excluded. A display target counts as typed once all of its required steps are accepted. Character pace uses distinct typed non-whitespace graphemes per active minute. Word pace counts each lexical token once when all its required display targets have been typed. Automatic and explicitly skipped targets do not add typed coverage. A retry preserves already earned coverage without adding it twice. Pace is unavailable before one second of active time or until there is typed coverage in the selected unit. Accuracy is unavailable before the first assessed input. Pause time accounting on blur, suspension, and explicit pause. Resume from the latest durable checkpoint after restart. The draft pauses an unfinished run when the learner leaves the Study view through Back or navigation. Continue keeps the same session, pinned plan, and partial input. A user can choose a fresh session for the latest revision while the prior run retains its own anchors.

The draft checkpoint exposes `sessionId` for the current run. Reopening the same pinned selection, changing its reference language, or retrying a sentence keeps the ID. Restarting the whole passage creates a new ID, and a prior run with recorded input or skips keeps its ID in practice history. Editing an article gives the new revision a separate run, while the earlier revision retains its own cursor and input profile. The draft binding uses `sequence` as the saved version. A typing batch advances that version once and retains the separate accepted input and mistake counts for its assessed inputs. A committed IME grapheme contributes one accepted input even when adjacent committed graphemes combine into a single displayed grapheme. [Draft practice mutations](engine-protocol.md#draft-practice-mutations)

A named draft run binds its ID to the article revision's parse, the selected range, and the executable input plan. Two portions of the same parse can have distinct plans and sessions. The current run remains available by ID after switching references. Replacing it archives an unfinished run as abandoned or retains its completed status. The archived cursor and counts remain available by that run's ID for inspection. Review the archived text, completed-sentence count and mistake anchors from the same pinned run. Read-only review leaves the current practice run and its checkpoint intact.

### 5.1 Study Portions, Article Progress, and Pace

| Record | Fields and lifecycle |
| --- | --- |
| Daily study target | Learning language, quantity, unit (characters or words), and Boolean `preferOverTarget`. `true` prefers a stop at or above the quantity. `false` prefers a stop at or below it and is the default. Applies to future portion selection. |
| Reference language preferences | Ordered library shared across learning languages and an optional ordered selection per learning language. Resolve at most two distinct reference languages for study. The learning language itself is excluded. The first entry is the default for views that show one translation or explanation. |
| Portion proposal | Transient ID, article revision and parse, progress version, effective daily target, origin (`deterministic`, `recommended`, or `manual`), first and exclusive end sentence ordinals, resolved counts and time estimate. Manual proposals can include sentences already covered. |
| Study portion | Article revision and parse IDs, first sentence ordinal and exclusive end ordinal, derived body span, resolved character and word counts, and counting profile version. A one-portion article uses its full range. |
| Article progress | Article revision and parse IDs, covered sentence IDs or ranges, disposition (fully typed, visited with skips, automatic, or undetermined in older records), next unvisited sentence or end marker, and optional unfinished session ID. Store stable references separately from derived model output. |
| Pace observation | Study session and interval ID, language and input profile, completed content counts by unit, typed output counts, engaged milliseconds, skip and retry counts, timing policy version and observation time. Persist aggregate observations within a bounded history. |
| Pace estimate | Quantity, unit, duration range, profile version and basis (baseline or personal). A portion estimate uses the actual snapped range. |

A portion contains a nonempty contiguous range of whole sentences from one saved parse. In preview, source sentences and their translated rows share those same ordinals. Merge committed coverage through the owning session and apply the same anchors idempotently. Derive the next unvisited sentence from the coverage set, including any gaps before the finished range. Revisions and parses still referenced by progress or a checkpoint remain available for resume. Keep progress separate when the text changes. An explicit migration can reuse coverage only for exactly matched source spans and sentence boundaries. [Segmented study and time estimation](../subsystems/segmented-study-and-pace.md)

Count a covered sentence as fully typed after a committed completion in which at least one unit required input and every required unit was entered. A verified fully typed completion supersedes prior skips in work progress. Each attempt retains its own skipped anchors for review. A sentence with zero required units under the saved plan contributes automatic coverage.

## 6. Language Elements and Personal Study Records

These optional records support [grouped review and cross-article navigation](../subsystems/knowledge-graph-and-notes.md). Existing vocabulary and grammar cards map to language elements. Their span, evidence, and classification rules apply here.

| Record | Data and semantics |
| --- | --- |
| Language element | Study item ID, language, kind (lexical sense, named entity, fixed expression, or grammar construction), source entry identity, canonical label and meaning reference. Parts of speech carry a source tagset. Difficulty and usage are separate classifications. Keep verified and provisional identities distinct. |
| Form and reading | Element ID, form ID, surface, script, form kind (primary spelling, alternate spelling, or romanization), optional reading, and evidence. A romanized form may name its scheme. Link observed surfaces to this record only when the match is verified. A pronunciation can point to an available audio source or use TTS. |
| Typing representation | Form or occurrence ID, input profile and version, optional plan and step references, and accepted or representative sequences as labeled. The versioned input plan remains authoritative for input acceptance in a passage. |
| Observed element | Study item ID and occurrence anchor (article, revision, parse, sentence and spans), with optional matched form ID and contextual part of speech. Preserve exact surface text by span where the article is available. |
| Group membership | Element or occurrence ID, classification scheme, value, provenance and optional scope. Derive membership from classifications or verified contextual evidence. A member can belong to several independent groups. |
| Element relationship | Source and target IDs, relation type, optional qualifiers, and evidence. Use explicit categories such as synonym, near-synonym, antonym, word family, related construction, or named-entity relation. Normalize endpoint order for symmetric types. Directed types retain source and target roles. Forms belong to their element, and repeated occurrences link through their shared ID. |
| Saved item | Durable snapshot ID and target study item ID, display language, compact self-contained label, surface, reading, essential meaning or construction, optional input hint, source attribution and optional occurrence anchor. Resolve reconciled IDs for navigation and retain the original snapshot for offline review. |
| Favorite | Target saved item ID and creation time. Favorite membership is independent of familiarity and a note can keep the saved item alive. |
| Study note | Note ID, target saved item ID, optional occurrence anchor, learner-authored text, created and updated times, and edit version. The anchor points at the original revision. When unavailable, keep the note and saved item readable. |

An article or library graph is a view over observed elements, group memberships and typed relationships. Group membership does not create lexical relationships. The same element can appear in multiple articles by identity without storing pairwise article edges. Reconciliation uses an explicit supported mapping from an old key to a canonical key. Ambiguous records remain separate and a mapping never reassigns an occurrence to a different source span.
