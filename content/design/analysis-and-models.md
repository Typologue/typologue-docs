# Text Analysis and Models

Typing and reading in Typologue never depend on an AI model being installed or online. Base tokenization, readings, dictionary definitions, and grammar matching run immediately from deterministic local rules and SQLite indexes; dedicated neural translation, small local language models, allowlisted public dictionary lookup, and third-party remote LLMs layer on top asynchronously whenever you enable them.

## Layered Reading Assistance

| Task | Base Offline Path (Zero LLM Required) | Optional Local or Remote Model Enhancement |
| --- | --- | --- |
| Typing, readings, and romaji/jamo hints | In-memory typing state machine, `Lindera` IPADIC Japanese tokenizer, Hangul jamo splitter, and pack-embedded lenient romaji rules | Optional remote structured segmentation on complex newly imported prose, or on-demand spelling/reading resolution for unindexed words |
| Word lookup and character reference | Indexed SQLite dictionaries (`JMdict`, `Tomoshi`, `ECDICT`, `WordNet 3.1`, `CMUdict`, `KRDict`) + bundled `KanjiVG` & `KANJIDIC2` (`< 5 ms` hot lookup) | Contextual sense selection among competing dictionary entries, short usage notes, and optional allowlisted public dictionary lookup for idioms and neologisms |
| Grammar explanations | Token-sequence and FTS5 trigram matching against versioned Japanese, Korean, and English construction and expression catalogs | Concise sentence-specific explanation anchored to the matched construction span |
| Sentence translation | Dedicated quantized `OPUS-MT` (`CTranslate2` INT8, ~85 MB per direction) | Fact-checked local GGUF translation or user-configured remote LLM translation |
| Lesson or portion summary | Authored summary bundled with language-pack lessons | One-sentence summary with cited source-line numbers and reference-language translations |

All background analysis jobs prioritize the sentence currently under your cursor, prefetch a bounded lookahead window inside the active lesson or confirmed portion, cache verified outputs in SQLite by content revision and model fingerprint, and pause automatically on mobile when the app enters the background or receives an OS memory warning.

## Grounded Dictionaries, Levels, and Translation Safeguards

- Source-backed dictionary and grammar entries: Language packs keep dictionary senses, grammar constructions, and level mappings in independently versioned tables with explicit source citations (`JMdict`, `KRDict`, `ECDICT`, `WordNet 3.1`, `CMUdict`, `KANJIDIC2`, and Typologue reading catalogs). Inflected English verbs and plurals, Japanese conjugated predicates and reading-restricted senses, and Korean auxiliary verb endings (`-고 싶다`, `-지 않다`, `-지 못하다`, `-지 말다`) resolve directly to their base dictionary sense while keeping the exact surface span in the passage.
- Curriculum vs. estimated exam levels: Course units and exam estimates are stored as separate dimensions so estimated tags (such as `OpenJLPT` `N5`–`N1` or `ECDICT` `CET-4` / `IELTS` / `TOEFL`) are clearly labeled as estimates rather than official test syllabi, and can be combined freely with part-of-speech and unfamiliar/mistake filters.
- Deterministic numeral, weekday, and unit checks: Small translation models frequently alter numbers, dates, weekdays, or physical units silently (for instance turning `2.5 miles` into `2.5 km` or `Tuesday` into `Wednesday`). Before displaying or caching any generated sentence translation or summary, the Rust engine verifies written numbers, phone numbers, dates, explicit weekdays and relative week modifiers (`last` / `this` / `next week`), speeds (`km/h`, `mph`), lengths (`m`, `km`, `mi`, `ft`, `in`), temperatures (`°C`, `°F`), masses (`g`, `kg`, `oz`), and volumes (`mL`, `L`), as well as speaker attribution in dialogues. Outputs that contradict the source sentence are rejected and retried or held back rather than polluting local cache.

## Making Small Local Models Reliable

