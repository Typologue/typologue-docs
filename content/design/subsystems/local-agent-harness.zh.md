# 本地语言小 Agent、语言包内置 Harness 与限定范围的公开词典联网检索

## 1. 动机与实证依据

在真实 Linux CPU 硬件上进行的实证评测（[local-llm-harness-and-web-agent-eval.md](../../verification/local-llm-harness-and-web-agent-eval.md)）表明，本地小型 GGUF 模型（`1.5B`–`4B`）的主要瓶颈在于 Harness 架构与词表覆盖度，而非单纯的参数规模：

- 带有空逃生出口（`{"cards":[]}`）的整体式 JSON 解码会导致 `Qwen2.5-1.5B` 在语境词义消歧（WSD）中仅得 `0/14`；而将 WSD 拆分为结合语言包形态句法提示的 1-token GBNF 枚举后，同一个 `1.5B` 模型提升至 `13/14`（`92.9%`），`Qwen3-4B` 提升至 `14/14`（`100%`），同时延迟降低 29%–42%。
- 注入由语言包确定性提取的事实清单（专有名词、书面数字/汉字数字/韩文数字、显式零数量、否定极性），再配合确定性校验器与有界单次修复，可将 `Qwen2.5-1.5B` 的句子翻译事实保真度从 `7/11` 提升至 `11/11`（`100%`），且零重试。
- 面对习语与未登录生词（`鍵をかける`、`猫をかぶる`、`推し活`、`電話を切る`、`눈치`、`ubiquitous`），即便是 `Qwen3-4B` 在离线状态下也会编造读音并按字面误译（`3/6`）；而将本地模型锚定在从白名单免费公开词典（`jisho.org`、`en.wiktionary.org`、`api.dictionaryapi.dev`）拉取的有界证据上后，`Qwen3-4B` 提升至 `6/6`（`100%`），`Qwen2.5-1.5B` 的词义准确率也从 `2/6` 提升至 `5/6`（配合确定性读音锁定后达 `6/6`）。

本规范定义两项紧密衔接的架构升级：（1）将本地模型约束、语境提示、事实核查规则以及提示词/GBNF 模板迁移至带版本号的语言包载荷（`harness/`）；（2）引入按需启用的**本地语言小 Agent**，为其配备严格限定于语言包范围的公开词典与权威语言站点联网检索能力。

## 2. 核心设计原则

- 确定性编排器与微粒度 LLM 决策：本地小型模型（`1.5B`–`4B`）严禁运行开放式 ReAct 工具循环。Rust 引擎掌握完整的确定性状态机（`Local Pack -> Optional Scoped Web Lookup -> Fact/Field Pinning -> Micro-GBNF Call -> Deterministic Verifier -> Bounded 1-Shot Repair -> Cache`），仅在有界语义选择或基于证据的简短文本生成环节调用本地 LLM。
- 确定性字段锁定：已由本地语言包或结构化公开词典响应证实的结构化字段（`reading`、`romaji`、`IPA`、`keys`、`span`、`entryId`、`source`），必须由 Rust Harness 直接锁定，不得交由小型 LLM 重新生成。
- 语言包版本化的 Harness 演进：语言学提示、事实提取模式、分档模型 GBNF 模板及白名单公开词典定义均存放于已签名的 `.typopack` 清单（`kind: "harness"`）中，使 Harness 改进可通过语言包更新下发，无需重新编译应用二进制文件。
- 保护隐私的可选联网边界：离线优先仍是默认行为（`localAgentWebLookup: false`）。仅在学习者主动开启后，小 Agent 才可查询经校验的当前启用语言包所声明的白名单免费公开词典或权威语言站点，且只发送归一化后的目标单词、词元或 2–4 个词元的简短表达（绝不发送整篇课文、用户笔记或学习历史）。

### 2.1 四条 Harness 铁律：机理剖析与实证依据

以下四条不可妥协的约束，直接针对受控 `3 Models x 4 Harnesses` 实验追踪中观察到的失效机理（[local-llm-harness-and-web-agent-eval.md](../../verification/local-llm-harness-and-web-agent-eval.md)）：

