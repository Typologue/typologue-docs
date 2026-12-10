# Text Analysis and Models

Typing and reading in Typologue never depend on an AI model being installed or online. Across any target language, base tokenization, readings, dictionary definitions, and grammar matching run immediately from deterministic local rules and SQLite indexes provided by the installed `.typopack` language pack (with built-in Unicode whitespace/punctuation segmentation when no pack is installed, and deep morphological rules verified first on Japanese, Korean, and English during development); dedicated neural translation, small local language models, allowlisted public dictionary lookup, and third-party remote LLMs layer on top asynchronously whenever you enable them.

## Layered Reading Assistance and Scheduling

| Task | Base Offline Path (Zero LLM Required) | Optional Local or Remote Model Enhancement |
| --- | --- | --- |
| Typing, readings, and romaji/jamo hints | In-memory typing state machine, `Lindera` IPADIC Japanese tokenizer, Hangul jamo splitter, and pack-embedded lenient romaji rules | Optional remote structured segmentation on complex newly imported prose, or on-demand spelling/reading resolution for unindexed words |
| Long-text portion stopping point | Whole-sentence boundary scorer favoring chapter and paragraph ends within $\pm 15\%$ of daily target | Local model selection among up to 6 eligible sentence-end candidates (`1,200` UTF-8 bytes of nearby excerpts, `6.5 s` deadline) |
| Word lookup and character reference | Indexed SQLite dictionaries (`JMdict`, `Tomoshi`, `ECDICT`, `WordNet 3.1`, `CMUdict`, `KRDict`) + bundled `KanjiVG` & `KANJIDIC2` (`< 5 ms` hot lookup) | Contextual sense selection among competing dictionary entries, short usage notes (`<= 40` chars), and optional allowlisted public dictionary lookup for idioms and neologisms |
| Grammar explanations | Token-sequence and FTS5 trigram matching against versioned construction and expression catalogs in the language pack (verified on Japanese, Korean, and English catalogs) | Concise sentence-specific explanation (`<= 96` chars) anchored to the matched span, plus on-demand comparison suggestions within $\pm 4$ sentences |
| Sentence translation | Authored/corpus translation -> dedicated quantized `OPUS-MT` (`CTranslate2` INT8, ~85 MB per direction) | Fact-checked local GGUF translation or user-configured remote LLM translation |
| Lesson or portion summary | Authored summary bundled with language-pack lessons | One-sentence summary with cited source-line numbers and up to two reference-language translations |

Background analysis runs only for short articles entering study or accepted/resumed long-work portions (never scanning an entire unplanned book). Foreground requests for the active sentence take top priority, followed by resumable overview steps and a small lookahead window within the accepted portion, while bilingual portion preview occupies a single replaceable low-priority slot bounded to visible rows. On mobile (`Android`, `iOS`, `iPadOS`), the queue pauses new inference automatically during app suspension or a 5-second memory-pressure window and resumes from committed stages when foregrounded.

## Grounded Dictionaries, Chunked Overviews, and Verification Guards

