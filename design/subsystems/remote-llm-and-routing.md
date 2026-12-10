# Remote LLM Providers, Grammar-Constrained Outputs, and Per-Task Model Routing

## 1. Product Goal and Privacy Boundary

Typologue remains local-first: reading, typing, dictionaries, bundled grammar catalogs, local speech, and local GGUF/OPUS-MT runtimes work completely offline with zero Typologue backend servers, user accounts, or telemetry. Learners who want higher-quality closed-source or cloud models can opt in to configure third-party LLM API profiles or sign in to a supported provider subscription directly from the client.

- Direct client-to-provider transport only: the Rust engine communicates directly with the learner-configured HTTPS endpoint (or loopback `http://127.0.0.1` / `http://localhost` for local OpenAI-compatible gateways such as Ollama or vLLM). Plain `http://` to non-loopback hosts is rejected.
- Minimal bounded payloads: every remote call sends only the exact bounded text and candidate evidence required for the active task (one sentence, bounded passage excerpt, or one unfamiliar word with local context). Practice history, checkpoints, favorites, and personal notes are never uploaded or synced.
- Secret isolation: API keys and OAuth subscription tokens stay in local protected credential storage (`remote_provider_credentials`, using OS keychain where available and restricted local storage otherwise). Raw credentials are write-only from the UI, never echoed back in full after save, and excluded from portable backup ZIP archives.

## 2. Unified API Profile Management

A single profile manager (`Settings -> Article Analysis -> Remote API Profiles`) owns all third-party provider configurations so learners configure credentials, endpoints, model lists, and thinking controls once and reuse them across every LLM-assisted scenario.

### 2.1 Profile Schema (`RemoteProviderProfile`)

| Field | Type | Constraints and behavior |
| --- | --- | --- |
| `id` | `string` | Stable opaque profile ID (`uuid` or sanitized slug). |
| `name` | `string` | Non-empty user label (e.g., `OpenAI`, `Anthropic`, `Gemini`, `DeepSeek`), max 80 chars. |
| `protocol` | `"openai_compatible" \| "anthropic" \| "gemini"` | Selects wire framing, auth header, grammar-constrained structured output syntax, and thinking-suppression parameter. |
| `authMode` | `"api_key" \| "subscription_oauth"` | Direct API key header or browser OAuth PKCE / Device-Code subscription session. |
| `baseUrl` | `string` | Validated HTTPS base URL (or loopback HTTP for local gateways). Defaults: OpenAI `https://api.openai.com/v1`, Anthropic `https://api.anthropic.com/v1`, Gemini `https://generativelanguage.googleapis.com/v1beta`. |
| `defaultModel` | `string` | Non-empty default model identifier for this profile (e.g., `gpt-5.4-mini`, `claude-sonnet-4-6`, `gemini-2.5-flash`). |
| `models` | `string[]` | Saved or provider-fetched model identifiers available in per-task selectors. |
| `reasoningControl` | `"off" \| "minimal" \| "low" \| "medium" \| "high"` | Default `"off"`. Explicitly suppresses prolonged remote chain-of-thought reasoning to keep latency and token cost low. |
| `timeoutMs` | `number` | Per-request timeout in milliseconds, default `20000` (bounded `5000..120000`). |
| `maxOutputTokens` | `number` | Upper bound on structured JSON output tokens, default `512` (bounded `64..4096`, further capped per task). |
| `enabled` | `boolean` | Disabled profiles are skipped by routing and fall back to local execution when fallback is enabled. |
| `credentialStatus` | `"configured" \| "signed_in" \| "expired" \| "missing"` | Read-only derived status returned to UI. |
| `credentialHint` | `string \| null` | Non-secret display hint such as `sk-...4f2a` or subscription account label. |
| `oauthConfig` | `ProviderOAuthConfig \| null` | Optional OAuth client ID, authorize URL, token URL, device-code URL, and scopes for subscription sign-in (`authMode: "subscription_oauth"`). |

### 2.2 Subscription Sign-In Flow (`subscription_oauth`)

When `authMode` is `"subscription_oauth"`, the engine supports OAuth 2.0 Authorization Code with PKCE (using an ephemeral loopback callback listener on `127.0.0.1`) and OAuth 2.0 Device Authorization Grant (`RFC 8628`):