1. 通过 1-token 拆分枚举 GBNF（`H1`）消除空逃生出口与 `MAX_CARDS` 上限：在旧版整体式语法（`root ::= "{\"cards\":[" (card ...)? "]}"`）且 `temp = 0` 的条件下，一旦模型输出 `{"cards":[`，贪心解码会比较两条极不对称的路径——立刻输出 `]}` 闭合（仅 2 个 token、零语义风险，且在“仅当注释超出基础释义时才添加”这类保守 SFT 指令下先验概率极高），或是同时解析原始 JSON、精确复制 `[start,end]` 区间、在 12 个候选中选择并撰写未截断的有界注释。对于 `0.5B` 与 `1.5B` 模型，概率质量被分散到多步联合分支后，直接输出 `]}` 在 100% 的情况下成为全局 argmax（`Qwen2.5-0.5B` 与 `Qwen2.5-1.5B` 均为 `0/14` 准确率、`14/14` 空逃生；即便是 `Qwen3-4B` 也出现 `3/14` 空逃生）。此外，`MAX_CARDS = 2` 在包含 5 个目标的句子（3 个语法点 + 2 个多义词）上从数学上就将召回率上限锁死在 40%。将 WSD 拆分为逐词 1-token 枚举（`root ::= "1" | "2" | ... | "K"`）后，全部 logit 预算都集中于候选词义的对比，使 `Qwen2.5-1.5B` 从 `0/14` 提升至 `13/14`（`92.9%`，延迟 `-29.4%`），`Qwen3-4B` 从 `10/14` 提升至 `14/14`（`100.0%`，延迟 `-42.2%`）。确需弃权时，应交由确定性 Rust 编排器决定（跳过无歧义的单义词元，或拒收高熵 logprobs），绝不以贪心空数组作为逃生分支。
2. 对所有已证实的结构化数据强制执行确定性字段锁定：本地小型模型在结构化词汇元数据上存在两类叠加失效——离线时的参数幻觉（`Qwen3-4B` 在离线状态下凭空杜撰 `推し活 -> たいしあき`、在 `電話を切る -> でんをきる` 中漏掉一个假名、给韩语 `눈치` 输出片假名 `メンチ`，并为 `ubiquitous` 捏造 `yūbiqū`），以及即便提供了精确的网络词典证据仍出现的近因表层复读（`Qwen2.5-1.5B` 在 `H3` 下准确理解了 `6/6` 个词义，却在 `3/4` 个日语条目中把汉字表层直接复读进 `reading`，导致联合准确率从 `6/6` 跌至 `2/6`）。由于 `reading`、`romaji`、`IPA`、`keys`、`span` 与 `entryId` 已确定性地存在于当前启用的语言包或结构化公开词典 JSON（`jisho.org`、`api.dictionaryapi.dev`）中，Rust Harness 必须直接锁定这些字段，将本地模型严格限制在语义选择或简明参考语言释义组织上。
3. 结合语言包事实清单注入 + 确定性校验 + 无花括号修复 GBNF（`H2`）：在无辅助单次翻译（`H0`）中，小型模型经常在跨文字专有名词及固有/汉字数字上漂移（`Qwen2.5-1.5B` 将 `田中` 译为 `Tomita`、`美咲` 译为 `Masaki`、韩语 `열세`（13）译为 `three`、`지수` 译为 `I`，仅得 `7/11`；`Qwen2.5-0.5B` 仅得 `2/11`，且在英译中提示下直接输出英语）。预先注入由语言包规则生成的确定性事实清单后，`Qwen2.5-1.5B` 首轮即达 `11/11`（`100%`）且 `0` 次重试（`+36.4 pp`），`Qwen2.5-0.5B` 亦提升至 `11/11`（`+81.8 pp`，经 2 次修复）。此外，追踪排查发现 `Qwen3-4B` 在修复轮次中会泄漏字面花括号模板占位符（`{name}`、`{普里亚}`）；在翻译 GBNF 字符类（`[^"{}\\\r\n\x00-\x1f]`）中排除 `{` 与 `}`，即可以零运行时开销彻底消除模板泄漏。
4. 用常驻热推理工作进程（`60 s` 空闲自动卸载）替代每次调用冷启动进程：每次请求重新拉起一个 `llama-completion-avx2` 子进程，仅在二进制启动、`1.1–2.5 GB` GGUF 内存映射以及 KV/线程初始化上就要消耗约 `0.8–2.5 s`——在一次 1-token WSD 微调用中占去 75%–90% 的端到端耗时（`1.5B` 冷启动 `1.68 s`，`4B` 冷启动 `4.24 s`）。由于拆分后的 `H1` 会对句中每个多义词发起一次微调用，保持一个支持句前缀 KV 复用且具备 `60 s` 空闲自动释放内存机制的本地热工作进程，可将单次逐词 WSD 压缩至 `~0.15 s`（`1.5B`）/ `~0.4 s`（`4B`），实现约 `10x` 加速，同时在学习者停止触发解读后完整回收全部内存。

