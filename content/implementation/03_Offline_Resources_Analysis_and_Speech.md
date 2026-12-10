# Offline Resources, Models, and Speech

Typologue builds and starts without bundled corpora (`Pack::empty`), loading all four offline resource kinds (`LanguagePack`, `LanguageModel`, `TranslationModel`, `SpeechModel`) externally on demand from `typologue-resources`, while also supporting optional user-configured third-party remote LLMs with enforced JSON Schema output.

## Four External Resource Packages and Atomic Installation

`typologue-resources` organizes external packages strictly by language into `language-packs/` (per-language full Language Packs `typologue-lang-<lang>.typopack` and optional per-language Corpus Packs `typologue-corpus-<lang>.typopack`), `language-models/` (GGUF archives), `translation-models/` (Git-LFS-tracked `CTranslate2` INT8 `.tar` archives for `ja-en`, `en-zh-CN`, and `ko-en`), and `speech-models/` (Git-LFS-tracked `Sherpa-ONNX` VITS `.tar` archives for English VCTK and Korean Mimic 3 KSS).

Each Language Pack carries a complete offline SQLite dictionary (`JMdict` / `Tomoshi` / `KANJIDIC2` / `OpenJLPT` for `ja`, `ECDICT` / `WordNet 3.1` / `CMUdict` for `en`, `KRDict` for `ko`), `Tatoeba` sentence pairs, grammar and level catalogs, and script-specific modules (`Lindera` IPADIC morphology and `romaji/japanese-romaji.json` for `ja`). Optional Corpus Packs add graded short lessons, situational dialogues, complete public-domain novels, and `48 kHz` WAV / publisher MP3 audio. The engine (`Pack::open_many`) layers any combination of active per-language packs simultaneously via read-only `ATTACH DATABASE` views and per-pack active markers (`active-packs`).

Under `app/src-tauri/src/resource_install/` (`resource_install.rs`, `releases.rs`, `journal.rs`, `progress.rs`), every archive import runs an interruptible, crash-recoverable transaction:

1. Preflight and compatibility check: Validates the archive manifest, runtime/CPU architecture (`inference/compatibility.rs`), measured `sourceBytes`, and estimated installed bytes.
2. Isolated staging and per-file `SHA-256` verification: Streams payloads into a private staging directory, verifying byte lengths and `SHA-256` digests while reporting progress and permitting cancellation until the final publish commit begins.
3. Fingerprint-isolated versions, leases, and optional file cleanup: Stores releases side by side, holds shared leases on active assets so running packs or models can never be deleted mid-session, explicitly releases registry file locks on completion, and optionally moves or deletes the original archive (verifying file handles and file IDs via `original/windows.rs`, Apple file coordinators, or Android `DocumentsContract`) only after installation commits.

![Web offline resources view](../screenshots/web-resources-wide.png)

![Flutter offline resources view](../screenshots/flutter-resources-wide.png)

## Sub-5 ms Dictionary Lookup, Grammar Matching, and Relations

