# 03. Offline Resource Packs, Local & Remote Analysis, and Speech Pipeline

Typologue adheres to a local-first, fully decoupled three-repository architecture: `app` build artifacts ship with no bundled corpora or language packs by default (packless cold start), and all four categories of offline resources (language packs `LanguagePack`, local language models `LanguageModel`, dedicated translation models `TranslationModel`, and neural speech models `SpeechModel`) are maintained centrally in the independent `resources` repository and verified and loaded on demand by the learner under Resources -> Import. In addition, the engine provides an entirely opt-in channel for third-party remote LLM APIs and provider subscription sign-ins, enforcing grammar-constrained structured output on closed-source LLM calls, disabling extended remote reasoning by default, and allowing learners to independently route local or remote models across 5 task scenarios. This chapter details the implementation of the four-category external offline resource architecture, dictionary and grammar lookup, local model analysis and translation validation guards, remote LLM structured output and routing pipelines, offline speech synthesis, and storage governance.

## 3.1 Four External Offline Resource Categories, Language Pack Structure, and Atomic Installation Transactions

The `resources` repository is organized into top-level directories matching the engine's 4 `resource_install::Kind` external resource types, further grouped by language or translation direction: `language-packs/` (containing `definitions/{ja,en,ko,shared}/`, `sources/`, and `builds/{multilingual,ja,en,ko}/`), `language-models/` (offline GGUF language models), `translation-models/` (direction-specific CTranslate2 INT8 `.tar` archives hosted via Git LFS, including `ja-en`, `en-zh-CN`, `ko-en`, and the build script `scripts/build_translation_models.py`), and `speech-models/` (language-specific Sherpa-ONNX VITS `.tar` archives hosted via Git LFS, including `en` VCTK, `ko` Mimic 3 KSS, and the build script `scripts/build_speech_models.py`).

Language packs can be built externally as `starter` (compact tier: 1,074 files, ~115.9 MB of materials + 62.8 MB of speech), `expanded` (full tier: 1,075 files with full-coverage dictionaries and the Tatoeba corpus), or single-language packs (such as a Korean exchange pack), and packaged into `.typopack` archives whose `manifest.json` declares each payload's path, type (`kind`), exact byte length, and SHA-256 checksum. When no language pack has been imported, the app starts cleanly with an empty dictionary shell (`typologue-empty`), allowing learners to import their own texts, configure remote LLMs, and load any external language pack on demand (see [CHANGELOG.md](../CHANGELOG.md) for historical evolution).

The standard multilingual base language pack includes the following core offline assets:

- Lessons and public-domain works: `lessons.json` (14 short lessons, including Japanese café dialogues, Irodori introductory lessons, a 6-lesson VOA English sequence, and Korean library dialogues) and `works.json` (two complete public-domain literary works, *吾輩は猫である* and *猫の事務所*).
- Dictionary and character databases: SQLite-indexed dictionaries (JMdict / Tomoshi Open Dictionary for Japanese, ECDICT and CMUdict with an irregular-inflection index for English, and a Korean dictionary), KanjiVG kanji component decompositions, and KANJIDIC2 readings (on'yomi/kun'yomi) and stroke-count references.
- Embedded input-method rules: `romaji/japanese-romaji.json` (`kind: "romaji"`, 5,461 bytes), distributed with Japanese language packs while also kept as the engine's default rule table at `app/shared/rules/japanese-romaji.json`, ensuring that user-imported Japanese texts still have full lenient Japanese romaji matching even during a packless cold start.
- Grammar catalog and semantic relations: `grammar/{japanese,english,korean}-{constructions,expressions}.json`, providing structured grammar entries, source anchors, and cross-lesson comparison links.
- Bundled speech audio: original course recordings in MP3 format (VOA lesson sequence) and 48 kHz 16-bit mono Open JTalk-synthesized WAV files under `voice/`.

### Resource Import, Verification, and Switching Transactions (`app/src-tauri/src/resource_install/`)

When locally importing a `.typopack` language pack, GGUF language model, CTranslate2 translation model, or neural speech pack, the engine executes an interruptible, recoverable atomic installation protocol via `resource_install.rs`, `releases.rs`, `journal.rs`, and `progress.rs`:

1. Preflight check and estimation: Reads the archive manifest, displays the measured archive size and estimated unpacked footprint, and verifies hardware runtime compatibility (`inference/compatibility.rs`).
2. Staging and full verification: Extracts into an isolated staging directory and verifies byte counts and SHA-256 checksums file by file, streaming progress updates and allowing cancellation throughout; once the final release commit phase begins, the cancel button is locked to prevent half-installed state.
3. Multi-version coexistence and activation on restart: Old and new versions are stored in isolation keyed by fingerprint; switching between imported versions or deactivating one takes effect atomically on the next launch. Deletion is permitted only for inactive versions that are neither currently running nor queued for the next launch, with an optional "Delete original downloaded file after verified installation" cleanup setting (on Windows, `original/windows.rs` verifies file handles and file IDs to prevent accidental deletion).
4. Lock recovery guarantee: Explicitly releases file locks when registry transactions finish, preventing duplicate file descriptors on Linux from causing spurious `busy` errors on subsequent operations.

![Web offline resource management interface](../screenshots/web-resources-wide.png)

![Flutter offline resource management interface](../screenshots/flutter-resources-wide.png)

## 3.2 Dictionary Lookup, Grammar Matching, and Knowledge Relation Graph

Across typing study, article review, and language element views, offline lookup must sustain millisecond-level responsiveness under rapid clicking (measured at `$< 5\text{ ms}$` for warm queries on a Linux host):

- Dictionary lookup and lemmatization (`pack.rs`, `pack/morphology.rs`): Resolves lemmas together with grammar indices for English irregular verb conjugations and inflections (e.g., mapping `booked` to the reservation verb sense rather than returning only the noun), Japanese verb conjugations and auxiliaries, and Korean negation/potential/prohibitive predicates, prioritizing authoritative dictionary ordering and senses that fit the current sentence context.
- Kanji decomposition and character reference (`kanji.rs`): When a Japanese word containing kanji is selected, displays KanjiVG component breakdowns (e.g., `温 = 氵 + 昷`) alongside KANJIDIC2 stroke counts, on'yomi, kun'yomi, and core meanings.
- Grammar lookup and cross-lesson relations (`grammar_catalog.rs`, `lexical_relations.rs`, `personal/relations.rs`): Supports filtering by Sentences, course level (A1, Literature, etc.), and part of speech, rendering cross-lesson cognates, contrasting request expressions, and other semantic links as an interactive Language Elements list and relation graph.

![Web word details and accepted variants view](../screenshots/web-word-detail-wide.png)

![Web language elements list and detail split pane](../screenshots/web-elements-list-wide.png)

## 3.3 Local Model Analysis and Translation Validation Guard Pipeline

Once the learner installs a local GGUF language model (such as Qwen2.5 or Qwen3) and/or a dedicated neural translation model (such as OPUS-MT / CTranslate2), `app/src-tauri/src/analysis/`, `contextual_cards.rs`, and `sentence_translation.rs` work together to perform fully offline article analysis:

- Asynchronous streaming and cache-first rendering: When opening an article overview or study screen, bundled or cached summaries, dictionary senses, and authoritative grammar entries are shown immediately so model inference never blocks typing. A background scheduler prefetches 1 sentence ahead of the current sentence (`lookahead: 1`), persisting results in `analysis_cache.rs` and streaming them incrementally into the UI without a reload.
- Bounded contextual decoding constraints (`contextual_cards.rs`): To counter small local models hallucinating entries or selecting conflicting senses for the same token span, the decoder strictly constrains output to reference exact `entryId` values and source-sentence character spans supplied in the prompt, retains only a single best contextual sense per token span, and validates explanation length before truncation to avoid dangling partial words.
- Dialogue and authoritative grammar prompt enrichment (`analysis/dialogue.rs`, `long_overview.rs`): Explicitly injects speaker-turn constraints for short dialogues so the model does not miss the conversational goal or confuse speaker and listener; for lessons that ship with curated grammar notes, passes those notes into the prompt as verified evidence.

### Translation Guards for Numbers, Dates, and Physical Units (`analysis/summary_sentence.rs`)

Compact offline models frequently exhibit silent corruption of numbers, weekdays, week references, or physical units during sentence translation (for example, translating `2.5 miles` as `2.5 公里`, shifting Tuesday to Wednesday, or mistranslating `25 km/h` as a distance unit). The engine applies deterministic validation rules both at generation time and when reading existing cache entries:

- Date, phone number, numeric, and speed guards: Cross-checks explicit numbers, dates, speed units (`km/h`, `mph`), and explicit weekdays or relative weeks (last week, this week, next week) between source and translation, rejecting contradictory outputs and falling back or retrying instead of polluting the cache.
- Extended physical unit family validation: Covers length (meters `m`, feet `ft`, inches `in`, miles, kilometers), temperature (Celsius `°C`, Fahrenheit `°F`), mass (grams `g`, kilograms `kg`, ounces `oz`), and volume (milliliters `mL`, liters `L`) across English, Chinese, Japanese, and Korean, while exempting non-physical tokens (such as `5G`) and Japanese compound words (such as `2リットルボトル`).
- Cache upgrade re-validation: Previously persisted cache entries from older versions are re-checked by the updated validator on read; defective entries are withheld automatically without disrupting the learner's typing position.