1. `startProviderSubscriptionAuth` generates PKCE `code_verifier` / `code_challenge` and random `state` (or initiates a device-code grant) and returns `{ authSessionId, mode, authorizeUrl, userCode?, expiresAt }`.
2. The UI opens `authorizeUrl` in the system browser (or displays `userCode` for device login) and polls `pollProviderSubscriptionAuth(authSessionId)`.
3. On completion, the engine exchanges the authorization code for tokens, stores `accessToken`, optional `refreshToken`, and `expiresAt` in local protected credential storage, and updates `credentialStatus` to `"signed_in"`.
4. Before any remote call, if `accessToken` is within 60 seconds of expiry and `refreshToken` is present, the engine refreshes it automatically; if refresh fails, it marks `credentialStatus: "expired"` and surfaces an actionable re-sign-in state.
5. `signOutProviderSubscription(profileId)` clears stored tokens immediately without deleting the profile definition or breaking fallback routes.

### 2.3 Connection and Structured-Output Probe

`testRemoteProviderProfile(profileId, model?)` sends a minimal grammar-constrained JSON-schema probe (`{ "ok": true }`, `maxOutputTokens: 32`, using the profile's configured `reasoningControl`) and verifies HTTP status, JSON parsing, strict schema match (`ok === true`), and measured latency (`latencyMs`).

## 3. Mandatory Grammar-Constrained Structured Outputs and Thinking Suppression

Every remote LLM request MUST enforce provider-native grammar/schema constraints so the model emits strictly valid JSON containing only required task fields (zero conversational prose, markdown fences, or preamble) and applies the configured reasoning suppression to avoid prolonged thinking delays.

### 3.1 Wire Protocol Adapters

| Protocol | Grammar / Schema Constraint | Reasoning Suppression (`reasoningControl`) |
| --- | --- | --- |
| `openai_compatible` | `response_format: { "type": "json_schema", "json_schema": { "name": "<task>", "strict": true, "schema": <json_schema> } }` where every object sets `"additionalProperties": false` and lists all keys in `"required"`. | Maps `"off"` -> `reasoning_effort: "none"` (or omits reasoning / sends `enable_thinking: false` when targeting compatible reasoning endpoints), `"minimal"` -> `"minimal"`, `"low"` / `"medium"` / `"high"` -> matching `reasoning_effort`. |
| `anthropic` | Primary: `output_config: { "format": { "type": "json_schema", "schema": <json_schema> } }`. Fallback for endpoints lacking `output_config`: single tool definition `{ "name": "<task>", "input_schema": <json_schema> }` with `tool_choice: { "type": "tool", "name": "<task>" }`. | Maps `"off"` -> `thinking: { "type": "disabled" }`; `"minimal"` / `"low"` / `"medium"` / `"high"` -> `{ "type": "enabled", "budget_tokens": 1024 \| 2048 \| 4096 \| 8192 }`. |
| `gemini` | `generationConfig: { "responseMimeType": "application/json", "responseSchema": <gemini_schema> }`. | Maps `"off"` -> `thinkingConfig: { "thinkingBudget": 0 }`; `"minimal"` -> `256`; `"low"` -> `1024`; `"medium"` -> `4096`; `"high"` -> `8192`. |

Every response is additionally parsed and validated by the Rust engine against the task's strict domain invariants before display or cache commit.

### 3.2 Task-Specific Minimal JSON Schemas

All five LLM-assisted tasks use tightly bounded output schemas:

1. Sentence Translation (`sentence_translation`, `maxOutputTokens <= 256`):
   - Output schema: `{ "translation": string }`
   - Domain validation: passes the existing `summary_sentence.rs` validator preserving numerals, dates, phone numbers, weekdays, relative weeks, speed rates, and physical length/temperature/mass/volume units.
2. Article Summary (`article_summary`, `maxOutputTokens <= 512`):
   - Output schema: `{ "summary": string, "citations": integer[], "translations": [{ "language": string, "text": string }] }`
   - Domain validation: checks single-sentence overview bounds, in-range 1-based source line citations, speaker attribution, and numeral/weekday preservation on every reference translation.
3. Contextual Word and Grammar Notes (`contextual_analysis`, `maxOutputTokens <= 512`):
   - Output schema: `{ "wordSelections": [{ "unitIndex": integer, "entryId": string, "note": string }], "grammarNotes": [{ "anchorStart": integer, "anchorEnd": integer, "constructionId": string | null, "form": string, "explanation": string }] }`
   - Domain validation: constrains `entryId` to supplied dictionary candidates, enforces at most one sense per `unitIndex`, bounds `anchorStart < anchorEnd <= sentence.units.length`, and preserves base dictionary definitions and catalog explanations.
4. Structured Sentence Segmentation and Tokenization (`segmentation_tokenization`, `maxOutputTokens <= 2048`):
   - Output schema: `{ "sentences": [{ "text": string, "speaker": string | null, "units": [{ "text": string, "reading": string | null, "romaji": string | null, "pronunciation": string | null }] }] }`
   - Domain validation: verifies non-empty sentence and unit lists and checks lossless character alignment (concatenating `units[].text` reproduces `sentence.text` modulo whitespace normalization) so the model cannot drop, paraphrase, or hallucinate source text during import or re-parsing.
5. Unfamiliar Word Spelling, Reading, and Typing Keys (`word_spelling`, `maxOutputTokens <= 256`):
   - Output schema: `{ "reading": string | null, "romaji": string | null, "pronunciation": string | null, "keys": string[], "gloss": string | null }`
   - Domain validation: validates non-empty normalized typing keys (ASCII romaji/kana/Latin/Hangul typing sequences consistent with the target language), rejects empty or malformed key arrays, and caches verified entries per `(language, surface, readingHint, referenceLanguage)`.

## 4. Per-Task Model Routing (`TaskModelRoutingConfig`)

Learners independently select the execution source for each of the five scenarios in `Settings -> Article Analysis -> Model Routing` (`04v_model_routing`):

| Scenario Key | Display Label (ZH / EN) | Default Local Route | Supported Remote Override |
| --- | --- | --- | --- |
| `sentenceTranslation` | `句子翻译` / `Sentence translation` | `auto_local` (OPUS-MT -> local LLM) | `{ profileId, model, reasoningControl? }` |
| `articleSummary` | `文章摘要` / `Article summary` | `local_llm` | `{ profileId, model, reasoningControl? }` |
| `contextualAnalysis` | `语境词汇与语法` / `Contextual words and grammar` | `local_llm` | `{ profileId, model, reasoningControl? }` |
| `segmentationTokenization` | `结构化分句分词` / `Structured segmentation & tokenization` | `local_rules` (IPADIC / language rules) | `{ profileId, model, reasoningControl? }` |
| `wordSpelling` | `陌生词拼写与读音` / `Unfamiliar word spelling & reading` | `local_dictionary` (pack dictionary / rules) | `{ profileId, model, reasoningControl? }` |

Routing guarantees:

- Global fallback switch `fallbackToLocal` (default `true`): when offline, when a profile is disabled or missing credentials, or when a remote request times out or fails schema/factual validation, the engine transparently falls back to the local deterministic or offline model route without blocking typing.
- Distinct cache identity: `analysis_cache` includes `providerKind`, `profileId`, `model`, `reasoningControl`, and `schemaVersion` in the cache fingerprint. Switching a task to a different profile or model never serves stale outputs from a different model, while previously cached outputs remain reusable when switching back.
- Deleting a profile automatically resets any task route referencing that `profileId` back to its default local route and reports `clearedRoutes` to the UI.
- Per-task reasoning override: each route inherits its profile's `reasoningControl` by default and may override it explicitly (e.g., keeping `"off"` for translation/spelling while optionally setting `"minimal"` for complex grammar notes).

## 5. Verification Requirements

- Unit and mock-HTTP integration tests covering all three wire protocol adapters (`openai_compatible`, `anthropic`, `gemini`), verifying exact JSON-schema payloads, reasoning suppression fields (`reasoning_effort: "none"`, `thinking: { type: "disabled" }`, `thinkingBudget: 0`), secret redaction, non-HTTPS non-loopback rejection, and OAuth PKCE/device-code state transitions.
- Domain validation tests for all five structured output schemas, including lossless concatenation checks on `segmentation_tokenization`, valid typing key checks on `word_spelling`, and existing numeral/weekday/physical-unit guards on `sentence_translation`.
- End-to-end profile CRUD, connection probe, per-task routing persistence, fallback-to-local behavior, backup secret exclusion, and portrait/widescreen UI checks in both Web and Flutter frontends.