- Indexed sense and inflection lookup (`pack.rs`, `pack/morphology.rs`): Warm SQLite queries return in under $5\text{ ms}$ (`0.3–1.9 ms` on Linux), resolving English irregular inflections (`booked` -> verb `book:2` alongside `CMUdict` ARPAbet), Japanese conjugated predicates and reading-restricted `JMdict` / `OpenJLPT` entries, and Korean `-고 싶다` / `-지 않다` / `-지 못하다` / `-지 말다` auxiliary verb stems.
- Kanji components and character reference (`kanji.rs`): Combines bundled `KanjiVG` visual radical groups (e.g., `温 = 氵 + 昷`) with `KANJIDIC2` stroke counts, *on*/*kun* readings, and English meanings.
- Grammar matching and relationship views (`grammar_catalog.rs`, `lexical_relations.rs`, `personal/relations.rs`): Combines token-sequence rules and SQLite `FTS5` trigram alias indexes with `WordNet` synsets, `JMdict` / `KRDict` cross-references, and paired grammar contrasts in `Language Elements`.

![Web word detail and accepted variants view](../screenshots/web-word-detail-wide.png)

![Web Language Elements list and detail view](../screenshots/web-elements-list-wide.png)

## Local Model Runtime, Translation Safeguards, and Public Dictionary Lookup

### Asynchronous Scheduling and Numeral/Unit Guards (`analysis/summary_sentence.rs`)

Opening an overview or study view renders packaged or cached data immediately while scheduling background jobs (`lookahead: 1`) into `analysis_cache.rs`. Both newly generated translations and older cached entries are checked against deterministic guards covering numbers, dates, phone numbers, explicit weekdays and relative weeks, speeds (`km/h`, `mph`), lengths (`m`, `km`, `mi`, `ft`, `in`), temperatures (`°C`, `°F`), masses (`g`, `kg`, `oz`), volumes (`mL`, `L`), and dialogue speaker attribution.

### Small-Model Constraints and Lazy Warm Server (`local_agent/`, `platform/warm_server.rs`)

Based on 186 controlled CPU benchmark runs across `Qwen2.5-0.5B`, `Qwen2.5-1.5B`, and `Qwen3-4B` (`Q4_K_M`, see [Local Model Evaluation](../verification/local-llm-harness-and-web-agent-eval.md) and [Text Analysis and Models](../design/analysis-and-models.md)), the engine implements four runtime mechanisms:

- Per-word 1-token GBNF sense selection (`contextual_cards.rs::generate_decomposed`): Replaces monolithic `{"cards":[]}` JSON (where `0.5B` and `1.5B` collapsed to empty output `14/14` times and `MAX_CARDS = 2` capped recall) with per-word `root ::= "1" | ... | "K"` enumerations guided by pack `wsd_cues`, lifting `Qwen2.5-1.5B` to `13/14` (`92.9%`) and `Qwen3-4B` to `14/14` (`100%`), resolving two words in `パンを食べた。` in `0.810 s` warm.
- Pinned dictionary fields and opt-in public dictionary lookup (`local_agent/harness.rs`, `local_agent/web_dict.rs`, `remote_llm/spelling.rs`): Locks `reading`, `romaji`, `IPA`, and expanded lenient `keys` directly in Rust rather than letting small models copy them. When `localAgentWebLookup` is enabled (default `false`), unlisted words or idioms query the pack's `SHA-256`-verified HTTPS allowlist (`Jisho.org`, `Free Dictionary API`, `Wiktionary` REST, `Tatoeba`) with `--max-redirs 0`, a `6 s` timeout, `<= 64`-byte queries, HTML/chat-token stripping, and a 30-day `web_dictionary_cache` (`4.44 ms` warm cache hit).
- Fact checklists and brace-free translation repair (`local_agent/facts.rs`, `analysis.rs`): Pre-extracts proper-noun transliterations, kanji/Hangul numerals, zero quantities, and negation polarity into translation prompts, pairs them with `BRACE_FREE_TRANSLATION_GRAMMAR` (blocking `{` / `}` placeholder leaks), and runs at most one targeted repair pass (`11/11` first-pass accuracy on `Qwen2.5-1.5B`, `1.057 s` warm on `田中さんは駅に行きませんでした。`).
- Lazy warm `llama-server` worker (`platform/warm_server.rs`, `platform/desktop.rs`): Spawns zero model processes at startup; lazily starts an isolated `127.0.0.1` `llama-server` subprocess on first local LLM request with a `0600` temporary `--api-key-file` and `--cache-reuse 64`, and terminates it cleanly after `60 s` idle (`TYPOLOGUE_INFERENCE_IDLE_SECS`) or on `Drop`.

## Three-Tier Offline Speech and Storage Cleanup

- Speech routing (`speech.rs`, `platform/sherpa/`): Automatically prefers packaged lesson `MP3` / `48 kHz` `WAV` recordings, then imported `Sherpa-ONNX` VITS neural voices, and finally OS native offline TTS (`eSpeak NG`, `SAPI`, `say`, `TextToSpeech`, `AVSpeechSynthesizer`), aborting active streams immediately on route changes.
- Storage accounting (`storage_inventory.rs`, `compaction.rs`): Aggregates measured bytes across six categories and per-article caches, computing exact reclaimable space (`estimateAnalysisCleanup`) under `expectedGeneration` guards before slimming or clearing caches.

![Web storage management view](../screenshots/web-storage-wide.png)

![Flutter storage management view](../screenshots/flutter-storage-wide.png)

## Third-Party Remote LLM Profiles, OAuth, and Structured Routing

`app/src-tauri/src/remote_llm.rs` (`profiles.rs`, `oauth.rs`, `routing.rs`, `spelling.rs`, `wire.rs`, `wire/schema.rs`, `wire/http.rs`, `wire/mobile.rs`) exposes 11 typed `EngineBridge` operations for opt-in cloud or local OpenAI-compatible servers:

- Isolated credentials and safe transport: Separates `remote_provider_profiles` / `task_model_routes` from `remote_provider_credentials` (write-only secrets, masked hints like `sk-...7654`, never exported in `.zip` backups), enforces `https://` (or loopback `http://127.0.0.1`), pipes desktop headers to `curl` over `stdin` so keys never appear in `ps`, and supports OAuth 2.0 PKCE loopback and device-code subscription sign-in.

![Web article analysis settings](../screenshots/web-analysis-settings-wide.png)

![Web remote API profiles](../screenshots/web-api-profiles-wide.png)

![Flutter remote API profiles](../screenshots/flutter-api-profiles-wide.png)

- Strict JSON Schema output and thinking suppression: Binds strict schemas (`response_format.json_schema` on `openai_compatible`, JSON schema / forced tool `input_schema` on `anthropic`, `responseSchema` on `gemini`) and defaults `reasoningControl` to `off` (`reasoning_effort: "none"`, `thinking: disabled`, `thinkingBudget: 0`). `testRemoteProviderProfile` runs a 32-token `{"ok": true}` schema probe to verify end-to-end compliance and latency.

![Web API profile editor with verified schema probe](../screenshots/web-api-profile-editor-wide.png)

![Flutter API profile editor with verified schema probe](../screenshots/flutter-api-profile-editor-wide.png)

- Independent five-task routing with automatic local fallback: Routes `sentenceTranslation`, `articleSummary`, `contextualAnalysis`, `segmentationTokenization` (verified lossless character concatenation), and `wordSpelling` independently, falling back transparently to local tools whenever `fallbackToLocal` is enabled.

![Web per-task model routing](../screenshots/web-model-routing-wide.png)

![Flutter per-task model routing](../screenshots/flutter-model-routing-wide.png)