### Pack-Embedded Harness, Warm Resident Inference Server, and Local Language Mini-Agent with Allowlisted Public Dictionaries (`app/src-tauri/src/local_agent/`, `platform/warm_server.rs`)

To address the bottlenecks of compact offline models in contextual disambiguation and unfamiliar vocabulary, the team ran 186 controlled comparative experiments on an `Intel i5-12500H` (AVX2, no GPU) across `Qwen2.5-0.5B`, `Qwen2.5-1.5B`, and `Qwen3-4B-Instruct-2507` (all `Q4_K_M`; full report in [local-llm-harness-and-web-agent-eval.md](../verification/local-llm-harness-and-web-agent-eval.md), corresponding architecture design in [local-agent-harness.md](../design/subsystems/local-agent-harness.md)), and shipped runtime implementations for the following four core engineering invariants:

- Removing the empty-array escape hatch and `MAX_CARDS = 2` cap in favor of per-word 1-token GBNF enumeration (`contextual_cards.rs::generate_decomposed`): Under the original single-shot aggregated JSON grammar (which allowed immediately closing `{"cards":[]}`) with greedy decoding (`temp = 0`), high joint-task entropy caused both `0.5B` and `1.5B` to collapse completely to empty arrays (`0/14`, 14/14 empty escapes), while `MAX_CARDS = 2` hard-capped recall at 40% on long sentences with 5 target words. Decomposing generation into per-word single-token enumerations `root ::= "1" | ... | "K"` enriched with pack-supplied `wsd_cues` boosted `Qwen2.5-1.5B` word-sense disambiguation from `0/14` to `13/14` (92.9%, 29% faster) and `Qwen3-4B` from `10/14` to `14/14` (100%, 42% faster), with live warm-daemon dual-word disambiguation on `パンを食べた。` taking just 0.810 s.
- Deterministic field locking and Local Language Mini-Agent with allowlisted public dictionaries (`local_agent/harness.rs`, `local_agent/web_dict.rs`, `remote_llm/spelling.rs`): Offline, even `Qwen3-4B` hallucinates readings for unfamiliar words (`推し活 -> たいしあき`, `눈치 -> メンチ`); even with web lookup results, `Qwen2.5-1.5B` grasped 6/6 meanings yet still copied raw kanji back into the `reading` field on 3/4 Japanese entries. Through `pack.rs`, the engine loads a SHA-256-verified `kind: "harness"` payload (defaulting to 6 built-in allowlisted free public dictionary sources: `jisho_api`, `free_dict_en`, `wiktionary_{en,ja,ko}_rest`, and `tatoeba_examples`), strictly enforcing HTTPS URL templates, `--max-redirs 0` to forbid redirects, a 6 s timeout, query limits of 64 bytes / 4 words, and HTML plus prompt-injection stripping, gated behind `localAgentWebLookup` (default `false`). Upon a dictionary hit, the Rust harness directly locks `reading`, `romaji`, `pronunciation` (IPA), and lenient Japanese romaji `keys` expanded from `japanese-romaji.json`, caches the result in `web_dictionary_cache` with a 30-day TTL (measured at 4.44 ms on repeat lookup), and attaches explicit source attribution.
- Fact-table injection + deterministic validation + brace-free repair GBNF (`local_agent/facts.rs`, `analysis.rs`): Pre-extracts proper nouns, kanji/Korean numerals, zero quantities, and negation polarity via language-pack `fact_rules` and injects them into the sentence translation prompt. Paired with `BRACE_FREE_TRANSLATION_GRAMMAR`—which explicitly forbids `{` / `}` output—and at most 1 round of targeted repair, this lifted `Qwen2.5-1.5B` sentence translation from `7/11` (63.6%) to `11/11` first-pass accuracy (100%, 0 retries), with the live daemon translating `田中さんは駅に行きませんでした。` in just 1.057 s while faithfully preserving `Tanaka` and negation polarity.
- Desktop standalone warm resident inference server (`platform/warm_server.rs`, `platform/desktop.rs`): On desktop, cold-starting `llama-completion-avx2` accounts for 75%–90% (0.8–2.5 s) of total single-token disambiguation latency. `WarmServer` uses lazy startup (spawning no model subprocess at app launch), launching an isolated `llama-server` subprocess on demand upon the first local inference request. It binds exclusively to `127.0.0.1:<ephemeral-port>`, authenticates a random Bearer token passed via a mode-`0600` temporary `--api-key-file` (never exposed in process command-line arguments), enables `--cache-reuse 64` to reuse prefix KV cache, and relies on a background watchdog to cleanly unload and reclaim the process once idle time reaches the TTL (60 s by default, overridable via `TYPOLOGUE_INFERENCE_IDLE_SECS`) or on process exit `Drop`, guaranteeing zero idle memory waste and zero orphan processes.

