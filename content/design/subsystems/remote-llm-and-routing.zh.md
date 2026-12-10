# 远端 LLM 提供方、文法约束输出与按任务模型路由

## 1. 产品目标与隐私边界

Typologue 始终坚持本地优先：阅读、打字、词典、内置语法目录、本地朗读以及本地 GGUF / OPUS-MT 运行时均可完全离线运行，不依赖任何 Typologue 后端服务器，也不包含用户账号或遥测数据。希望使用更高质量闭源模型或云端模型的学习者，可以自主选择在客户端中直接配置第三方 LLM API 配置，或登录受支持的提供方订阅服务。

- 仅限客户端直连提供方：Rust 引擎直接与学习者配置的 HTTPS 端点通信（或在接入 Ollama、vLLM 等本地 OpenAI 兼容网关时，允许连接回环地址 `http://127.0.0.1` / `http://localhost`）。指向非回环主机的明文 `http://` 连接会被拒绝。
- 最小化受限请求载荷：每次远端调用仅发送当前任务所需的精确受限文本与候选依据（单个句子、限定范围的课文节选，或附带局部语境的单个生词）。练习记录、进度检查点、收藏内容与个人笔记绝不会上传或同步。
- 密钥隔离保护：API 密钥与 OAuth 订阅令牌保存在本地受保护的凭证存储中（`remote_provider_credentials`，在支持的系统上优先使用操作系统钥匙串，否则使用受限本地存储）。原始凭证在界面中仅可写入，保存后绝不完整回显，且不包含在可移植备份 ZIP 压缩包中。

## 2. 统一 API 配置管理

单一配置管理入口（`设置 -> 课文解读 -> 远端 API 配置`）统一管理所有第三方提供方配置，学习者只需配置一次凭证、接口地址、模型列表与思考深度控制，即可在全部 LLM 辅助场景中复用。

### 2.1 配置数据结构（`RemoteProviderProfile`）

| 字段 | 类型 | 约束与行为 |
| --- | --- | --- |
| `id` | `string` | 稳定的不透明配置 ID（`uuid` 或经过规范化处理的短标识）。 |
| `name` | `string` | 非空用户标签（例如 `OpenAI`、`Anthropic`、`Gemini`、`DeepSeek`），最多 80 个字符。 |
| `protocol` | `"openai_compatible" \| "anthropic" \| "gemini"` | 选择线协议格式、鉴权请求头、文法约束结构化输出语法以及思考抑制参数。 |
| `authMode` | `"api_key" \| "subscription_oauth"` | 直接通过 API 密钥请求头鉴权，或使用浏览器 OAuth PKCE / 设备码订阅会话鉴权。 |
| `baseUrl` | `string` | 经校验的 HTTPS 基础地址（本地网关允许使用回环 HTTP）。默认值：OpenAI 为 `https://api.openai.com/v1`，Anthropic 为 `https://api.anthropic.com/v1`，Gemini 为 `https://generativelanguage.googleapis.com/v1beta`。 |
| `defaultModel` | `string` | 该配置的非空默认模型标识符（例如 `gpt-5.4-mini`、`claude-sonnet-4-6`、`gemini-2.5-flash`）。 |
| `models` | `string[]` | 已保存或从提供方拉取的模型标识符列表，供按任务模型选择器使用。 |
| `reasoningControl` | `"off" \| "minimal" \| "low" \| "medium" \| "high"` | 默认为 `"off"`。显式抑制远端模型的长耗时思维链推理，以保持低延迟与低 Token 消耗。 |
| `timeoutMs` | `number` | 单次请求超时时间（毫秒），默认 `20000`（允许范围 `5000..120000`）。 |
| `maxOutputTokens` | `number` | 结构化 JSON 输出 Token 上限，默认 `512`（允许范围 `64..4096`，并按任务进一步设限）。 |
| `enabled` | `boolean` | 路由时会跳过已停用的配置；若开启了回退开关，则回退到本地执行。 |
| `credentialStatus` | `"configured" \| "signed_in" \| "expired" \| "missing"` | 返回给界面的只读派生状态。 |
| `credentialHint` | `string \| null` | 非敏感展示提示，例如 `sk-...4f2a` 或订阅账号标识。 |
| `oauthConfig` | `ProviderOAuthConfig \| null` | 订阅登录（`authMode: "subscription_oauth"`）的可选配置，包含 OAuth 客户端 ID、授权地址、令牌地址、设备码地址与权限范围。 |

### 2.2 订阅登录流程（`subscription_oauth`）

当 `authMode` 为 `"subscription_oauth"` 时，引擎支持带 PKCE 的 OAuth 2.0 授权码模式（在 `127.0.0.1` 上启动临时回环回调监听）以及 OAuth 2.0 设备授权模式（`RFC 8628`）：