## 3. 语言包内置 Harness 资产（`.typopack` 中的 `harness/`）

语言包清单（`manifest.json`）新增可选的 `kind: "harness"` 资产族，与 `dictionary`、`grammar`、`romaji`、`voice` 一同接受字节大小与 SHA-256 校验：

```text
pack/
└── harness/
    ├── manifest.json         # Schema version, compatible engine min/max, digest
    ├── model-profiles.json   # Chat templates, capability tiers (1.5B / 4B), budgets
    ├── wsd-cues.json         # Declarative POS, inflection & collocation cue rules
    ├── fact-rules.json       # Entity, numeral, zero-quantity, unit & polarity extractors
    ├── prompt-gbnf.json      # Per-task decomposed prompt & GBNF templates per tier
    └── web-sources.json      # Signed allowlist of free public dictionaries & language sites
```

### 3.1 `model-profiles.json`：模型家族模板与分档策略

取代写死的 Qwen `<|im_start|>` 对话封装格式以及固定的 `n_threads = 2` 线程策略：

- 对话模板注册表：根据 GGUF 元数据（`general.architecture` / `tokenizer.chat_template`）识别模型家族，并映射到精确的对话封装格式（`chatml`、`gemma`、`llama3`、`phi` 或 GGUF 内嵌模板）。
- 能力分档：
  - `sub_1b`（`< 1.0B`，如 `Qwen2.5-0.5B`）：禁用语境 WSD 与开放联网小 Agent 释义组织；仅允许在 `OPUS-MT` 之后作为旧版回退路径，且必须经过事实校验器。
  - `compact_2b`（`1.0B`–`2.5B`，如 `Qwen2.5-1.5B`）：**移动/笔记本默认档位**；启用 `H1` 1-token WSD、`H2` 事实清单翻译与修复，以及带强制确定性读音锁定的 `H3` 联网证据释义组织。
  - `standard_4b`（`3.0B`–`8.0B`，如 `Qwen3-4B`）：**桌面高质量档位**；启用完整 `H1`/`H2`/`H3` 能力，外加简短语法语境注释与课文概览。
- 线程与生命周期策略：在桌面端选择 `clamp(physical_cores / 2, 2, 6)` 线程，并绑定至支持空闲自动卸载的热运行器（`60 s` TTL），不再按句冷启动进程。

### 3.2 `wsd-cues.json`：声明式形态句法与搭配规则

将写死在 Rust 中的启发式规则（`app/src-tauri/src/contextual_cards.rs`）迁移为带版本号的语言包数据：

- 作用于已锁定词元（`surface`、`lemma`、`pos`、`reading`、`adjacentConstructionId`）的声明式匹配规则：
  - 示例（`ja`）：`constructionId == "typologue-japanese-constructions:benefactive-te-kureru"` -> 优先选择 `jmdict:1269130:3`，并附加提示 `"Auxiliary verb after て-form expressing a favor"`。
  - 示例（`ja`）：相邻 `鍵` + `を` + 词元 `掛ける` -> 优先选择 `jmdict:1207610:10`，并附加搭配查询 `"鍵をかける"`。
  - 示例（`en`）：前置 `do|does|did` + `not` -> 将候选词义池过滤为动词词义，并附加提示 `"Main verb negated by do/does/did not"`。
  - 示例（`ko`）：构式 `-고 싶다` / `-지 못하다` / `-지 말다` -> 优先选择动词词干而非同形名词（`사고`、`가지`），并附加构式提示。