- Source-backed dictionary, grammar, and level tables: Language packs keep dictionary senses, grammar constructions, fixed-expression aliases, and level mappings in independently versioned tables with explicit source citations (`JMdict`, `Tomoshi`, `KRDict`, `ECDICT`, `WordNet 3.1`, `CMUdict`, `KANJIDIC2`, and Typologue reading catalogs). Inflected English verbs/plurals/comparatives (including verb filtering after `do/does/did not`), Japanese conjugated predicates and reading-restricted senses, and Korean auxiliary endings (`-고 싶다`, `-지 않다`, `-지 못하다`, `-지 말다`, including overlapping spans such as `싶지` in `인정하고 싶지 않았다`) resolve directly to their base dictionary or construction IDs while highlighting exact surface spans. Curriculum units, `KRDict` publisher grades, and estimated exam tags (`OpenJLPT` `N5`–`N1` and `ECDICT` `CET-4` / `CET-6` / `IELTS` / `TOEFL` / `GRE` / `Gaokao`) stay on separate axes so estimated exam tags are never confused with official syllabi.
- Contextual note bounds and pronoun safeguard: Multiple overlapping grammar constructions can appear together on one sentence. Generated grammar notes are capped at `96` characters and word usage notes at `40` characters (checked before trimming trailing whitespace so truncated or mixed-script fragments are suppressed while preserving valid sense selection and catalog explanations). For English first- and second-person pronouns (`I`, `you`, `we`), the engine permits dictionary sense selection but suppresses generated usage notes so isolated-sentence inference never misidentifies who is speaking or addressed.
- Chunked overviews and dialogue speaker attribution: Passages up to `12` sentences and `1,600` UTF-8 bytes summarize in a single pass; longer short articles split into up to `4` whole-sentence chunks, and accepted long-work portions support up to `384` sentences, `32 KiB`, and `64` chunks (`<= 12` sentences and `768` UTF-8 bytes per chunk or synthesis step), persisting intermediate `summary_chunk` notes so foreground typing lookups interleave freely and restarts reuse completed chunks. Decoding grammars restrict line citations to in-range source numbers and recognize dotted initialisms from the source (such as `D.C.`). For speaker-labeled dialogues, dedicated two-speaker Korean and Japanese summary prompts preserve request/outcome attribution, and an English dialogue subject check verifies `I am / I was / He is / She is` statements against the actual speaker so a summary cannot attribute one speaker's description to another character.
- Deterministic numeral, weekday, and physical-unit checks: Small translation models frequently alter numbers, dates, weekdays, or physical units silently (turning `2.5 miles` into `2.5 km` or `Tuesday` into `Wednesday`). Before displaying or caching any generated sentence translation or summary (and re-checking older cached rows on read), the Rust engine verifies Arabic, fullwidth, kanji, and Hangul numbers, joined numeric groups (phone numbers, dates, clock times, ranges), explicit weekdays and relative week modifiers (`last` / `this` / `next week`), speeds (`km/h`, `mph`), lengths (`m`, `km`, `mi`, `ft`, `in`), temperatures (`°C`, `°F`), masses (`g`, `kg`, `oz`), and volumes (`mL`, `L`). Contradictory outputs are rejected before touching cache, leaving the original text and retry action available.

## Making Small Local Models Reliable

Benchmarking `Qwen2.5-0.5B`, `Qwen2.5-1.5B`, and `Qwen3-4B` (`Q4_K_M` GGUF on CPU without a GPU; see [Local Model Evaluation](../verification/local-llm-harness-and-web-agent-eval.md)) showed that small local models fail primarily when asked to juggle complex JSON structure, copy exact dictionary strings, and make semantic choices all in a single prompt. Four concrete runtime rules make `1.5B`–`4B` models dependable on everyday laptops and phones:

1. Single-token sense selection instead of monolithic JSON with empty escape arrays: When a single grammar-constrained JSON prompt asks a `1.5B` model to copy character spans, choose among 12 candidates, write notes, *or* close early with `{"cards":[]}`, greedy decoding at temperature `0` picks the 2-token `]}` exit 100% of the time (`0/14` accuracy). Splitting word-sense disambiguation into one focused 1-token choice per polysemous word (`root ::= "1" | "2" | ... | "K"`) alongside concise pack-supplied morphosyntactic cues lifted `Qwen2.5-1.5B` from `0/14` to `13/14` (`92.9%`) and `Qwen3-4B` to `14/14` (`100%`) while cutting latency by 29%–42% and removing arbitrary per-sentence item caps. Models below `1B` (`0.5B`) exhibit strong first-option bias and are therefore disabled for sense selection and web-grounded gloss synthesis.
2. Pinning readings and structured fields directly from dictionaries: Even `4B` models hallucinate kana readings or phonetic transcriptions for unfamiliar words offline, and `1.5B` models often echo raw kanji back into `reading` fields even when shown the answer in context. Whenever `reading`, `romaji`, `IPA`, typing `keys`, character `span`, or `entryId` are already known from the local pack or a structured dictionary response, the Rust engine locks those fields directly and asks the model only to select a sense or write a short reference-language gloss.
3. Fact checklists and brace-free repair for sentence translation: Before calling a local LLM for translation, language-pack rules extract a compact checklist of proper-noun transliterations (`田中 -> Tanaka`, `지수 -> Jisu`), kanji and Hangul numerals (`열세 -> 13`), explicit zero quantities (`一冊も...ない`, `한 권도...않다`), and negation polarity. Pairing that checklist with a GBNF grammar that forbids `{` and `}` template-placeholder leaks (`[^"{}\\\r\n\x00-\x1f]`) and allows at most one targeted repair pass raised `Qwen2.5-1.5B` sentence-translation fidelity from `7/11` to `11/11` on the first pass.
4. Lazy warm inference worker with crash isolation and idle unload: Cold-starting a `llama.cpp` subprocess and mapping a `1.1–2.5 GB` GGUF file takes `0.8–2.5 s` per call — dominating 1-token sense checks. Instead of preloading gigabytes at app startup or cold-spawning per word, desktop builds lazily start an isolated `llama-server` child process on the first local LLM request (bound to `127.0.0.1` with a `0600` ephemeral Bearer token, prefix KV cache reuse, `clamp(physical_cores / 2, 2, 6)` threads, parent-death cleanup via Linux `PR_SET_PDEATHSIG` / Windows Job Objects, and automatic fallback to one-shot `llama-completion` for legacy bundles), cutting per-word disambiguation to `~0.15–0.4 s` and terminating after `60 s` of inactivity (`TYPOLOGUE_INFERENCE_IDLE_SECS`). Mobile builds run a dedicated in-process worker thread (`2` CPU threads, `1,024`-token context, `<= 128` output tokens) that unloads after `30 s` idle, on backgrounding, or on OS memory pressure.