## 3.4 Three-Tier Offline Speech Pipeline

The speech playback subsystem (`speech.rs`, `platform/desktop_speech.rs`, `platform/linux/speech.rs`, `platform/sherpa/`, `platform/ios/speech.rs`) routes automatically from highest to lowest audio quality and availability:

1. Pack-bundled recorded and pre-synthesized audio (highest priority): Directly plays real course MP3 recordings bundled in the language pack (such as VOA English lessons) or 48 kHz Open JTalk pre-synthesized WAV files (such as Japanese café and introductory dialogues) with zero synthesis latency.
2. Local neural speech (optional extension): Supports local neural TTS through the Sherpa-ONNX backend (for example, Linux has completed clarity verification for Kokoro `jf_alpha` + Open JTalk, filtering constant-silence PCM while preserving Japanese topic-particle reading hints).
3. System offline TTS fallback: Invokes `eSpeak NG` on Linux and native platform TTS bridges on Windows, macOS, Android, and iOS, ensuring that any learner-imported English, Japanese, or Korean text can be spoken offline.

For lifecycle management, switching views or triggering Back immediately aborts any active audio stream and discards late-arriving audio callbacks (including Flutter's discard guard for pending speech replies), preventing stray background playback after returning to the overview screen.

## 3.5 Storage Visualization and Safe Cleanup Transactions

`storage_inventory.rs`, `analysis_cache/retention.rs`, and `compaction.rs` provide fully transparent local storage accounting and tiered cleanup capabilities:

- Six-category breakdown: Aggregates byte usage across language packs, language models, translation models, speech audio, article cache, and other local data, rendering a color-coded proportional segmented bar and legend at the top.
- Per-article cache inventory: Lists the storage footprint of each cached article, supporting per-article pruning, full cache clearing, and one-click analysis cache rebuild. Before cleanup, `estimateAnalysisCleanup` calculates the exact reclaimable bytes and binds `expectedGeneration` to guard against concurrent accidental deletion.
- Failure recovery: If an inventory refresh fails during automatic compaction, the frontend preserves the last known inventory snapshot, displays an explicit Retry button, and restores keyboard focus without interrupting navigation.

![Web widescreen storage management interface](../screenshots/web-storage-wide.png)

![Flutter widescreen storage management interface](../screenshots/flutter-storage-wide.png)

## 3.6 Third-Party Remote LLM APIs, Subscription Sign-In, and Structured Output Pipeline

To let learners opt into high-quality closed-source LLMs while keeping the app local-first, the engine introduces `app/src-tauri/src/remote_llm.rs` and its submodules (`profiles.rs`, `oauth.rs`, `routing.rs`, `spelling.rs`, `wire.rs`, `wire/schema.rs`, `wire/http.rs`, `wire/mobile.rs`), integrates them into feature workflows via `analysis/remote.rs`, `articles/text/remote.rs`, and `contextual_cards/remote.rs`, and exposes 11 strongly typed RPC operations over the shared `EngineBridge`.

### 1. Unified API Profile Management and Credential Isolation (`remote_llm/profiles.rs`, `backup.rs`)

- Multi-protocol and dual-mode authentication: Supports three protocols—`openai_compatible` (OpenAI and compatible gateways), `anthropic`, and `gemini`—and allows each profile to authenticate with either `api_key` or `subscription_oauth` (provider subscription sign-in via both OAuth 2.0 PKCE localhost loopback and Device Code authorization flows).
- Tiered storage and backup security: SQLite strictly separates non-sensitive configuration tables (`remote_provider_profiles`, `task_model_routes`, `task_model_preferences`) from the secrets table (`remote_provider_credentials`). `SELECT` queries derive `credentialStatus` (`configured` / `signed_in` / `expired` / `missing`) and masked `credentialHint` values (such as `sk-...7654`) directly at the database layer so the frontend can never read raw API keys or OAuth tokens. Portable ZIP backups (`backup.rs`) export only non-sensitive profiles and model routes, never writing keys or tokens into backup archives.
- Endpoint security validation: All API URLs and OAuth endpoints pass through `validate_url`, permitting only `https://` or explicit localhost loopback (`http://127.0.0.1` / `localhost` / `[::1]`) while rejecting credentials embedded in query parameters or illegal control characters. Desktop HTTP requests (`wire/http.rs`) pipe configuration and `Authorization` / `x-api-key` headers to `curl` over `stdin` so secrets never leak into process command-line arguments; Android and iOS reuse native TLS networking stacks via `MobileHost.kt` and `network.m`, respectively.

![Web article analysis settings and remote profile summary](../screenshots/web-analysis-settings-wide.png)

![Web remote API profiles list](../screenshots/web-api-profiles-wide.png)

![Flutter remote API profiles list](../screenshots/flutter-api-profiles-wide.png)

### 2. Mandatory Grammar-Constrained Structured Output and Reasoning Suppression (`remote_llm/wire.rs`, `wire/schema.rs`)

All remote calls prohibit free-form prose responses, binding strict JSON Schemas (`additionalProperties: false` with every key required) alongside output token caps, and defaulting `reasoningControl` to `off` so reasoning-capable remote models do not spend extended time thinking and disrupt reading flow:

| Protocol | Grammar-Constrained Structured Output Mechanism | Reasoning Depth Control (default `off` -> `minimal` / `low` / `medium` / `high`) |
| --- | --- | --- |
| `openai_compatible` | `response_format: { type: "json_schema", json_schema: { name, strict: true, schema } }` | `off` maps to `reasoning_effort: "none"`; other levels pass through `minimal` / `low` / `medium` / `high`, accompanied by `max_completion_tokens` |
| `anthropic` | Mandatory `tools` declaration + `tool_choice: { type: "tool", name }` to enforce strict JSON, filtering out `thinking` / `redacted_thinking` blocks | `off` disables extended thinking; other levels configure proportional bounded `thinking.budget_tokens` |
| `gemini` | `generationConfig.responseMimeType: "application/json"` + OpenAPI-converted `responseSchema` | `off` sets `thinkingConfig.thinkingBudget: 0`; other levels map to bounded budgets |

The editor's built-in Test Connection button (`testRemoteProviderProfile`) sends a lightweight `connection_probe` schema to the selected model (requiring only `{"ok": true}` with `max_tokens` capped at 32), verifying network connectivity, authentication credentials, and server-side structured-grammar enforcement simultaneously, while displaying end-to-end round-trip latency.

![Web API profile editor and structured connection verification](../screenshots/web-api-profile-editor-wide.png)

![Flutter API profile editor and structured connection verification](../screenshots/flutter-api-profile-editor-wide.png)

### 3. Per-Scenario Model Routing Across Five Tasks, Graceful Fallback, and Unfamiliar-Word Spelling Resolution (`routing.rs`, `spelling.rs`)

The engine splits all LLM capabilities into 5 independently configurable task routes (persisted in `task_model_routes`), allowing learners to assign either local mode or any enabled remote profile to each scenario, with per-scenario overrides for model ID and reasoning depth:

- `sentenceTranslation` (Sentence Translation): Remote models return `{"translation"}`, which goes through the same deterministic numeric, date, and physical-unit validator.
- `articleSummary` (Article Summary): Remote models return `{"summary", "citations", "translations"}`, preserving 1-based evidence line citations and translations across multiple reference languages.
- `contextualAnalysis` (Contextual Words and Grammar): Remote models return `{"wordSelections", "grammarNotes"}`, reusing entry allowlists and exact half-open token-span anchor validation.
- `segmentationTokenization` (Structured Segmentation and Tokenization): Remote models return `{"sentences": [{"text", "speaker", "units": [{"text", "reading", "romaji", "pronunciation"}]}]}`, verified to concatenate back verbatim to the original source text.
- `wordSpelling` (Unfamiliar-Word Spelling and Reading): Triggered on demand via `resolveWordSpelling`, returning `{"reading", "romaji", "pronunciation", "keys", "gloss"}` and cached in `word_spelling_cache` keyed by `(language, surface, reading_hint, reference_language, provider_fingerprint)` so the right-hand Words panel on the study screen can immediately display readings, key hints, and concise glosses.

The global `fallbackToLocal` switch is enabled by default: whenever a remote call encounters offline connectivity, expired credentials, timeouts, rate limits, or structured-schema validation failures, the engine falls back transparently to its local counterpart (local dictionary, tokenizer, dedicated translation model, or local GGUF model) without interrupting ongoing typing study.

![Web per-scenario model routing interface](../screenshots/web-model-routing-wide.png)

![Flutter per-scenario model routing interface](../screenshots/flutter-model-routing-wide.png)