- 每条规则可输出可选的确定性词义覆盖，或输出一条不超过 `80` 个字符的精简英文/参考语言提示，注入 `H1` 1-token WSD 提示词中。

### 3.3 `fact-rules.json`：事实清单提取与确定性校验

以语言包托管的分语种规则扩展 `analysis/summary_sentence.rs`：

- 数词与量词词表：将日语汉字数字（`一`..`十`、`百`、`千` + 量词 `冊`/`人`/`本`）、韩语固有数词与汉字数词（`한`/`두`/`세`/`열세` + 量词 `권`/`명`）以及显式零极性构式（`一冊も...ない`、`한 권도...않다`、`none` / `no ...`）映射为规范数值不变量（`{ value: 13 }`、`{ value: 0, scope: "second_clause" }`）。
- 专有名词转写与音译词典：为内置课文以及常见日/韩/英人名与姓氏提供规范名称映射（`田中 -> Tanaka`、`美咲 -> Misaki`、`지수 -> Jisu`、`Mina -> 米娜`），避免小型模型将其替换为毫不相干的名字（`Tomita`、`Masaki`、`Takahashi`）。
- 修复安全 GBNF：翻译 GBNF 显式排除 `{`、`}`、`\r`、`\n` 及控制字节（`[^"{}\\\r\n\x00-\x1f]{2,240}`），确保修复轮次绝不输出 `{name}` 或 `{普里亚}` 等模板占位符。

### 3.4 `prompt-gbnf.json`：拆分式微 Harness 契约

定义取代整体式 JSON 载荷的按任务微调用契约：

1. `wsd_select`（`1-token enum`）：输入 = 句子 + 目标单词 + 语言包提示 + 编号词义 `1..K`；GBNF = `root ::= "1" | "2" | ... | "<K>"`。按每个多义实词分别执行（消除 `MAX_CARDS = 2` 上限）。
2. `grammar_note`（限定单句）：输入 = 句子 + 匹配到的构式区间 + 目录基础讲解；GBNF = 不含 `{`/`}` 且无未完结尾部标点的有界单句。
3. `sentence_translate` + `sentence_repair`：输入 = 原句 + 事实清单；GBNF = 无花括号 JSON 字符串；仅在确定性校验失败时触发至多 1 次修复调用。
4. `word_spelling_gloss`：输入 = 句子 + 表达 + 已锁定的本地/网络词典证据；`reading`/`IPA`/`keys` 由语言包/网络来源与 `romaji/japanese-romaji.json` 确定性锁定，本地模型仅需使用学习者的参考语言生成一句贴合语境的简明释义。

### 3.5 常驻热推理生命周期（桌面子进程与移动端线程）

Typologue 严禁在应用启动时预加载 GB 级别的 GGUF 权重（纯阅读、内置课文、已缓存结果以及远端 API 路由均保持零 LLM 内存占用）：

- 桌面端（`Linux`、`Windows`、`macOS`）：采用**独立受管子进程**（`llama-server` / `llama-server-avx2`），仅在首次发起本地 LLM 请求时按需惰性拉起，严格绑定至 `127.0.0.1:<ephemeral_port>`，并启用临时随机 Bearer API 密钥、KV 前缀复用（`--cache-reuse`）以及 `--parallel 1`。使用独立子进程可实现崩溃隔离（损坏的 GGUF 或 GGML 故障绝不会导致打字主应用崩溃）、干净的单任务取消以及退出时由操作系统 100% 回收 RSS 内存。后台看门狗会在空闲超过 `desktopIdleUnloadSeconds`（默认 `60 s`，可通过 `TYPOLOGUE_INFERENCE_IDLE_SECS` 覆盖）后自动终止子进程；父进程退出保护机制（Linux 上的 `PR_SET_PDEATHSIG`、Windows 上的 Job Object 以及全平台的 `Drop` 终止）确保零孤儿进程。若环境中仅存在 `llama-completion`（旧版安装包或测试工具集），平台将透明回退至单次调用的 `llama-completion`。
- 移动端（`Android`、`iOS` / `iPadOS`）：由于 iOS 禁止拉起任意外部可执行文件，Android 也限制执行应用原生库之外的可执行程序，移动端宿主维护一条**专用进程内工作线程**来持有 `llama_model` / `llama_context`，在首次需要本地 LLM 时惰性启动，并在触发 `mobileIdleUnloadSeconds`（默认 `30 s`）、应用退入后台生命周期切换（`inactive` / `paused`）或系统内存压力通知（`onTrimMemory` / `didReceiveMemoryWarning`）时立即卸载。