### Versioned `harness/` Assets Inside `.typopack`

All local-model rules ship inside `.typopack` archives under `harness/` (`kind: "harness"`, SHA-256 verified, with built-in defaults for older packs) so new target languages and linguistic cues can be added or refined via language-pack updates without rebuilding the app:

- `model-profiles.json`: Detects model chat templates from GGUF metadata (`chatml`, `gemma`, `llama3`, `phi`) and assigns capability tiers — `sub_1b` (`< 1B`, fallback translation behind `OPUS-MT` only), `compact_2b` (`1–2.5B`, default mobile/laptop tier for 1-token WSD, fact-checked translation, and reading-pinned glosses), and `standard_4b` (`3–8B`, desktop tier adding contextual grammar notes and article overviews).
- `wsd-cues.json`: Declarative token, POS, inflection, and collocation rules (such as `-てくれる` benefactive cues, `鍵をかける` collocations, English `do/does/did not` verb cues, and Korean `-고 싶다` / `-지 말다` stem prioritization) emitting `<= 80`-char prompts or exact sense overrides.
- `fact-rules.json`: Kanji/Hangul numeral and counter lexicons, zero-quantity polarity patterns, and canonical proper-name transliteration tables.
- `prompt-gbnf.json`: Decomposed task templates and GBNF grammars (`wsd_select`, `grammar_note`, `sentence_translate` / `sentence_repair`, and `word_spelling_gloss`).
- `web-sources.json`: Signed allowlist of free HTTPS public dictionary endpoints.

## Optional Allowlisted Public Dictionary Lookup