1. `startProviderSubscriptionAuth` 生成 PKCE 所需的 `code_verifier` / `code_challenge` 与随机 `state`（或发起设备码授权），并返回 `{ authSessionId, mode, authorizeUrl, userCode?, expiresAt }`。
2. 界面在系统浏览器中打开 `authorizeUrl`（或在设备登录模式下展示 `userCode`），并轮询 `pollProviderSubscriptionAuth(authSessionId)`。
3. 授权完成后，引擎使用授权码换取令牌，将 `accessToken`、可选的 `refreshToken` 与 `expiresAt` 写入本地受保护凭证存储，并将 `credentialStatus` 更新为 `"signed_in"`。
4. 每次发起远端调用前，若 `accessToken` 距离过期不足 60 秒且存在 `refreshToken`，引擎会自动刷新令牌；若刷新失败，则将 `credentialStatus` 标记为 `"expired"`，并在界面呈现可操作的重新登录状态。
5. `signOutProviderSubscription(profileId)` 会立即清除已存储的令牌，同时保留配置定义本身，且不会破坏回退路由。

### 2.3 连接与结构化输出探测

`testRemoteProviderProfile(profileId, model?)` 会发送一次最小化的文法约束 JSON Schema 探测请求（`{ "ok": true }`，`maxOutputTokens: 32`，沿用该配置设定的 `reasoningControl`），并校验 HTTP 状态码、JSON 解析结果、严格 Schema 匹配（`ok === true`）以及实测延迟（`latencyMs`）。

## 3. 强制文法约束结构化输出与思考抑制

每次远端 LLM 请求都必须启用提供方原生的文法 / Schema 约束，确保模型仅输出严格合法且只包含必需任务字段的 JSON（不含任何对话性文字、Markdown 代码围栏或前导说明），同时应用所配置的思考抑制策略，避免长时间思考造成的延迟。

### 3.1 线协议适配器

| 协议 | 文法 / Schema 约束 | 思考抑制（`reasoningControl`） |
| --- | --- | --- |
| `openai_compatible` | `response_format: { "type": "json_schema", "json_schema": { "name": "<task>", "strict": true, "schema": <json_schema> } }`，其中每个对象都设置 `"additionalProperties": false`，并将所有键列入 `"required"`。 | 将 `"off"` 映射为 `reasoning_effort: "none"`（或在面向兼容推理端点时省略推理参数 / 发送 `enable_thinking: false`），`"minimal"` -> `"minimal"`，`"low"` / `"medium"` / `"high"` -> 对应的 `reasoning_effort` 值。 |
| `anthropic` | 主方案：`output_config: { "format": { "type": "json_schema", "schema": <json_schema> } }`。面向不支持 `output_config` 端点的回退方案：定义单个工具 `{ "name": "<task>", "input_schema": <json_schema> }` 并设置 `tool_choice: { "type": "tool", "name": "<task>" }`。 | 将 `"off"` 映射为 `thinking: { "type": "disabled" }`；`"minimal"` / `"low"` / `"medium"` / `"high"` -> `{ "type": "enabled", "budget_tokens": 1024 \| 2048 \| 4096 \| 8192 }`。 |
| `gemini` | `generationConfig: { "responseMimeType": "application/json", "responseSchema": <gemini_schema> }`。 | 将 `"off"` 映射为 `thinkingConfig: { "thinkingBudget": 0 }`；`"minimal"` -> `256`；`"low"` -> `1024`；`"medium"` -> `4096`；`"high"` -> `8192`。 |

此外，在展示结果或写入缓存之前，Rust 引擎还会依据对应任务的严格领域不变量，对每一条响应进行二次解析与校验。

### 3.2 按任务划分的最小 JSON Schema

全部五类 LLM 辅助任务均采用严格受限的输出 Schema：

1. 句子翻译（`sentence_translation`，`maxOutputTokens <= 256`）：
   - 输出 Schema：`{ "translation": string }`
   - 领域校验：须通过现有的 `summary_sentence.rs` 校验器，确保完整保留数字、日期、电话号码、星期、相对周次、速率以及物理长度 / 温度 / 质量 / 体积单位。
2. 文章摘要（`article_summary`，`maxOutputTokens <= 512`）：
   - 输出 Schema：`{ "summary": string, "citations": integer[], "translations": [{ "language": string, "text": string }] }`
   - 领域校验：检查单句概览的长度边界、有效范围内的从 1 开始计数的原文行号引用、说话人归属，以及每条参考语言译文中的数字与星期保留情况。