## 4. 本地语言小 Agent 与语言包限定范围联网检索（`web-sources.json`）

```mermaid
flowchart TD
  Req["Study / Import / Lookup Request"] --> Local["1. Local Pack Lookup (Dictionary, Grammar, Romaji, wsd-cues)"]
  Local --> Check{"Sufficient local evidence?"}
  Check -- "Yes (Offline Default)" --> Pin["3. Deterministic Field & Fact Pinning"]
  Check -- "No (Idiom / OOV / Low Margin) AND opt-in Web Enabled" --> Cache{"2a. web_dictionary_cache hit?"}
  Cache -- "Hit" --> Pin
  Cache -- "Miss" --> Allow["2b. Match pack/harness/web-sources.json allowlist"]
  Allow --> Fetch["2c. HTTPS Fetch (Word/Phrase Only, <=256 KiB, 6s Timeout)"]
  Fetch --> Sanitize["2d. JSON/HTML Parser & Plain-Text Sanitizer (<=600 chars)"]
  Sanitize --> StoreCache["Store in SQLite web_dictionary_cache (with Source Attribution)"]
  StoreCache --> Pin
  Pin --> LLM["4. Local GGUF Micro-GBNF Call (1-Token WSD / Grounded Gloss / Fact-Guided Translation)"]
  LLM --> Verify{"5. Deterministic Verifier"}
  Verify -- "Pass" --> Done["Commit to analysis_cache / word_spelling_cache"]
  Verify -- "Fail (Attempt 1)" --> Repair["6. Bounded 1-Shot Targeted Repair"]
  Repair --> Verify2{"Re-verify"}
  Verify2 -- "Pass" --> Done
  Verify2 -- "Fail" --> Fallback["Graceful Fallback to Deterministic Local/Web Base Card"]
```

### 4.1 语言包签名白名单结构（`harness/web-sources.json`）

本地语言小 Agent 只能访问在经 SHA-256 校验的当前启用 `.typopack` 清单中声明的来源。系统不会将请求重定向至任意网络域名，凡是目标主机不在白名单内的重定向均会被引擎直接拒绝。

首批经验证的免费公开来源（`zero API key`、`HTTPS-only`，开放/免费词典或权威语言站点）：

| 来源 ID | 适用语言 | 允许的主机与路径前缀 | 响应格式 | 界面展示的许可/署名 |
| --- | --- | --- | --- | --- |
| `jisho_api` | `ja` | `https://jisho.org/api/v1/search/words` | JSON（JMdict / KANJIDIC） | `Jisho.org (JMdict / EDRDG)` |
| `free_dict_en` | `en` | `https://api.dictionaryapi.dev/api/v2/entries/en/` | JSON（源自 Wiktionary + IPA） | `Free Dictionary API (CC BY-SA)` |
| `wiktionary_en_rest` | `ja`、`en`、`ko` | `https://en.wiktionary.org/api/rest_v1/page/definition/` | Wikimedia REST JSON | `Wiktionary (CC BY-SA 4.0)` |
| `wiktionary_ja_rest` | `ja` | `https://ja.wiktionary.org/api/rest_v1/page/definition/` | Wikimedia REST JSON | `Wiktionary (CC BY-SA 4.0)` |
| `wiktionary_ko_rest` | `ko` | `https://ko.wiktionary.org/api/rest_v1/page/definition/` | Wikimedia REST JSON | `Wiktionary (CC BY-SA 4.0)` |
| `tatoeba_examples` | `ja`、`en`、`ko` | `https://tatoeba.org/en/api_v0/search` | JSON（对齐双语例句） | `Tatoeba (CC BY 2.0 FR)` |
| `krdict_public` | `ko` | `https://krdict.korean.go.kr/` | 公开词典查询（启用时） | `NIKL KRDict (CC BY-SA 2.0 KR)` |

### 4.2 触发策略（本地优先，严格有界）

