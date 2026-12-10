# Limited contextual language quality check on Linux

December 9, 2026. Four newly written source sentences exercise a Korean grammar overlap, Japanese loanword and verb senses, and an English negative grammar control. The expected meanings were written independently of model output and checked against the local named catalog/dictionary entries. A single evaluator reviewed the model outputs against these expectations. This diagnostic subset uses the criteria in [design section 6](../design/subsystems/local-analysis.md#6-runtime-evaluation-and-acceptance). Existing checks already cover the Korean r31 overlap `인정하고 싶지 않았다`, scripted English `Call`, and the earlier r9 Qwen2.5 comparison. This pass uses four different inputs.

## Source judgments and engine results

| Imported exact sentence | Independently annotated result | Engine without a model, starter and expanded r31 |
| --- | --- | --- |
| `미나는 그 책을 사고 싶지 않았다.` | Mina did not want to buy that book. `-고 싶다` applies to the desired action, and `-지 않다` negates the desire in plain past. KRDict constructions 75269/72587 and purchase sense `49419:1`. The sentence leaves the eventual purchase open. | Correct sourced grammar at `[6,9]` = `사고 싶지` and `[8,11]` = `싶지 않았다`, sharing unit 8. Both are identified as Edition 3 catalog and Edition 2 Foundations curriculum entries. The word card offers only the wrong noun `사고` (accident/trouble in starter, with thought/contemplation added in expanded). |
| `パンを食べた。` | Someone ate bread. `パン` here is JMdict `1103090:1` and the plain past applies to eating. No subject is expressed. | The sourced past card covers `[2,4]` = `食べた`. The appropriate bread sense appears at `[0,1]` among six visible possibilities. |
| `電話を切った。` | Someone hung up. The lemma `切る` in this use is JMdict `1384830:4`, meaning end the call. The plain past applies to `切った`. | The sourced past card covers `[2,4]` = `切った`. The expected telephone sense is present in both dictionary packs but absent from the six exposed senses for `切っ` at `[2,3]`. The prompt includes no sense of `切っ`. |
| `Mina booked a room.` | Mina reserved a room, with no listed grammar construction in these packs. ECDICT `book:2` is the reservation verb. Mina is a named entity and no room type is inferred. | The grammar list is empty. Starter has no `booked` card. Expanded offers the unrelated adjective `booked:1` and omits the verb `book:2`, which both dictionaries contain under `book`. |

The exact source and token display text agree on all four imports. The base engine yields 4/4 expected catalog constructions with valid spans and sources in both pack sizes, zero extra grammar cards, and exposes the correct sense for 1/4 reviewed vocabulary targets. The base vocabulary score counts available options. The model score counts committed contextual sense selections. Exact anchors and curriculum sources were read from the daemon. Frontend interactions and review filters remain separate acceptance checks.

## Actual model requests

The standard NDJSON `contextualSentenceCards` operation sent the same candidate lists to all three installed models. Prompt candidate recall was 4/4 grammar and 1/4 vocabulary for each model. All 24 candidate spans per model selected the exact source substring, including the two Korean constructions. Recall denominators count the four reviewed vocabulary targets and four expected grammar matches. Raw completions, model prompt, runner arguments, timing, peak runner RSS, accepted cards and reopened rows are retained alongside this report.

| Runtime | Real completion and overlay behavior | Interpretation |
| --- | --- | --- |
| Qwen2.5 0.5B Instruct Q4_K_M | Four requests became `ready` in 2.73–6.60 s. The runner returned `{"cards":[]}` four times, accepted overlay count 0. All four cached empty results survived restart. | Gold contextual overlay coverage 0/8. Precision, span validity of accepted overlays and explanation quality are undefined with zero accepted overlays. The base cards remained available. |
| Qwen2.5 1.5B Instruct Q4_K_M | Four requests became `ready` in 3.94–11.34 s. The runner returned `{"cards":[]}` four times, accepted overlay count 0. All four cached empty results survived restart. | Gold contextual overlay coverage 0/8. Precision, span validity of accepted overlays and explanation quality are undefined with zero accepted overlays. The base cards remained available. |
| Qwen3 4B Instruct 2507 Q4_K_M | Four requests became `ready` in 14.84–33.41 s with 6 actual accepted overlays, 5 on the reviewed target list. All 6 preserved the prompt candidate's identity and exact source span. All four results survived restart. | 3/6 faithfully stated a meaning or grammatical function. Two were partial or malformed. One gave the wrong register. Only two notes added clear context beyond a generic definition. |

For the 4B model, the desire note “'사고 싶지' expresses desire to do something” omits buying and leaves the negation unexplained. The companion note “'싶지 않았다' negates the desire politely” recognizes negation but mislabels the plain past register and omits past tense. The past note on `食べた` ends with an unfinished parenthesis, while the bread overlay chooses `1103090:1` and correctly ties it to eating. The note on `切った` is grammatically correct but reads as a generic restatement and the intended hang-up sense is still absent from retrieval. In English, the `a:1` note correctly identifies `a` as the determiner of one room, a useful incidental overlay outside the reviewed vocabulary targets. The grammar list for the English control remains empty in all three model runs.

Single-run maximum runner RSS was about 628, 1840, and 4357 MiB respectively. The first two processes shared the host during part of the run. The timings are diagnostics from this host, Device and release threshold measurements remain open.

## Reproducible product gaps

1. Korean lexical lookup loses the verb under a common connective. With both r31 pack sizes, importing `미나는 그 책을 사고 싶지 않았다.` returns only noun senses for `사고` despite the existing rule identifying `사고` as the verb attached to `-고 싶다`. The dictionary does contain the verb sense under `사다`. `WordLookup::senses` falls through to surface lookup for Korean (`app/src-tauri/src/review.rs:342–355` in `bec5bf1`). This reproduces in the no-provider run before inference and remains after all model runs. A useful paired regression keeps ordinary noun `사고` in `교통 사고가 있었다.` while resolving the purchase verb in this sentence.
2. Japanese sense ranking drops a common interpretation before inference. For `電話を切った。`, the first six same-ranked verb senses returned for `切っ` have IDs `:1`, `:10`, `:11`, `:12`, `:13`, `:14`. The tied `ORDER BY sense.rank, sense.entry` and first-six selection place `:4` outside this set, even though JMdict has the correct sense. The whole six-entry word group also fails to fit the remaining contextual prompt budget after the past grammar and earlier words. Both pack sizes produce the same base gap, and the starter prompt lacks any `切っ` candidate. See `app/src-tauri/src/review.rs:193,588` and `app/src-tauri/src/contextual_cards.rs:465–490,562–579` in `bec5bf1`.
3. English lookup of `booked` misses the attested reservation verb. Starter has zero exact lookup rows for `booked`. Expanded returns the adjective only. Both contain `book:2` under `book`. This is observable with no provider and distinct from the model correctly explaining a different word in the sentence.

## Korean connective follow-up in the draft

The engine now applies the installed catalog’s exact `-고 싶다` boundary rule when choosing the initial verb’s dictionary form. On starter r31 with English references, the regression verifies `사고` against published purchase sense `49419:1` and `먹고` against eat sense `58272:1`. The standalone accident noun `66370:1` remains available in its noun context. Study, contextual cards, passage review and saved source links share the indexed resolution.

The same test reopens an earlier pinned article revision after editing and checks unchanged units, input keys and source anchors. It also rebuilds a stale Korean word occurrence index on the ordinary Studied Articles route. The model cache key already includes the ordered evidence candidates, so a previously cached overlay with different candidates uses a separate key.

From `app/src-tauri`, point the fixture at the compiled r31 starter and run the focused test.

```sh
TYPOLOGUE_KOREAN_EXPRESSIONS_TEST_PACK=/absolute/path/to/starter-r31 \
  cargo test --lib korean_desire_resolves_a_surface_collision_without_changing_the_source -- --ignored
```

## Japanese sense ordering and candidate budget follow-up

The draft orders tied JMdict reading results by the publisher’s sense ordinal, placing `1384830:4` before the later senses for `切っ`. The r31 regression verifies the top six sense identities and resolves a prior exact link to `:10` against the same unit and typing keys. Japanese word occurrence pages rebuild against the current order.

The prompt reserves its existing limits for evidenced grammar and content words before adding Japanese particles and auxiliaries. On the same `電話を切った。` fixture, the real Qwen3 request contained nine candidates, including the published past construction, the two telephone noun senses and all six verb senses. Its candidate list includes the attested telephone sense at `[2,3]`. The concurrent 4B run hit the 60-second inference timeout after recording the new candidate list. Semantic output acceptance remains open.

From `app/src-tauri`, set the fixture path and run the focused regression.

```sh
TYPOLOGUE_IPADIC_TEST_PACK=/absolute/path/to/starter-r31 \
  cargo test --lib japanese_publisher_sense_order_preserves_earlier_exact_links -- --ignored
```

## English inflection follow-up with r32

Both r32 editions use the normal dictionary compiler and retain the exact verified r31 media, curriculum and all other non-dictionary payloads. The starter and expanded archives passed all 661 and 662 payload checks, respectively. A SQLite plan confirms that the search for `booked` uses the existing `senses_lookup` index. The starter returns reservation sense `book:2`. The expanded pack also returns the exact adjective `booked:1`. The associated noun sense `book:1` stays outside the inflection match.

Both compiled frontends used the draft daemon with r32 and passed the English dictionary smoke at both widths. The check found the publisher’s `book:2` for `booked` and `go:1` for `went` in Study, contextual word cards and filtered review. `booked` uses the published CMUdict sequence `B UH1 K T` and retains `book` as the linked dictionary form. The broader review and Favorites checks kept exact source and exam evidence.

The two r32 editions and post-RC3 engine expose all four reviewed vocabulary targets, plus the four expected grammar structures, in the base run. In the offline Qwen2.5 0.5B rerun, all four expected vocabulary senses and four grammar matches reached the model. All four requests became ready in 3.69–15.18 seconds and reopened from cache, with zero generated overlays. Explanation quality and evaluation on the minimum devices remain open.

Both actual RC3 Linux installers selected the standalone r32 starter archive in GTK. After restart the active revision was 32 and the imported booking sentence returned ECDICT `book:2`. Selecting the bundled r31, restarting and removing the inactive r32 release preserved the original typing checkpoint. Both app hashes matched the Debian archives and the selected pack copy matched the published r32 archive. The two native reports, screenshots and real-picker harness are retained under `app/.artifacts/pack-archives/r32/native-rc3/`.

## Bounded contextual notes and expanded evaluation

The post-r32 engine gave the 4B model all four initially reviewed word senses. An actual offline run selected the JMdict telephone sense and ECDICT reservation sense. A subsequent six-case evaluation used independently written expectations before generation. On the previous 40-character decoder, the base engine found 8 of 8 target grammar matches and 7 of 10 target word senses. The prompts carried 8 grammar matches and 3 word senses. All 31 candidate spans matched the source. Qwen2.5 0.5B produced empty overlays. Qwen3 4B published 10 overlays with valid identities and spans. Review rated four faithful, four incomplete or partly accurate and two substantively wrong. All twelve results reopened from cache. [Six additional gold inputs](contextual-r32-expansion.json)

The draft decoder binds each allowed ID to its exact source span. It allocates up to 96 characters to grammar notes and 40 to word notes. A real 4B run with the wider grammar limit produced a complete explanation of the Korean negation. It also produced a second truncated Korean note and two mixed-script English grammar notes. Final validation replayed the captured model replies through the ordinary offline engine. It withheld the truncated and unsupported mixed-script notes, retained the attested Korean negation note, and kept valid word sense selections when it discarded a note. All four replayed results reopened from cache. Language, attribution and register need wider independent evaluation.

The four contextual Rust regressions passed, including exact source spans, cached pronoun handling, separate limits, note filtering and preservation of the dictionary sense. The raw runs, frozen inputs and replay evidence are retained in `app/.artifacts/contextual-gold-r32-20261209/`.

## Distributing Japanese predicate candidates within the same budget

The draft considers evidence-backed Japanese predicates before other content word groups. It adds one sense per group at each pass and considers particles and auxiliaries after the content words. The prompt keeps the same 12-candidate and 1,680-byte limits.

The offline prompt capture replayed the six additional gold cases with a deterministic empty response, which isolates retrieval. All eight grammar targets remained available and word candidate recall rose from 3 to 6 of 10. It restored the published senses for reading, opening and saying in the two Japanese sentences. The desired benefactive sense remains outside the budget in its longer case. The original four-case run still exposed all four word targets, including the Japanese telephone sense. The new capture checks candidate coverage. Model selection quality remains open.

A later draft uses the published `-てくれる` match to prioritize the original JMdict favor sense `1269130:3` for the construction’s final verb. It retains the ordinary senses in the dictionary response. The exact offline prompt capture now contains both Japanese target senses in the benefactive sentence and both predicates in the quoted request. Together with the Korean negative lookup below, it retains 8 of 10 word targets and all eight grammar targets in the six-case set. The original four-case set still exposes all four word senses. These captures used a deterministic empty model reply to measure retrieval.

## Korean connective lookup for negative predicates

The draft extends the exact published construction path to `-지 않다`, `-지 못하다` and `-지 말다`. An anchored predicate first keeps any publisher-attested compatible surface row. When that lookup has no compatible predicate, the engine can resolve the indexed regular stem. Starter and expanded r32 both resolve the purchase, eating and going verbs and the reviewed adjective cases. They preserve the published surface reading `익찌` for `읽지` and keep the ordinary noun sense for unanchored noun uses. Expanded ranks the beginner eating sense first in the inferred lookup and retains the advanced homograph. An ambiguous honorific case remains on its exact-surface path.

Both r32 runs preserved the pinned units, typing keys and old saved source links. The Korean word occurrence index rebuilt under its updated format. The existing r31 desire and grammar regressions also passed. The separate object-particle follow-up below uses the publisher’s nominal attachment and syllable-final rules. From `app/src-tauri`, point to each compiled r32 edition and run the focused test.

```sh
TYPOLOGUE_KOREAN_EXPRESSIONS_TEST_PACK=/absolute/path/to/starter-r32 \
  cargo test --lib korean_ji_predicates_keep_indexed_surface_readings_and_source_anchors -- --ignored
```

## Korean object particles and original source units

With a complete surface match, the draft keeps the publisher’s existing sense and reading. When the exact Korean lookup is empty, it checks the publisher’s `을` or `를` rule against the preceding Hangul syllable and searches the indexed nominal headword. On starter r32 it finds apple sense `66371:1` in `사과를`. Expanded r32 also retains the attested apology sense `15830:1`. The test keeps `겉을` with the publisher’s surface pronunciation, keeps the complete word `겨를`, and rejects deliberately mismatched particle forms. [KRDict 을](https://krdict.korean.go.kr/eng/dicSearch/SearchView?ParaWordNo=86355&nation=eng) · [KRDict 를](https://krdict.korean.go.kr/eng/dicSearch/SearchView?ParaWordNo=85764&nation=eng)

Both pack editions passed the coda-aware lookup through Study, contextual cards, review and saved sources. The source anchor and typing keys still cover the full observed unit. An echo speech provider confirmed that playback receives the complete original source spelling after saving. A focused check also rebuilt the older derived Korean word index. Eight tests passed, including earlier predication and occurrence cleanup cases.

```sh
TYPOLOGUE_KOREAN_EXPRESSIONS_TEST_PACK=/absolute/path/to/starter-r32 \
  cargo test --lib korean_object_particles_keep_exact_senses_and_original_source_units -- --ignored
```

## Keeping anchored Korean predicates in the prompt

The draft now gives an attested Korean predicate a place in the same bounded candidate allocation as Japanese content words. In the prohibition case, the earlier model input omitted all senses of the correctly resolved verb because its alternative-sense group could not fit. The candidate pass now offers the verified initial sense before trying alternatives. The separate object-particle fallback supplies the nominal headword in the inability case.

On starter r33, the deterministic offline prompt capture supplied 10 of 10 reviewed word sources and 8 of 8 reviewed grammar matches in the additional six cases. The original four cases kept all four reviewed word sources and grammar matches. Every prompt stayed within 12 candidates and 1,680 encoded bytes. This verifies the inputs offered to the model.

### Actual r33 model results and whitespace at the note limit

A fresh offline Qwen3 4B Instruct 2507 run supplied all eight grammar targets and ten word targets across the six expanded cases. All 40 offered spans matched the source units. The six requests completed in 24.06–50.35 seconds and reopened from cache. Twelve generated overlays yielded seven displayed notes or selections with valid spans. Five matched the exact gold source and span. One additional overlay explained the past auxiliary as a main verb. The other selected ECDICT’s noun `call:1` in a negated verb position where `call:2` was already available.

The Korean verb selection was correct, while its explanation ended with a dangling article. The raw text exhausted 40 characters and ended with a space. Earlier validation trimmed it before checking the limit. The new validation checks the original length first and also recognizes the observed clipped ending in a previously trimmed English cache entry. Replaying all six recorded replies preserved valid selections and removed that incomplete note. All six replayed results reopened identically. Five focused tests passed. Wider independent semantic evaluation and device measurements remain open.

### Attested English verb senses after `do not`

The draft offers the published verb senses after the adjacent English auxiliary and negator when that word has a source-tagged verb sense. The rule uses the same part-of-speech tags as vocabulary review. The base word card still exposes the complete dictionary list. A focused fixture checks both publisher verb forms, an unchanged noun context, and a pack with no attested verb for the occurrence.

With the same r33 starter and Qwen3 4B, the specific telephone fixture offered ECDICT `call:2` and `call:3` for the negated verb, keeping `call:1` in the base card. The model selected `call:2`, described `did` as the past auxiliary in its note, and reopened the same result. The targeted 18.67-second run isolates this fixture. Wider construction, sense and explanation acceptance remains open.

## Independent five-case RC6 diagnostic

The exact RC6 Web archive daemon and starter r33 used five previously untested Japanese, Korean and English sentences with expectations frozen before the queries. Qwen3 4B received 3 of 3 intended grammar candidates and 3 of 5 intended word senses. All 34 offered spans matched their source units. The four published overlays had exact spans. One matched an intended grammar target and none matched the preselected vocabulary targets. Four ready results reopened identically without another model call. The conflicting English `May` response failed validation and reopened with the base evidence available. The five CPU runs took 23.36 to 42.89 seconds each and peaked at approximately 4.25 GiB RSS. The raw sources, frozen gold cases, model traces and semantic review are in `app/.artifacts/contextual-independent-r33-20261209/`.

## Korean prospective predicates

The RC6 engine matched `찾을 수 없었다` but did not offer the installed KRDict sense `57320:1` for `찾을`. The draft resolves regular stems only inside the published ability and inability constructions. Given a registered verb sense at the exact surface it keeps that evidence. Otherwise it checks the regular coda form and the candidate dictionary forms for contracted ㄹ. Both r33 editions now expose `찾다`, `읽다`, `가다`, and both possible stems `사다` and `살다`. The unanchored noun `살` still resolves directly. The test compared the entire source units, grammar spans, typing keys and saved records after restart. The older connective checks passed on both editions too. Unresolved irregular stems still use the ordinary surface path. [KRDict ability entry](https://krdict.korean.go.kr/eng/dicSearch/SearchView?ParaWordNo=68797&nation=eng) · [KRDict inability entry](https://krdict.korean.go.kr/kor/dicSearch/SearchView?ParaWordNo=89917)

The Korean derived word occurrence format advances. The affected contextual results use a key containing their exact ordered candidates. A controlled replay ran RC6 and the corrected daemon on the same SQLite profile. The corrected build never applied the earlier numeric candidate IDs to the changed evidence. It reused the unrelated cached control, stored a new validated selection and reopened both results without an extra runner call. The Korean evidence and provider fixture are in `app/.artifacts/korean-prospective-r33-20261209/`.

Qwen3 4B reran the frozen `찾을` case using both real r33 editions and the draft debug build carrying the production correction. Each run selected KRDict `57320:1` for the exact original unit and preserved its prior plan and the inability grammar anchor. The generated notes were withheld by the note checks. Each ready result reopened identically after one invocation. The runner took 26.81 seconds with starter and 27.74 seconds with expanded. The debug snapshot records its embedded precommit revision and dirty marker in `app/.artifacts/korean-prospective-r33-20261209/actual-qwen3/`.

## Attested English permission auxiliary

The exact RC6 model reply offered two dictionary IDs for the same `May` occurrence. The draft recognizes the sentence-initial `May I …?` shape and filters that model candidate group to the ECDICT auxiliary if one is attested. The underlying dictionary card still holds both senses. The rule keeps the normal candidates for the month, punctuation that interrupts the question, and packs without an attested auxiliary tag. The narrowed prompt has a separate cache key.

On the original starter r33 fixture, the draft debug daemon gave genuine Qwen3 4B only `ecdict:may:2` for the `May` span. In 17.583 seconds it chose that exact ID and produced a correct explanation of the permission request. The original source, input plan ID and base senses matched the RC6 run. The completed result reopened unchanged without calling the runner. The exact original and corrected responses, metadata, and reproducer are in `app/.artifacts/english-modal-r33-20261209/`. The model validation still requires unique word targets and exact source spans.

## Published Japanese lock sense

RC6's six-sense English lookup omitted JMdict `1207610:10` for `かけ` in `ミナはドアに鍵をかけた。`. The draft recognizes the directly adjoining noun and object particle with pinned Japanese readings and part-of-speech data. In the verified source editions it puts the attested lock sense first, retains the ordinary rows and uses the updated ordered evidence for the model cache. Only the tested editions that bind this identifier to the lock sense receive this priority. [JMdict-linked expression](https://www.japandict.com/%E9%8D%B5%E3%82%92%E6%8E%9B%E3%81%91%E3%82%8B)

Starter and expanded r33 returned `1207610:10` first with JMdict English and Tomoshi Simplified Chinese for the kana verb, written-kanji verb and kana noun fixtures. The preceding ordinary entries stayed in their original order. The wall-and-picture, earlier-key-with-a-different-object and non-object-particle controls kept their exact lists. Both editions kept the original units, `kake` keys, source anchors and reopened dictionary lists. The direct comparison and replay are in `app/.artifacts/japanese-lock-r33-20261209/`.

The frozen sentence reached the genuine Qwen3 4B model with `1207610:10` first for the `かけ` unit at `[6,7)` in both editions. The completed Starter run used four threads and took 33.80 seconds after two attempts with two threads hit the 60-second limit. Expanded completed with two threads in 49.93 seconds. Both replies published a supported past-tense note and abstained from word selection. Each ready result reopened exactly and made no additional call. The debug build identity, controlled thread choices, exact original plan and raw attempts are in `app/.artifacts/japanese-lock-r33-20261209/actual-qwen3/`.

## English do not and source-attested auxiliaries

The frozen RC6 pump sentence includes the published intransitive `work:2`. Its model result gave a partly misleading explanation of `did` using the dictionary's main-verb `do:1` row. The post-RC7 draft recognizes the exact preceding `do`, `does`, or `did` and `not` when the following word has an attested ECDICT verb sense. It prioritizes that predicate in the prompt and only offers an auxiliary for the preceding occurrence if its dictionary row is tagged as such. Ordinary lookups continue to return the base senses. The narrowed ordered evidence uses a separate cache key.

The actual starter r33 Qwen3 4B rerun chose `work:2` on units `[8,9)` and described the pump's operation. It did not publish a contextual `do` sense. The source, input-plan ID, and full base cards matched RC6. The ready result took 46.563 seconds with concurrent build work on the host and reopened exactly without another inference call. The engine was a draft debug build carrying the post-RC7 code. Metadata, raw model output and the reproducer are in `app/.artifacts/english-negative-auxiliary-r33-20261209/`.

## One contextual sense per word occurrence

The original grammar accepted the actual RC6 `May` reply containing two candidate IDs for the same word occurrence. The validator correctly rejected that response. The post-RC7 decoder permits one sense for a word occurrence and excludes repeated IDs. It still allows two distinct overlapping grammar constructions, a grammar card with a word card, two different word occurrences, an individual card, and an empty result. The structural check used an independent llama.cpp grammar parser with the exact generated grammars from the five frozen cases. It accepted 150 compatible ordered pairs, rejected 60 incompatible pairs, and rejected all 34 duplicate IDs and 34 wrong spans while accepting every single candidate.

The Linux debug daemon reran all five original cases with genuine starter r33, local Qwen3 4B and four CPU threads. Each completed in 19.69 to 34.88 seconds and reopened exactly after one call. The original plans and typing keys matched the frozen corpus. The model received 3 of 3 expected grammar targets and 5 of 5 expected word targets. All 34 offered and eight generated spans matched the pinned original units. Three expected word selections and one expected grammar note published. The Japanese directions case retained base cards without publishing an overlay. The lock case published the past-tense note without choosing the lock sense. The Korean case selected `57320:1` and withheld the unfinished explanation. The copied frozen corpus, raw results, cache proof and grammar check are retained in `app/.artifacts/contextual-one-sense-r33-20261209/`.

The exact RC8 Web archive repeated the structural counts, completed the five cases at four threads in approximately 20 to 33 seconds, and reopened without additional model calls. The same four marked targets published. Two Japanese cases in the separate two-thread run timed out at about 60 seconds. Their base cards remained readable. The exact archive scoring, input provenance and timing logs are in `app/.artifacts/candidates/0.1.5-rc.8/linux/`. [RC8 package verification](draft-linux/README.md#stabilization-candidate-015-rc8)

## Published Japanese directions sense

The RC8 Web archive put the hearing sense first at `聞か` in the frozen `ミナは駅で道を聞かなかった。` case, even though the asking sense was present. The post-RC9 draft prioritizes the published sense `1591110:3` for the directly adjoining `道` or `みち`, the object particle `を`, and a verb with the correct reading. JMdict 2026-11-30 and Tomoshi export 2026-11-15 identify the asking sense in the corresponding lookup tracks. Distributed Tatoeba Japanese records 118679, 78118 and 10849797 pair this construction with asking for directions in English records 284984, 325600 and 12751669, respectively. The ordinary senses remain available. The change rebuilds derived Japanese occurrences and uses ordered evidence for the affected inference cache.

Both genuine r34 editions returned the preferred entry first in both reference tracks for the negative, affirmative, and all-kana fixtures. Hearing a sound, hearing a story on the road, and a verb without the direction object kept the exact RC8 lists. Input plans, keys, provenance and addresses stayed exact, and every lookup reopened as saved. Both genuine r33 editions repeated the earlier lock and non-lock controls. The opt-in Rust check `japanese_directions_prioritize_the_attested_sense` uses `TYPOLOGUE_IPADIC_TEST_PACK` to run against either r34 edition.

With genuine starter r34 and four CPU threads, the post-RC9 debug daemon offered both gold targets to Qwen3 4B and placed the asking sense first on the original verb occurrence. The model attempted a mixed-script English topic-particle note, which was withheld. Neither gold target received a model overlay. The result completed in 38.56 seconds and reopened identically after one invocation. The source comparison, frozen expectation, prompt, raw response, and restart proof are in `app/.artifacts/japanese-directions-r34-20261209/`.

## Authored grammar in VOA Lesson 6

The exact RC9 browser daemon used genuine starter r35 and ran the real Qwen3 4B provider on the four authored grammar occurrences. All four base notes and source spans were available immediately. Each model prompt contained dictionary senses and omitted its authored construction, so none received a contextual grammar overlay. The four ready results reopened from cache. The complete 49-sentence lesson reached the whole-article planner's 48-sentence limit and returned an unavailable generated overview without invoking the runner. The pack's authored overview remains available.

The post-RC10 draft adds the `editorial` grammar item as a candidate using its existing form, source, localized explanation, and pinned unit span. On the same profile, the corrected controlled replay reopened the untouched preceding sentence from RC9 without inference. For the four affected sentences it regenerated exactly four replies, published every supported anchored grammar note, and read them again through Grammar Review and after a process restart. The plans, checkpoints, base grammar explanations, and source addresses remained exact. The first control run updated the fixture model timestamp and invalidated the unrelated cache too. Repeating with the same model file timestamp confirmed reuse. All five focused contextual Rust tests passed. Raw evidence is in `app/.artifacts/voa-lesson-6-20261210/qwen3/`.

Genuine Qwen3 4B selected all four offered grammar candidates and kept the exact spans of the place question, `across from`, `next to` and `behind`. The four results reopened after four invocations. Each note described the grammatical role in general terms. The explanations gave little detail about the specific rooms or action in this dialogue. A private prompt comparison asked for that detail and returned comparable generic notes. The draft keeps the committed prompt. Both runs retain their exact source, raw replies and successful cache checks. The source suite passed 24 Node and 252 Rust tests, with 25 opt-in cases skipped, plus formatting, TypeScript and Flutter analysis.

## Reproduce

Source is the daemon in the RC2 Linux Web browser archive at `bec5bf1e115522a1ad94f9ce31316bea281f94f7`. Runtime is Debian 13 x86-64 on Intel i5-12500H with the cached AVX2 llama.cpp `1.1.1-dev` companion from `1579b02`, two CPU threads, zero GPU layers, temperature zero, 1,024 context and 128 prediction tokens. Real model runs used r31 starter. The no-provider comparison also used r31 expanded. Hashes identify the exact binary, both pack manifests, runner and three model files. The launcher blocks external networking with `unshare -Urn` and allocates a clean temporary profile per configuration. Provider outputs pass through the capture wrapper byte-for-byte. Reopen checks read the previously committed ready row without a generation request.

```sh
bash app/.artifacts/contextual-gold-rc2-20261209/reproduce.sh "$(pwd)"
```

Run the command from the repository root. The preserved local evidence directory holds raw inputs, replies, runner metrics and hashes. Each run allocates a fresh profile. [Gold inputs](contextual-linux-gold.json)