3. 语境词汇与语法笔记（`contextual_analysis`，`maxOutputTokens <= 512`）：
   - 输出 Schema：`{ "wordSelections": [{ "unitIndex": integer, "entryId": string, "note": string }], "grammarNotes": [{ "anchorStart": integer, "anchorEnd": integer, "constructionId": string | null, "form": string, "explanation": string }] }`
   - 领域校验：将 `entryId` 限制在已提供的词典候选条目范围内，要求每个 `unitIndex` 最多对应一个释义，限制 `anchorStart < anchorEnd <= sentence.units.length`，并保留基础词典释义与语法目录说明。
4. 结构化分句分词（`segmentation_tokenization`，`maxOutputTokens <= 2048`）：
   - 输出 Schema：`{ "sentences": [{ "text": string, "speaker": string | null, "units": [{ "text": string, "reading": string | null, "romaji": string | null, "pronunciation": string | null }] }] }`
   - 领域校验：验证句子列表与词元列表均非空，并执行无损字符对齐检查（拼接 `units[].text` 在忽略空白规范化差异后须还原为 `sentence.text`），从而确保模型在导入或重新解析时无法删减、改写或捏造原文。
5. 陌生词拼写、读音与输入按键（`word_spelling`，`maxOutputTokens <= 256`）：
   - 输出 Schema：`{ "reading": string | null, "romaji": string | null, "pronunciation": string | null, "keys": string[], "gloss": string | null }`
   - 领域校验：验证非空且规范化的输入按键序列（与目标语言一致的 ASCII 罗马音 / 假名 / 拉丁字母 / 韩文字母按键序列），拒绝空数组或格式错误的按键数组，并按 `(language, surface, readingHint, referenceLanguage)` 缓存通过校验的条目。

## 4. 按任务模型路由（`TaskModelRoutingConfig`）

学习者可在 `设置 -> 课文解读 -> 模型路由`（`04v_model_routing`）中，为五个场景分别独立选择执行来源：

| 场景键 | 显示名称（中文 / 英文） | 默认本地路由 | 支持的远端覆盖配置 |
| --- | --- | --- | --- |
| `sentenceTranslation` | `句子翻译` / `Sentence translation` | `auto_local`（OPUS-MT -> 本地 LLM） | `{ profileId, model, reasoningControl? }` |
| `articleSummary` | `文章摘要` / `Article summary` | `local_llm` | `{ profileId, model, reasoningControl? }` |
| `contextualAnalysis` | `语境词汇与语法` / `Contextual words and grammar` | `local_llm` | `{ profileId, model, reasoningControl? }` |
| `segmentationTokenization` | `结构化分句分词` / `Structured segmentation & tokenization` | `local_rules`（IPADIC / 语言规则） | `{ profileId, model, reasoningControl? }` |
| `wordSpelling` | `陌生词拼写与读音` / `Unfamiliar word spelling & reading` | `local_dictionary`（资料包词典 / 规则） | `{ profileId, model, reasoningControl? }` |

路由保障机制：

- 全局回退开关 `fallbackToLocal`（默认 `true`）：当设备离线、所选配置被停用或缺少凭证，或者远端请求超时、未通过 Schema 或事实性校验时，引擎会透明回退至本地确定性规则或离线模型路由，绝不阻塞打字练习。
- 独立的缓存标识：`analysis_cache` 的缓存指纹包含 `providerKind`、`profileId`、`model`、`reasoningControl` 与 `schemaVersion`。将某项任务切换至其他配置或模型后，不会返回旧模型的过期输出；切回原配置时，此前缓存的结果仍可复用。
- 删除配置时，引擎会自动将所有引用该 `profileId` 的任务路由重置为其默认本地路由，并向界面上报 `clearedRoutes`。
- 按任务思考深度覆盖：每条路由默认继承所属配置的 `reasoningControl`，也可显式单独覆盖（例如翻译与拼写任务保持 `"off"`，而复杂语法笔记按需设为 `"minimal"`）。

## 5. 验证要求

- 覆盖全部三种线协议适配器（`openai_compatible`、`anthropic`、`gemini`）的单元测试与模拟 HTTP 集成测试，验证精确的 JSON Schema 载荷、思考抑制字段（`reasoning_effort: "none"`、`thinking: { type: "disabled" }`、`thinkingBudget: 0`）、密钥脱敏、非回环明文 HTTP 拒绝以及 OAuth PKCE / 设备码状态流转。
- 覆盖全部五种结构化输出 Schema 的领域校验测试，包括 `segmentation_tokenization` 的无损拼接检查、`word_spelling` 的有效输入按键检查，以及 `sentence_translation` 现有的数字 / 星期 / 物理单位守护规则。
- 在 Web 与 Flutter 双端完成端到端配置增删改查、连接探测、按任务路由持久化、回退至本地行为、备份排除密钥，以及竖屏与宽屏界面检查。