Benchmarking `Qwen2.5-0.5B`, `Qwen2.5-1.5B`, and `Qwen3-4B` (`Q4_K_M` GGUF on CPU without a GPU; see [Local Model Evaluation](../verification/local-llm-harness-and-web-agent-eval.md)) showed that small local models fail primarily when asked to juggle complex JSON structure, copy exact dictionary strings, and make semantic choices all in a single prompt. Four concrete runtime rules make `1.5B`–`4B` models dependable on everyday laptops and phones:

1. Single-token sense selection instead of monolithic JSON with empty escape arrays: When a single grammar-constrained JSON prompt asks a `1.5B` model to copy character spans, choose among 12 candidates, write notes, *or* close early with `{"cards":[]}`, greedy decoding at temperature `0` picks the 2-token `]}` exit 100% of the time (`0/14` accuracy). Splitting word-sense disambiguation into one focused 1-token choice per polysemous word (`root ::= "1" | "2" | ... | "K"`) alongside concise pack-supplied morphosyntactic cues lifted `Qwen2.5-1.5B` from `0/14` to `13/14` (`92.9%`) and `Qwen3-4B` to `14/14` (`100%`) while cutting latency by 29%–42% and removing arbitrary per-sentence item caps. Models below `1B` (`0.5B`) exhibit strong first-option bias and are therefore not used for sense selection.
2. Pinning readings and structured fields directly from dictionaries: Even `4B` models hallucinate kana readings or phonetic transcriptions for unfamiliar words offline, and `1.5B` models often echo raw kanji back into `reading` fields even when shown the answer in context. Whenever `reading`, `romaji`, `IPA`, typing `keys`, character `span`, or `entryId` are already known from the local pack or a structured dictionary response, the Rust engine locks those fields directly and asks the model only to select a sense or write a short reference-language gloss.
3. Fact checklists and brace-free repair for sentence translation: Before calling a local LLM for translation, language-pack rules extract a compact checklist of proper-noun transliterations (`田中 -> Tanaka`, `지수 -> Jisu`), kanji and Hangul numerals (`열세 -> 13`), explicit zero quantities (`一冊も...ない`), and negation polarity. Pairing that checklist with a GBNF grammar that forbids `{` and `}` template-placeholder leaks and allows at most one targeted repair pass raised `Qwen2.5-1.5B` sentence-translation fidelity from `7/11` to `11/11` on the first pass.
4. Lazy warm inference worker with automatic idle unload: Cold-starting a `llama.cpp` subprocess and mapping a `1.1–2.5 GB` GGUF file takes `0.8–2.5 s` per call — dominating 1-token sense checks. Instead of preloading gigabytes at app startup or cold-spawning per word, desktop builds lazily start a loopback `llama-server` subprocess on the first local LLM request (bound to `127.0.0.1` with a temporary `0600` key file and prefix KV cache reuse, cutting per-word disambiguation to `~0.15–0.4 s`) and terminate it automatically after `60 s` of inactivity or on app exit. Mobile builds use a dedicated in-process worker thread that unloads after `30 s` idle, on backgrounding, or on OS memory pressure.

These model profiles, morphosyntactic cues, fact extractors, GBNF templates, and public dictionary allowlists ship inside `.typopack` archives under `harness/` (`kind: "harness"`), so linguistic rules can improve via language-pack updates without rebuilding the application binary.

## Optional Allowlisted Public Dictionary Lookup

Even a thorough offline pack will occasionally miss newly coined slang, idioms, or domain terms (such as `推し活`, `猫をかぶる`, `눈치`, or `ubiquitous`). Learners using local analysis can optionally turn on `Public dictionary lookup for local models` in `Settings -> Text Analysis` (off by default).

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