Even a thorough offline pack will occasionally miss newly coined slang, multi-word idioms, or domain terms (such as `推し活`, `猫をかぶる`, `눈치`, or `ubiquitous`). Learners using local analysis can optionally turn on `Public dictionary lookup for local models` in `Settings -> Text Analysis` (off by default, with the active pack's allowlisted sources inspectable in `Resources -> Language Pack -> Manage`).

```mermaid
flowchart TD
  Req["Word or Phrase Query"] --> Local["Local Language Pack"]
  Local --> Found{"Matched locally?"}
  Found -- "Yes" --> Pin["Pin Readings and Typing Keys"]
  Found -- "No (Web Lookup On)" --> Cache{"Local Cache Hit?"}
  Cache -- "Yes" --> Pin
  Cache -- "No" --> Fetch["Allowlisted Public Dictionary"]
  Fetch --> Clean["JSON Parse and Sanitize"]
  Clean --> Pin
  Pin --> Gloss["Sense Selection or Short Gloss"]
```

- Three bounded triggers: When enabled, web lookup fires only when (1) a content word has zero local pack entries, (2) a `wsd-cues.json` rule or adjacent verb-object/particle window detects a multi-word idiom absent from local single-token senses, or (3) the learner explicitly requests `resolveWordSpelling` on an unfamiliar word whose route uses local lookup.
- Strict allowlist and query minimization: Outbound requests are restricted to HTTPS endpoints declared in the verified language pack (`Jisho.org`, `Free Dictionary API`, `Wiktionary` REST in `en`/`ja`/`ko`, `Tatoeba`, and `NIKL KRDict`), rejecting any cross-host redirect, enforcing a `6 s` timeout and `256 KiB` response cap, and sending only the normalized word or 2–4-token collocation (`<= 64` UTF-8 bytes — never your surrounding sentence, article title, or study history).
- Sanitization, attribution, and caching: Responses are parsed from structured JSON, stripped of HTML tags, control bytes, and chat-template markers (`<|im_start|>`, `<|im_end|>`, `System:`, `Assistant:`), capped at `600` characters, cached locally in `web_dictionary_cache` for 30 days (counted as disposable cache in `Storage Manager` and excluded from `.zip` backups), and badged clearly with their dictionary source on the word view.

## Optional Third-Party Remote Models and Per-Task Routing

Learners who prefer frontier cloud models — or who run a local OpenAI-compatible server such as `Ollama` or `vLLM` — can configure remote providers under `Settings -> Text Analysis -> Remote API Profiles` and route tasks individually under `Model Routing`.

### Privacy, Profiles, and Authentication

- Direct client-to-provider connections: The Rust engine connects directly to your configured `https://` endpoint (plain `http://` is permitted only for loopback `127.0.0.1` / `localhost`), sending only the bounded sentence, excerpt, or word needed for the active request. Study progress, favorites, and notes never leave your device.
- Profile configuration, API keys, and OAuth subscription sign-in: Each profile configures its label, `openai_compatible` / `anthropic` / `gemini` protocol, base URL, default and fetched `models` list, `reasoningControl` (default `off`), `timeoutMs` (default `20,000 ms`, bounded `5,000..120,000`), `maxOutputTokens` (default `512`, bounded `64..4,096`), and `enabled` toggle, using either an API key or OAuth 2.0 subscription sign-in (PKCE loopback callback on `127.0.0.1` or RFC 8628 device code, refreshing automatically within `60 s` of expiry and reporting `credentialStatus` as `configured`, `signed_in`, `expired`, or `missing`). Secrets live in isolated local credential storage (`remote_provider_credentials`, using OS keychain or `0600` local protection), are never echoed back beyond a masked hint (`sk-...4f2a`), and are excluded from `.zip` backups.
- Built-in connection and schema check: `Test Connection` sends a minimal 32-token schema-constrained probe (`{"ok": true}`) to verify authentication, structured output support, and round-trip latency before saving.

### Enforced Structured Output and Per-Task Routing

Every remote call enforces provider-native JSON Schema output (no conversational preamble or Markdown fences) and defaults `reasoningControl` to `off` so reasoning models respond immediately without burning long chain-of-thought budgets:

| Protocol | Structured Output Enforcement | Thinking Control (`off` Default) |
| --- | --- | --- |
| `openai_compatible` | `response_format: { type: "json_schema", json_schema: { strict: true, schema } }` (`additionalProperties: false`) | `reasoning_effort: "none"` (or `enable_thinking: false`) when `off`; `minimal` / `low` / `medium` / `high` otherwise |
| `anthropic` | Native JSON schema `output_config` or forced single-tool `input_schema` | `thinking: { type: "disabled" }` when `off`; `budget_tokens` (`1024`..`8192`) otherwise |
| `gemini` | `generationConfig: { responseMimeType: "application/json", responseSchema }` | `thinkingConfig: { thinkingBudget: 0 }` when `off`; `256`..`8192` otherwise |

Each of the five AI-assisted tasks can independently stay local or point to any enabled remote profile, model, and per-task thinking override (keying `analysis_cache` by provider, profile, model, reasoning level, and schema version; deleting a profile atomically resets affected routes to their local defaults):

1. `Sentence translation` (`{"translation"}`, `<= 256` tokens): Default local `OPUS-MT` -> local GGUF; verified against the same number, weekday, and physical-unit rules.
2. `Article summary` (`{"summary", "citations", "translations"}`, `<= 512` tokens): Default local GGUF; verifies single-sentence bounds, 1-based line citations, speaker attribution, and summary translations.
3. `Contextual words and grammar` (`{"wordSelections", "grammarNotes"}`, `<= 512` tokens): Default local GGUF; restricts `entryId` to supplied dictionary candidates, caps one sense per token, and checks exact unit spans.
4. `Structured segmentation & tokenization` (`{"sentences": [...]}` with `speaker` and `units`, `<= 2048` tokens): Default local `Lindera` / language rules; verifies lossless character concatenation so source text can never be altered or truncated during import.
5. `Unfamiliar word spelling & reading` (`{"reading", "romaji", "pronunciation", "keys", "gloss"}`, `<= 256` tokens): Default local dictionary / rules; validates non-empty target-language typing keys and caches verified entries in `word_spelling_cache` for offline reuse.

With `Fall back to local when remote is unavailable` enabled (default), offline periods, expired tokens, timeouts, or schema failures degrade transparently to local dictionaries, tokenizers, or offline models without interrupting your reading session.