仅当 `settings.analysis.localAgentWebLookup` 为 `true`（默认 `false`）时，小 Agent 才会在以下三种确定性触发条件下调用白名单联网检索：

1. 未登录词/本地词条缺失：本地语言包词典对某个实词返回零条结果（例如 `推し活` 等现代新词、外来词、专有名词或生僻英/韩语词元）。
2. 多词习语/搭配触发：语言包提示规则（`wsd-cues.json`）或相邻的动词 + 宾语/助词窗口检测到潜在习语表达（`鍵をかける`、`電話を切る`、`猫をかぶる`、`break the ice`、`발이 넓다`），且本地单词元词义中未收录。
3. 学习者显式查词（`resolveWordSpelling`）：学习者对某个生词点击“获取拼写与读音”，该任务路由配置为本地（`local_dictionary` / `local_llm`），且本地语言包覆盖不完整。

### 4.3 安全、隐私、缓存与界面控制

- 查询最小化：出站请求仅包含单个归一化后的单词、词元或 2–4 个词元的搭配（`<= 64` UTF-8 字节），彻底剥离上下文学习句子、用户名或课文元数据。
- 提示词注入净化：拉取的词典载荷均经严格的结构化 JSON 提取器解析（绝不向 LLM 传入原始 HTML），清除标记标签、控制字符及角色标记（`<|im_start|>`、`<|im_end|>`、`System:`、`Assistant:`），并将单次查询证据上限控制在 `600` 个字符以内。
- 离线缓存与来源溯源：通过校验的查询结果持久化至可清理的 SQLite 缓存表 `web_dictionary_cache(source_id, language, query, reading, pronunciation, definitions_json, fetched_at, expires_at)`（在存储管理中计入可清理缓存，排除在便携备份 ZIP 之外，TTL 为 30 天）。界面中的单词卡片会显示明确的来源徽章（例如 `Jisho.org` / `Wiktionary`）。
- 设置集成：在 `设置 -> 课文解读`（`04j_analysis_settings`）中新增单一开关 `本地模型联网查词典`（`llm.local_agent.web_lookup`，默认 `false`），复用既有的零解释性微文案行样式，并在 `资源 -> 语言包 -> 管理` 中提供一份可查看的只读列表，展示当前启用语言包白名单中的公开词典来源。

## 5. 分阶段实施计划

1. 阶段 1：运行时与拆分式离线 Harness（`H1` + `H2`）：
   - 在 `platform/desktop.rs` 与移动端推理桥接层中新增空闲自动卸载的本地热推理运行器（`60 s` TTL）以及 GGUF 对话模板检测。
   - 重构 `contextual_cards.rs`，对每个多义实词执行拆分式 1-token GBNF WSD（`H1`，取消 `MAX_CARDS = 2` 上限）；升级 `analysis/summary_sentence.rs`，接入 `H2` 事实清单注入、无花括号翻译 GBNF 及单次定向修复。
2. 阶段 2：语言包内置 Harness 载荷（`pack/harness/`）：
   - 在 `pack.rs` 与语言包构建器（`resources/`）中新增 `kind: "harness"`，将 `wsd-cues.json`、`fact-rules.json`、`model-profiles.json`、`prompt-gbnf.json` 与 `web-sources.json` 迁入 `starter-r38` / `expanded-r38`，附带 SHA-256 校验，并为 `<= r37` 的旧版语言包提供安全回退至内置默认配置的机制。
3. 阶段 3：本地语言小 Agent 限定范围联网检索（`H3`）：
   - 实现 `local_agent/web_dict.rs`（白名单强制器、仅限 HTTPS、`jisho.org` / `dictionaryapi.dev` / Wikimedia REST / `tatoeba.org` 解析器、净化器、`web_dictionary_cache`），在 `remote_llm/spelling.rs` 与 `contextual_cards.rs` 中落地确定性读音/IPA/罗马音锁定，并在 Web 与 Flutter 双端前端中接入 `localAgentWebLookup` 设置开关。