- Strict allowlist and query minimization: Outbound requests are restricted to HTTPS endpoints declared in the verified language pack (`Jisho.org`, `Free Dictionary API`, `Wiktionary` REST, `Tatoeba`, and `NIKL KRDict`), with zero cross-host redirects, a `6 s` timeout, and a `256 KiB` response cap. Only the normalized word or 2–4-token collocation (`<= 64` UTF-8 bytes) is sent — never your surrounding sentence, article title, or study history.
- Sanitization, attribution, and caching: Responses are parsed from structured JSON (stripping HTML tags, control characters, and chat-template tokens before any model sees them), cached locally in `web_dictionary_cache` for 30 days (excluded from portable backups and clearable in `Storage Manager`), and badged clearly with their dictionary source on the word view.

## Optional Third-Party Remote Models and Per-Task Routing

Learners who prefer frontier cloud models — or who run a local OpenAI-compatible server such as `Ollama` or `vLLM` — can configure remote providers under `Settings -> Text Analysis -> Remote API Profiles` and route tasks individually under `Model Routing`.

### Privacy, Profiles, and Authentication

- Direct client-to-provider connections: The Rust engine connects directly to your configured `https://` endpoint (plain `http://` is permitted only for loopback `127.0.0.1` / `localhost`), sending only the bounded sentence, excerpt, or word needed for the active request. Study progress, favorites, and notes never leave your device.
- API keys and OAuth subscription sign-in: Each profile supports `openai_compatible`, `anthropic`, or `gemini` wire protocols using either an API key or OAuth 2.0 subscription sign-in (PKCE loopback callback or RFC 8628 device code with automatic refresh). Secrets live in an isolated local credential table (`remote_provider_credentials`), are never echoed back to the UI beyond a masked hint (`sk-...4f2a`), and are excluded from `.zip` backups.
- Built-in connection and schema check: `Test Connection` sends a minimal 32-token schema-constrained probe (`{"ok": true}`) to verify authentication, structured output support, and round-trip latency before saving.

### Enforced Structured Output and Per-Task Routing

Every remote call enforces provider-native JSON Schema output (no conversational preamble or Markdown fences) and defaults `reasoningControl` to `off` so reasoning models respond immediately without burning long chain-of-thought budgets:

| Protocol | Structured Output Enforcement | Thinking Control (`off` Default) |
| --- | --- | --- |
| `openai_compatible` | `response_format: { type: "json_schema", json_schema: { strict: true, schema } }` | `reasoning_effort: "none"` when `off`; configurable up to `high` |
| `anthropic` | Native JSON schema `output_config` or forced single-tool `input_schema` | `thinking: { type: "disabled" }` when `off`; bounded `budget_tokens` otherwise |
| `gemini` | `generationConfig: { responseMimeType: "application/json", responseSchema }` | `thinkingConfig: { thinkingBudget: 0 }` when `off`; bounded budget otherwise |

Each of the five AI-assisted tasks can independently stay local or point to any enabled remote profile, model, and thinking level:

1. `Sentence translation` (`{"translation"}`): Default local `OPUS-MT` -> local GGUF; verified against the same number, weekday, and physical-unit rules.
2. `Article summary` (`{"summary", "citations", "translations"}`): Default local GGUF; verifies 1-based line citations and summary translations.
3. `Contextual words and grammar` (`{"wordSelections", "grammarNotes"}`): Default local GGUF; restricts `entryId` to supplied dictionary candidates and checks exact unit spans.
4. `Structured segmentation & tokenization` (`{"sentences": [...]}`): Default local `Lindera` / language rules; verifies lossless character concatenation so source text can never be altered or truncated during import.
5. `Unfamiliar word spelling & reading` (`{"reading", "romaji", "pronunciation", "keys", "gloss"}`): Default local dictionary / rules; resolves readings and valid typing keys on demand and caches them by provider fingerprint.

With `Fall back to local when remote is unavailable` enabled (default), offline periods, expired tokens, timeouts, or schema failures degrade transparently to local dictionaries, tokenizers, or offline models without interrupting your reading session.
