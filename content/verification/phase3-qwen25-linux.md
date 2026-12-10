# Phase 3 Qwen2.5 comparison on Linux

On these fixtures, Qwen2.5 1.5B preserved the English speaker’s name and the Korean destination in standalone translations and added two sourced grammar notes and two suitable dictionary selections. Qwen2.5 0.5B returned empty overlays for both sentences and lost the Korean movement. Both tiers changed source meaning in summaries. These are manual judgments of the installed app’s outputs. [Runtime evaluation design](../design/subsystems/local-analysis.md#6-runtime-evaluation-and-acceptance)

## Setup

The December 7, 2026 run used Debian 13 x86-64 on an Intel Core i5-12500H, the Typologue daemon at `694cf0c`, starter pack `typologue-starter` revision 9, and the same llama.cpp AVX2 companion for both tiers. The runner reported `1.1.1-dev` at `1579b02`. The app launched a fresh runner process for each job with two CPU threads, zero GPU layers, temperature zero, a 1,024-token context, a 128-token output limit and the engine’s task grammar. The models were the locally installed Qwen2.5 Instruct GGUFs with Q4_K_M quantization. The run made no network requests. [Daemon protocol](../design/architecture/engine-protocol.md#11-draft-daemon-process-binding)

| Artifact | File size, bytes | SHA-256 |
| --- | ---: | --- |
| Qwen2.5 0.5B Instruct | 491,400,032 | `74a4da8c9fdbcd15bd1f6d01d621410d31c6fc00986f5eb687824e7b93d7a9db` |
| Qwen2.5 1.5B Instruct | 1,117,320,736 | `6a1a2eb6d15622bf3c96857206351ba97e1af16c30d7a74ee38970e434e9407e` |
| llama.cpp AVX2 companion | 15,129,056 | `161f5085c09c730ee3357fdb4325462975c46d482d0c30e256b5de1572af5119` |

The harness imported the exact excerpts below into a fresh temporary profile for each tier and verified the resulting sentence text through `open`. All requests addressed revision 1. Importing the text kept the packaged translations available for comparison without letting them satisfy the model request. A separate run without a provider returned `unavailable` for each imported sentence translation. [Draft language packs](../design/architecture/runtime-and-language-packs.md)

| Fixture and track | Pinned excerpt | Evidence checked |
| --- | --- | --- |
| Natsume Sōseki, *I Am a Cat*, `soseki-cat-opening`, `ja-en` | 吾輩は猫である。名前はまだ無い。 | The narrator is a cat and has no name yet. The catalog identifies である as the plain formal copula. JMdict lists both singular and plural first-person senses of 吾輩 and multiple senses for 猫. |
| VOA Learning English, `voa-welcome`, `en-zh-CN` | I am Pete. Nice to meet you. | The speaker identifies himself as Pete and greets the listener. The packaged Chinese translation of the first line is 我是皮特。 |
| Typologue’s authored dialogue, `korean-library-dialogue`, `ko-en` | 어디에 가세요? 도서관에 갑니다. 저도 같이 가요. | The middle line answers a destination question. The packaged translation is “I’m going to the library.” The catalog identifies the formal polite declarative ending on 갑니다 and KRDict supplies a motion sense. |

The harness launched `typologue-daemon --pack <revision-9-pack> --data-dir <temporary-profile>` with `TYPOLOGUE_LLAMA_COMPLETION`, `TYPOLOGUE_MODEL` and `TYPOLOGUE_INFERENCE_THREADS=2`. It sent ordinary version-1 NDJSON requests over stdin and read results from stdout. It ran `overviewAnalysis` serially for Japanese with English and for English with Simplified Chinese. It ran `sentenceTranslations` on Japanese index 1, English index 0 and Korean index 1 within the imported selections. It ran `contextualSentenceCards` for Japanese index 0 and Korean index 1, first read-only and then scheduled without lookahead. Requests polled approximately every 80 ms. A wrapper recorded runner stdout and measured runner peak RSS with GNU `time`, then forwarded output unchanged to the application. [Sentence translation and card bindings](../design/architecture/engine-protocol.md#5-local-model-input-and-output-contracts)

## Output review

### Summaries and their translations

| Request | Qwen2.5 0.5B | Qwen2.5 1.5B |
| --- | --- | --- |
| Japanese overview and English summary translation | Stored `[{'line': 1, 'text': '吾輩は猫である。` with evidence `[1]`. The JSON-like text fragment omits the name detail. The English “I am a cat.” preserves only the fact that survived generation. | Stored `吾輩はまだ名前を知らない猫である。` with evidence `[1,2]`. The cat does not know a name yet in this rendering, which differs from having no name. “I am still a cat without a name.” restores the absence of a name but adds temporal emphasis on being a cat and changes the generated Japanese claim. |
| English overview and Simplified Chinese summary translation | Stored “Pete met you.” with evidence `[1]`, converting a self-introduction into a report of a meeting and omitting the greeting. The translation runner returned “Pete met you.” in English. The app rejected it and retained the English summary. | Stored “Pete, nice to meet you.” with evidence `[1,2]`. This makes Pete the addressee and loses his self-identification. “彼得，很高兴见到你。” follows that incorrect English summary. |

The benchmark’s `ready` status checked output structure, language and evidence bounds. The Japanese 0.5B result passed those checks with a copied serialization fragment. The 1.5B results had valid evidence indexes despite changing the source meaning. [Overview validation](../design/architecture/runtime-and-language-packs.md#runtime-overview-for-short-lessons)

### Standalone sentence translations

| Source and expected meaning | Qwen2.5 0.5B | Qwen2.5 1.5B |
| --- | --- | --- |
| 名前はまだ無い。 The narrator has no name yet. | “Name is yet to be found.” It preserves temporal negation but introduces a search for an existing name. | “My name is still not known.” It preserves first person and temporal negation but implies an existing, unknown name. |
| I am Pete. The speaker identifies himself. | The runner returned “I am Pete.” in English. The app rejected it and exposed no Chinese text. | “我是彼得。” It preserves the name and first-person identity. 彼得 is an acceptable rendering of the name written as 皮特 in the packaged translation. |
| 도서관에 갑니다. The speaker is going to the library. | “I am at the library.” It preserves the place and replaces directional motion with presence. | “I am going to the library.” It preserves the motion and destination. |

### Contextual grammar and word selections

| Sentence | Qwen2.5 0.5B | Qwen2.5 1.5B |
| --- | --- | --- |
| 吾輩は猫である。 | The app stored `{"cards":[]}`. The base catalog still showed である at `[3,6]` and the underlying dictionary senses remained available. | At `[3,6]`, the grammar note was “である is a copula, used to express an 'is'”. It identifies the construction correctly, with less detail than the base explanation about formal written register. At `[0,1]`, the model selected JMdict `1606640:1`, the context-appropriate first-person singular sense of 吾輩. It offered no contextual selection for 猫. |
| 도서관에 갑니다. | The app stored `{"cards":[]}`. The base catalog still showed the formal polite ending at `[2,3]` and the underlying KRDict senses remained available. | At `[2,3]`, the note “This ending makes a formal polite state” is incomplete and adds little to the original explanation. At the same span, KRDict `27500:1` is the correct general motion sense of 갑니다. The model’s raw note cited a vehicle-specific sense that disagreed with its selected ID. The engine discarded the word note and returned the chosen dictionary entry. |

All displayed suggestions retained the original catalog or dictionary entry identity and exact half-open unit spans. The app retained the base cards when it accepted empty overlays. Candidate recall, broader construction inventories, and catalog misses remain part of the wider evaluation. [Contextual card binding](../design/architecture/engine-protocol.md#51-draft-contextual-card-binding)

## Elapsed time and resident memory

Each range contains two clean-profile observations. Model order was 0.5B then 1.5B in the first pass and reversed in the repeat. Every uncached request initially returned `pending`. Time starts at the request and ends at the first poll with a terminal state. It includes the runner launch and the poll interval. The operating system’s file cache was left in its normal state. The repeat produced identical client results and identical SQLite payloads for each tier.

| Request | 0.5B, seconds | 1.5B, seconds |
| --- | ---: | ---: |
| Japanese overview, first summary visible | 1.94–2.02 | 3.23–3.39 |
| Japanese overview through English summary translation | 3.07–3.15 | 5.49–5.74 |
| English overview, first summary visible | 1.21–1.29 | 2.83–3.07 |
| English overview through Chinese summary translation attempt | 2.43–2.51 | 4.93–5.01 |
| Japanese sentence to English | 1.13 | 2.10–2.18 |
| English sentence to Simplified Chinese attempt | 1.21 | 1.86–2.02 |
| Korean sentence to English | 1.13 | 2.26–2.34 |
| Japanese contextual overlay | 3.48–3.64 | 9.09–9.70 |
| Korean contextual overlay | 3.12–3.44 | 8.35–9.09 |
| Sum of seven terminal request times | 15.66–16.14 | 34.16–36.00 |
| Maximum runner peak RSS, MiB | 636 | 1,845 |

For 0.5B, English-to-Chinese attempts terminated as `failed` and both contextual jobs terminated as `ready` with an empty overlay. Original text and base cards were available before inference. The RSS readings cover the runner alone. The wall times are observations on this host and include no UI timing, energy measurement, or mobile qualification.

## Cache verification

Each pass started nine runner processes per model. The 0.5B tier committed seven SQLite rows, including both empty overlays and the English summary whose Chinese translation failed. Neither failed Chinese translation was written. The 1.5B tier committed nine rows. Repeating each ready operation in the same daemon returned identical results in 0.4–4.5 ms and started zero runner processes.

After closing the daemon and reopening the same profile, the initialization and first `library` call took 4.07–4.12 seconds. Once that call returned, the ready results were visible at the first read in 0.3–2.8 ms. The partial 0.5B English summary also returned immediately when requested without references. Those reads started zero runner processes. Opening each profile with the other model made the two contextual results `unavailable` on read-only requests while preserving their base cards and ability to generate. Neither model read the other’s saved overlay. [Analysis storage contract](../design/architecture/storage-and-backup.md#3-learning-resources-and-article-analysis)

## Summary validation follow-up

The engine now rejects serialized source-line records in generated summary text and skips matching rows from older caches. A validated retry replaces the invalid row under its original key. Focused regression coverage exercises both paths and keeps ordinary quoted and bracket-prefixed prose eligible.

In a repeat on the updated daemon, Qwen2.5 0.5B generated the same Japanese fragment with a fresh profile and with the original cache restored. Both requests reached `failed` with the summary unset and zero translation invocations. The restored profile still served its earlier structurally valid English summary.

These fixtures establish Linux CPU timings, cache reuse, and manual checks of summaries, standalone translations, and contextual grammar and dictionary suggestions. Semantic acceptance remains open for both tiers. The release evaluation also calls for quantities, overlapping grammar, long passages, dedicated translation providers, and measurements on target devices. [Release evaluation scope](../design/subsystems/local-analysis.md#6-runtime-evaluation-and-acceptance)

## Dedicated and shared sentence translation

The follow-up ran the same eleven inputs through INT8 OPUS-MT and both Qwen2.5 tiers, using the installed engine's sentence translation operation. The inputs cover Japanese to English, English to Simplified Chinese, and Korean to English. Nine fixtures check names, negation and quantity. The other two fix the exact Japanese and English summaries previously accepted from Qwen2.5 1.5B, so every provider translates the same claims. Korean overview generation reached `failed` with both Qwen2.5 1.5B and Qwen3 4B for the controlled excerpt. Qwen2.5 1.5B also reached `failed` for the library dialogue from the earlier run. The Korean comparison covers standalone sentences. [Inputs and expected meanings](sentence-translation.json)

The December 8, 2026 run used the same Debian 13 x86-64 and Intel Core i5-12500H setup and the same Qwen weights and llama.cpp binary listed above. The daemon included `7d70e27`. The dedicated runner used CTranslate2 4.9.2, SentencePiece 0.2.3, two intra-operation threads, and one inter-operation thread. The Qwen processes used two CPU threads, a 1,024-token context, a 128-token output limit and temperature zero. The Python runner translated using the source tag `>>cmn_Hans<<` from the English-to-Chinese model's config. Companion setup (`typologue-app: README.md#desktop-dedicated-sentence-translation`)

| Direction | OPUS-MT checkpoint | Converted model files, bytes | `model.bin` SHA-256 |
| --- | --- | ---: | --- |
| Japanese–English | [ja-en, 2019-12-18](https://object.pouta.csc.fi/OPUS-MT-models/ja-en/opus-2019-12-18.zip) | 83,277,976 | `e96d00966af7ae59150ac8b84b83d68331860f4d02bdc290bac37ac3bb278c6b` |
| English–Simplified Chinese | [eng-zho, 2020-07-17](https://object.pouta.csc.fi/Tatoeba-MT-models/eng-zho/opus-2020-07-17.zip) | 85,628,542 | `b4fedbc97c2006f6d8fc089e58a2eb7385cb66b16a5dbbf136e23e6490fcfb80` |
| Korean–English | [kor-eng, 2020-06-17](https://object.pouta.csc.fi/Tatoeba-MT-models/kor-eng/opus-2020-06-17.zip) | 85,774,471 | `b7b2f4f5cf67473fad4aa1758b6bca843150a4874fe97c73faaf5fa3437ecadd` |

The OPUS-MT sizes include the weights, config, vocabulary and two tokenizers, for 254,680,989 bytes across the three directions. The shared models use one 491,400,032-byte or 1,117,320,736-byte GGUF across all three directions. These figures exclude the CTranslate2 Python environment and the separate llama.cpp binary.

### Manual translation review

| Input | OPUS-MT | Qwen2.5 0.5B | Qwen2.5 1.5B |
| --- | --- | --- | --- |
| Japanese negation | Preserves Tanaka and the negated visit. | Replaces Tanaka with Takahashi. | Replaces Tanaka with Takahashi. |
| Japanese quantity | Preserves the order and three books, with an inferred first-person subject. | Changes ordering to buying. | Keeps the order and the numeral but says “The book I ordered is three.” |
| Japanese scope | Keeps Misaki and the library count. “Didn't borrow one at school” is less explicit than “none.” | Replaces Misaki with Mitsuri and adds “never.” | Replaces Misaki with Miyazaki. The two locations and quantities survive. |
| Japanese frozen summary | Preserves Tanaka, both events and the three books. | Drops Tanaka and changes the ordered books to books from the library. | Replaces Tanaka with Takashina. Both events and three books survive. |
| English negation | Preserves Mina as 米娜 and the negated visit. | Preserves Mina and negates arrival at the station. | Preserves Mina as 米娜 and the negated visit. |
| English quantity | Preserves the first-person order and thirteen books. | Preserves the first-person order and thirteen books. | Keeps the first-person subject and thirteen. `点了` is a less natural verb for ordering books. |
| English scope | Keeps Priya, two books at the library and none at school. | Keeps Priya, two books at the library and none at school. | Keeps both locations and quantities, and transcribes Priya as 普里亚. |
| English frozen summary | Keeps both names, the negated visit, the order of thirteen, and the two-versus-zero loans. | Places two borrowed books at school and drops the library. | Reverses the library and school quantities. |
| Korean negation | Preserves Mina and the negated visit. | Preserves Mina and the negated visit. | Preserves Mina and the negated visit. |
| Korean quantity | Preserves the order and thirteen books. | Reduces thirteen to a dozen. | Reduces thirteen to three. |
| Korean scope | Translates Jisu as “The exponent.” Both locations and the library count survive. | Makes the library and school the subjects and changes loans to purchases. | Preserves Jisu, two books from the library and none from school. |

### Latency, memory and cache

The harness ran in a Linux network namespace with only loopback. Each round used a fresh profile per provider and reversed the provider order on the second round. All 66 requests returned one ready row with the expected provider provenance and one measured child invocation. Repeating the run reproduced the translations. The request timer includes child launch and polling at 25 ms. The OS file cache was left in its normal state. GNU `time` measured the peak RSS of each child, separately from the daemon.

| Direction or measure | OPUS-MT | Qwen2.5 0.5B | Qwen2.5 1.5B |
| --- | ---: | ---: | ---: |
| Japanese–English, seconds | 0.41–0.46 | 0.93–1.60 | 2.16–2.93 |
| English–Simplified Chinese, seconds | 0.41–0.51 | 1.06–1.73 | 1.91–3.22 |
| Korean–English, seconds | 0.44–0.46 | 1.01–1.45 | 2.01–2.94 |
| Median across directions, seconds | 0.44 | 1.24 | 2.45 |
| Maximum child peak RSS, MiB | 174 | 602 | 1,792 |

After restarting each daemon and completing its first `library` call, the same requests returned identical rows in 0.2–0.7 ms and started zero child processes. OPUS-MT used the least time and memory on these inputs and preserved the quantities in both frozen summaries. Each provider still made semantic errors. Results cover this Linux CPU and these three directions. Device resource measurements and a broader release quality set remain open.

The Korean overview follow-up captured the raw Qwen2.5 1.5B output before validation. For the three-line library excerpt it returned the opening question, and for the controlled excerpt it returned the first line unchanged. Both responses were valid JSON with in-range evidence. The summary validator rejected them because each copied an entire source line from a multi-line passage. The complete bundled library lesson, which includes speaker names, did produce a saved overview and an English translation after reopening. The model changed going to the library into wanting to go, so the complete lesson still needs semantic review. A terminal failure now wakes the overview subscription so clients can show Retry as soon as the failed state is visible. [Overview cursors](../design/architecture/engine-protocol.md#3-article-analysis-protocol)

## Numerals in generated overviews

The earlier Linux comparison daemon with starter revision 4 and Qwen3 4B produced a ready English summary ending in `finding it to be 2.` for a source that gave the trail's length as `2.5 kilometers`. The current daemon with starter revision 28 and the same Qwen3 4B Instruct 2507 Q4_K_M model kept `2.5 kilometers` and cited both source lines. A separate Japanese import kept fullwidth `２．５` in the second original sentence. The model wrote `2.5` in the overview and cited both lines. Each current run used a fresh Linux profile, the AVX2 companion with two CPU threads, and an empty reference list. Reopening the profiles returned identical summary text and digests with one runner invocation per article. These fixtures check the handling of written numerals and leave broader semantic acceptance open.

With a deterministic local provider, the engine rejected a phone number assembled from two individually cited numbers before it could reach cache or start translation. Retry accepted an unchanged number from the cited line and translated that summary. Restart reused both results. The chunked synthesis test also rejected `08:45` assembled from the separate times `08:00` and `09:45` in an input note.

The summary translation regression gives the same validated English summary to each Chinese retry. The earlier engine accepted a changed phone number. The current engine rejects the changed number, an omitted distance, a range substituted for that distance and an extra number. The summary stays visible in every case. A corrected translation commits and reopens unchanged. A deliberately seeded earlier translation with an altered number is withheld on reopen and replaced without rerunning the summary. The numeral unit test covers negative values next to Han characters, equivalent digit widths and punctuation, and repeated values.

In a Linux network namespace with starter revision 29, the two-thread Qwen3 4B AVX2 runner summarized an imported five-turn exchange from VOA Lesson 3 and translated the summary into Simplified Chinese in 29.1 seconds. Both results preserved `555-8986` as the number Anna asked about and `555-8689` as the man's correction. The overview cited the five original turns. Restart returned the same summary, citation ordinals and translation. VOA passage source (`typologue-resources: README.md#beginner-english-dialogues`)

On starter revision 30, a separate offline run passed a reviewed overview with both original phone numbers and two verified source citations to Qwen3 4B. Its Simplified Chinese translation kept the two numbers with their respective speakers. The translation and citations survived reopening after one model call. In separate automatic overview trials on two excerpt boundaries, the model omitted the correction from one summary and failed summary validation on the other. The reviewed overview isolated the translation check from those summary failures.

## Written numerals in generated sentence translations

The December 9 offline comparison used fresh profiles, starter pack revision 31, the same CTranslate2 models for Japanese, English and Korean, and the Qwen2.5 0.5B and 1.5B AVX2 models. The network namespace contained only loopback. Each run opened a pinned translation address, checked the practice checkpoint before and after, and reopened every ready result with the same text and provenance.

| Source | Earlier candidate | Current draft |
| --- | --- | --- |
| Meeting at `09:40` on `2026-12-09` | The dedicated model returned December 29. | The engine withheld that output. With both providers available, the Qwen2.5 1.5B fallback returned the correct date and time in Chinese notation. It omitted the meeting subject. The 0.5B fallback failed validation. |
| Japanese instruction to call `301-555-0102` at `08:45` | The dedicated model wrote `8:45` in English. | The equivalent clock and unchanged phone number passed. |
| English directions for a `2.5`-mile route with the same phone number and time | The dedicated model grouped the number with spaces and wrote the time with Chinese labels. | The dedicated result passed with the same distance, phone and time. The 0.5B output retained the written number and changed the distance unit to kilometers, in the first run. The post-RC4 rerun with the distance guard withheld that result. |
| Korean order for `13` books at `08:45` | The 0.5B model omitted the count. | Both shared tiers preserved `13` and `08:45`. The 1.5B tier retained Jisu as the subject. The dedicated output kept the quantity and time and mistranslated the name. |

Rust regressions exercise a changed telephone number, explicit retry, fullwidth digits, equivalent localized dates and times, and both provider preferences after restart. A previously cached translation with a changed numeral stays hidden and is replaced by the next valid result. The validation covers written numeric values in the pinned sentence.

### Distance units in the post-RC4 draft

The same Qwen2.5 0.5B model under offline Linux previously returned a ready `2.5`-kilometer translation for the `2.5`-mile passage. With the new guard and the same revision-31 pack, that provider returned `failed` without displaying a translation in 2.59 seconds. The dedicated model preserved the distance, phone number and clock, took 0.48–0.51 seconds across two configurations, and reopened the exact translation and provenance. The pinned practice checkpoint remained unchanged in each configuration.

Five focused Rust tests passed. They exercise changes to assigned units, units that disappear, equivalent localized labels and abbreviations, a rejected dedicated result followed by a valid shared result, and replacement of an older invalid cached result. Other units, named entities, scope and quantities spelled out in words remain part of multilingual acceptance.

### Written speeds in sentence translations

The exact RC7 Web browser daemon accepted and cached a controlled Chinese answer that kept both `25` values from an English sentence about traveling 25 kilometers at 25 km/h but replaced the speed with a distance. The draft rejected that answer and one changing the speed to miles per hour. It accepted localized equivalent abbreviations and word order when the response retained both units. Six focused Rust tests covered sentence translation and cache behavior, including written distance and speed in English, Chinese, Japanese and Korean.

A comparison reopened the same RC7 study profile in the draft, withheld the invalid cached text, and generated the correct translation with its speed. After another restart the corrected output and original practice checkpoint were unchanged. The scoped fixture recorded exactly two calls, one to create the old result and one to repair it. Real Qwen2.5 0.5B retained the original ready translation in four of five offline starter r33 controls, including `km/h` and localized Japanese and Korean speed expressions. The English `35 mph` case failed in both builds. Raw responses, the cache proof and commands are retained in `app/.artifacts/translation-rate-r33-20261209/`.

### Physical length and temperature units in sentence translations

The post-RC12 draft extends sentence-translation quantity validation to meters, feet, inches, Celsius, and Fahrenheit across English, Simplified Chinese, Japanese, and Korean labels while keeping Chinese `尺`/`寸` distinct from `英尺`/`英寸` and Celsius distinct from Fahrenheit. Five focused Rust `sentence_translations` unit tests passed (`sentence_translations_preserve_written_feet_inches_and_meters`, `sentence_translations_keep_written_temperature_scales`, plus the existing distance/speed tests).

In a controlled offline loopback replay (`app/.artifacts/translation-physical-units-r36-20261210/controlled.py`), the exact RC12 daemon cached four translations: three corrupted outputs (`桌面高3尺。`, `书架宽2尺，厚3寸。`, `保持房间在70度摄氏度。`) and one valid control (`这张桌子长2米。`). Reopening the same profile with the fixed daemon reused `en-meters` from cache with zero new invocations, withheld all three invalid caches, accepted corrected retries (`桌面离地3英尺。`, `书架宽2英尺，厚3英寸。`, `把室温保持在华氏70度。`), and reopened all four results and original practice checkpoints with zero further invocations.

On the eight-case offline fixture set with starter r36, genuine Qwen2.5 0.5B previously produced ready corrupted translations for `en-feet` (`3尺`), `en-both-lengths` (`2尺`/`3寸`), and `en-fahrenheit` (`70度摄氏度`); the fixed daemon withheld all three while keeping all five valid controls (`en-inches`, `en-meters`, `ja-meters`, `ko-inches`, `en-ounces`) ready. Dedicated OPUS-MT passed all three fixtures where it preserved Arabic digits (`en-feet`, `en-both-lengths`, `en-fahrenheit`) and reopened them from cache; the other five fixtures failed the pre-existing written-numeral check because OPUS spelled the digits out in words (`两`/`三`/`two`/`three`), confirming zero false unit rejections. Raw logs and controlled replay records are in `app/.artifacts/translation-physical-units-r36-20261210/`.

A follow-up extends the same validator to written mass (`kilogram`/`kg`/`千克`/`公斤`, `gram`/`g`/`克`, `ounce`/`oz`/`盎司`) and volume (`liter`/`公升`/`升`, `milliliter`/`ml`/`毫升`) quantities while keeping uppercase `5G` and Japanese compound nouns (`2リットルボトル`) unaffected and rejecting unit corruptions (`3 ounces` -> `3克`, `2 kilograms` -> `2斤`, `500 milliliters` -> `500升`, `2 liters` -> `2毫升`, `250 grams` -> `250公斤`). All six focused `sentence_translations` Rust tests passed, and offline Qwen2.5 0.5B on starter r37 produced ready faithful translations for all five mass and volume cases (`3盎司`, `2千克`, `500毫升`, `250克`, `2 liters`).

### Short Korean dialogue overviews

In the new borrowing dialogue, Qwen2.5 0.5B returned the source's opening question as its overview. The validator withheld it. Real Qwen3 4B initially summarized only the librarian's reminder, with the deadline supported by line 4. The draft adds a prompt scoped to short Korean passages with distinct named speakers. It asks for the purpose, response and supported outcome with source citations.

On the same Linux course fixture and four-thread Qwen3 4B, the revised Korean overview included Minji's book request, the librarian's library card instruction and next Tuesday, citing original lines 1, 2, 4 and 5. Generation plus English reference took about 53 seconds. The English reference said Wednesday. The previous library lesson summarized both speakers' roles but described the trip too broadly. Both results reopened without new calls. The same-profile deterministic test regenerated the earlier dialogue while reusing the unlabeled Korean control and preserving the exact checkpoint. These replays used the private r34 curriculum fixture with r33 base assets. Korean course source (`typologue-resources: README.md#revision-34-korean-library-sequence`)

### Short Japanese dialogue overviews

The exact RC11 Web daemon with starter r36 and Qwen3 4B added an action to each café dialogue. The characters accept the order and ask the customer to wait. The generated Japanese said the clerk began preparing the drinks, and both language references carried that assertion. The hot-tea overview also omitted the explicit counter. Japanese dialogue source (`typologue-resources: language-packs/definitions/ja/curriculum/ja-cafe-dialogues.json`)

The draft asks short Japanese dialogues with distinct named speakers for a third-person paraphrase, the original quantity notation and the explicitly confirmed outcome. In the same saved profile, the previous RC11 replies were replayed from captured genuine model results. The draft retained the unlabeled Japanese control overview and its checkpoint without inference, regenerated the two café overviews and kept all three previous practice checkpoints. Genuine Qwen3 4B produced one hot tea for the shop and two iced coffees to go. Both Japanese outputs omit the inferred preparation step, and their English and Chinese references keep the same quantities and decisions. The cited lines include the order, the response and the customer's choice. The two real runs took 34.010 and 34.143 seconds. Restart read both ready overviews and all four translations without a new call.

An earlier prompt retained the tea serving but assigned the last thank-you to the clerk. Another produced a copied request or changed the written counter to an unsupported digit, which the existing validator withheld. The final café summaries still use a formal term for a request in a shop. Independent evaluation and minimum-device measurements remain open. The exact transcripts, model results and cache trace are in `app/.artifacts/japanese-cafe-r36-20261210/`.

### Written weekdays in generated translations

The earlier genuine Qwen3 Korean borrowing overview cited the next Tuesday return deadline, while its English translation said next Wednesday. The draft prompts the model to keep named weekdays and checks their normalized values and multiplicity on new results and cache reads. Forty-eight focused Rust analysis tests passed, including equivalent full day names and rejection of missing, substituted or added days in the protected input.

On the same data directory, a controlled earlier daemon cached Wednesday. The repaired daemon kept the Korean overview digest visible, withheld the cached reference, rejected the same invalid retry, and committed a Tuesday translation when it received a faithful answer. After restarting it read the exact corrected result and original practice checkpoint. A genuine four-thread Qwen3 4B rerun with released starter r34 produced the same cited Korean overview and the correct Tuesday in English. The result took 27.58 seconds and reopened without another model call. Raw model responses and the cache replay are in `app/.artifacts/pack-archives/r34/`. The check covers named weekdays. Other aspects of relative-date phrasing remain in semantic evaluation.

### Explicit weeks in generated translations

The exact RC9 Web daemon accepted two controlled translations with correct weekday names but conflicting week references. A Korean instruction to return a book by next Tuesday became last Tuesday in English. A separate English sentence specified this Friday and next Monday, and the Chinese fixture moved both to the opposite weeks. Both saved results reopened in RC9. The draft adds common explicit previous, current and following week forms in English, Japanese, Korean and Simplified Chinese, and checks their compatibility at each matching weekday. An unstated scope remains eligible for semantic review. The weekday names and their counts keep the prior validation.

On the same profiles, the new draft withheld both ready RC9 caches, rejected the conflicting model replies again, then cached the faithful retries. The earlier partial typing checkpoints and both regenerated translations reopened exactly without another model call. Forty-five focused Rust analysis tests passed, including reordered weekdays, repeated names and unqualified weekday forms. The controlled reproducer and linked package provenance are in `app/.artifacts/written-weekday-scope-r34-20261210/`.

The genuine starter r34 Qwen3 4B follow-up completed three frozen cases on four performance cores. The Korean opening-hours translation kept both Wednesday scopes, the English school fixture kept both Saturdays in Chinese, and the borrowing control kept next Tuesday. All three ready results reopened exactly without another model call. The English output used `this week Wednesday` and `next week Wednesday`. A focused follow-up verifies those explicit English word orders and the possessive week form. The earlier RC9 workload timed out on three cases with four efficiency cores and withheld an answer that translated Saturday as the weekend. The 0.5B replies also exposed an unrelated class-versus-shift error. The logs record the separate CPU affinities and raw replies.

## Published overview evidence

The Linux daemon loaded an English trail overview generated and stored by the preceding build with Qwen3 4B and starter revision 28. The current build returned the same summary text and digest, added the evidence `[0, 1]`, and resolved the indexes to the two original sentences through `getPassageContext`. The runner recorded zero additional invocations when reopening that cache.

A fresh run of the same two-sentence fixture used the AVX2 companion and two CPU threads. The captured grammar offered only line numbers `1` and `2`. The model generated the same overview in 14.2 seconds and committed both references. The daemon translated the one-based stored references to zero-based sentence indexes in the response. A second launch returned the same result from the cache. Rust regressions also exercise evidence in a nonzero-start portion, retention while translations are pending or retried, and a chunk whose line numbers extend beyond 99. [Overview evidence protocol](../design/architecture/engine-protocol.md#3-article-analysis-protocol)

In the same runtime, revision 1 of *I Am a Cat* used the accepted half-open sentence range `[1,14)`. The first chunk grammar offered lines 1–7 and the second offered 8–13. Two notes and the final synthesis finished in 62.3 seconds. The generated summary exposed portion indexes `[0, 7]`. The source context resolved them to full-work indexes `[1, 8]`. Restart reused the same text, digest and evidence with three runner invocations in total. The second citation addresses the narrator being lifted in a hand, a detail omitted from the synthesis. Factual coverage and attribution still require semantic review.

Deterministic provider regressions reject altered or invented numerals and numerals appearing only in uncited source lines. The short-article check verifies that a failed summary creates no stored result or translation request, then retries, commits the supported result, and reuses it after reopening. A chunk note checks its cited original lines. Synthesis checks the resulting numeric text against validated input notes. Unit checks cover decimals, thousands grouping, attached signs, fullwidth digits, and multiple sentence endings. [Overview validation](../design/subsystems/local-analysis.md#4-scheduling-and-lifecycle)

Run the comparison from the repository root with Python 3.11 or newer and GNU `time`. Build `typologue-daemon` with the `daemon-cli` feature. Set the paths below to the built daemon, unpacked starter pack, compatible llama.cpp companion, two GGUF files, CTranslate2 virtual environment's Python executable, and a model directory containing the three converted directions. Use the app's OPUS-MT conversion steps for each checkpoint, keeping the same layout and adding the Simplified Chinese tag before running the comparison. The JSON report records the exact sentences, provenance, output, timings, peak RSS, cached reads and artifact hashes. Harness (`typologue-app: scripts/compare_sentence_translation.py`) · Resource preparation (`typologue-resources: README.md#prepare-the-packs`) · OPUS-MT conversion (`typologue-app: README.md#desktop-dedicated-sentence-translation`)

```sh
unshare -Urn python3 app/scripts/compare_sentence_translation.py \
  --daemon "$typologue_daemon" --pack "$typologue_pack" \
  --llama "$typologue_llama" --qwen-small "$typologue_qwen_small" \
  --qwen-large "$typologue_qwen_large" --python "$typologue_ct2_python" \
  --models "$typologue_translation_models" --output translation-comparison.json
```

## Mobile analysis pause and resume

The shared scheduler tests exercised a short overview interrupted during generation, a long-work overview requested while paused and interrupted after its first committed note, and a Study translation on a platform with only a dedicated translator. The pending requests completed after resume without resubmission. The long overview retried its second note and passed the already committed first note to synthesis. The original notification cursors observed the new results, and committed overviews and translations remained readable during a later pause.

From the repository root, run the lifecycle regressions with the starter pack available.

```bash
cargo test --locked --manifest-path app/src-tauri/Cargo.toml --no-default-features --features daemon-cli a_paused
```

A Linux probe verified foreground and background transitions, invalidation of an interrupted generation after a quick foreground return, and expiry of the five-second memory-pressure pause. The ARM64 Android and iOS native shells and application binaries passed Rust cross-checks with CTranslate2 alone and with CTranslate2 plus llama.cpp. Device notification delivery, memory residency and sustained performance remain open. [Android verification](android.md#local-language-models) · [iOS verification](ios.md#local-language-models)