4. 阶段 4：回归与验证：
   - 在 `Qwen2.5-1.5B` 与 `Qwen3-4B` 上运行完整自动化基准套件（`H1`/`H2`/`H3`），验证 WSD `>= 90%`、翻译事实保真度 `>= 95%`、未登录词读音锁定 `100%`、零非白名单出站请求，以及在 `localAgentWebLookup` 关闭或断网时完整优雅回退至离线模式。

## 6. 可量化验收标准

在将本规范标记为已实现之前，以下每项标准均须通过自动化验证：

| 编号 | 领域 | 必需的可量化门禁 | 验证方式 |
| --- | --- | --- | --- |
| `A1` | 语言包内置 Harness（`kind: "harness"`） | `Pack` 可从 `.typopack` 加载并对可选的 `harness/*.json` 载荷执行 SHA-256 校验，拒绝哈希被篡改或格式非法的 JSON，并对 `<= r37` 的语言包干净回退至内置默认值，且所有既有语言包测试零回归。 | Rust 单元测试与集成测试（`local_agent::harness` + `pack.rs`） |
| `A2` | 常驻热推理桌面工作进程 | 守护进程启动时零模型进程拉起；首次本地 LLM 调用在 `127.0.0.1` 上以临时鉴权令牌惰性启动 `llama-server`；`Qwen2.5-1.5B` 热态重复 1-token WSD 耗时 `< 0.6 s`（较冷启动加速 >= 3 倍）；子进程在 `idle_ttl + 2 s` 内以及守护进程关闭时自动退出，零孤儿 PID；仅含 `llama-completion` 的旧版回退路径持续通过所有既有测试。 | Rust 单元测试 + 真实 `llama-server` + `Qwen2.5-1.5B` 基准测试 |
| `A3` | 拆分式 1-Token WSD（`H1`） | 逐词 1-token 枚举 GBNF 彻底消除 `{"cards":[]}` 坍塌与 `MAX_CARDS = 2` 上限；在 14 词多语种基准套件上，真实 `Qwen2.5-1.5B` 达到 `>= 90%`（`>= 13/14`），`Qwen3-4B` 达到 `>= 95%`（`14/14`）。 | 针对 `typologue-daemon` 的真实本地模型端到端测试 |
| `A4` | 事实清单翻译与无花括号修复（`H2`） | 翻译 GBNF 排除 `{` 与 `}`；确定性事实清单提取 + 校验器 + 单次定向修复在 11 句基准套件上使 `Qwen2.5-1.5B` 与 `Qwen3-4B` 均达到 `>= 95%` 事实保真度，且零模板花括号泄漏。 | Rust 单元测试（`local_agent::facts`）+ 真实本地模型翻译端到端测试 |
| `A5` | 语言包限定公开词典白名单与沙箱（`H3`） | 非 HTTPS 网址、非白名单主机、跳出白名单的重定向、超限响应（`> 256 KiB`）及超长查询（`> 64` UTF-8 字节）均被确定性拒绝；提示词注入标记（`<|im_start|>`、`<|im_end|>`、HTML 标签）均被剥离；当 `localAgentWebLookup` 为 `false` 时，出站 HTTP 调用为零。 | Rust 单元测试 + 模拟 HTTP 重定向/超限/注入测试 |
| `A6` | 确定性字段锁定与网络缓存 | 当 `localAgentWebLookup: true` 时，`resolveWordSpelling` 可解析未登录词/习语条目（`推し活`、`鍵をかける`、`ubiquitous`、`눈치`），`100%` 直接从结构化公开词典响应与 `japanese-romaji.json` 精确锁定 `reading` / `romaji` / `keys` / `IPA`，返回明确 `source` 署名，缓存至 SQLite `web_dictionary_cache`（热命中 `< 5 ms`，排除在便携备份 ZIP 之外），并在离线时干净回退。 | Rust 集成测试 + 真实/模拟守护进程端到端测试 |
| `A7` | 双端前端一致性与零回归 | Web 与 Flutter 双端均提供 `llm.local_agent.web_lookup` 开关（重载后持久化，默认 `false`），并在已解析生词上展示来源署名；`npm test`（Node + Rust + `cargo fmt --check` + `tsc` + `flutter analyze`）零警告零错误通过；标准截图以及技术实现/使用说明文档均已更新并通过校验。 | `npm test` + 无头 Chrome 158 双端前端端到端测试 + 视觉截图核验 |
