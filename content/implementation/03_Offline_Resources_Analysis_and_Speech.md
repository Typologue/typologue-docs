# 03. 离线资源包、本地与远端解读及语音管线

Typologue 坚持本地优先与完全解耦的三仓架构：`app` 构建产物默认不含任何内置语料或语言包（无包冷启动），全部四类离线资源（语言包 `LanguagePack`、本地语言模型 `LanguageModel`、专用翻译模型 `TranslationModel`、神经朗读语音包 `SpeechModel`）统一维护于独立的 `resources` 仓库，由用户按需在「资源 -> 导入」中校验加载。同时，引擎额外提供完全可选的第三方远端大模型 API 与订阅登录通道，在调用闭源大模型时强制启用语法约束结构化输出并默认关闭远端长时间思考，并允许用户按 5 类任务场景独立路由本地或远端模型。本章详述四类外部离线资源架构、词典语法检索、本地模型与译文防错校验、远端大模型结构化输出与路由管线、离线语音合成以及存储治理的实现。

## 3.1 四类外部离线资源、语言包结构与原子安装事务

`resources` 仓库按引擎 `resource_install::Kind` 的 4 种外部资源类型划分为顶层目录，各目录下再按语种或翻译方向组织：`language-packs/`（含 `definitions/{ja,en,ko,shared}/`、`sources/` 与 `builds/{multilingual,ja,en,ko}/`）、`language-models/`（离线 GGUF 语言模型）、`translation-models/`（按方向划分并由 Git LFS 托管的 CTranslate2 INT8 `.tar` 归档，含 `ja-en`、`en-zh-CN`、`ko-en` 与构建脚本 `scripts/build_translation_models.py`）与 `speech-models/`（按语种划分并由 Git LFS 托管的 Sherpa-ONNX VITS `.tar` 归档，含 `en` VCTK、`ko` Mimic 3 KSS 与构建脚本 `scripts/build_speech_models.py`）。

语言包可按 `starter`（精简档，1,074 个文件，约 115.9 MB 资料 + 62.8 MB 语音）与 `expanded`（完整档，1,075 个文件，扩展全量词典与 Tatoeba 语料）或单语种包（如韩语交换包）从外部构建并打包为 `.typopack`，通过 `manifest.json` 声明每个载荷的路径、类型（`kind`）、精确字节数和 SHA-256 校验和。应用在未导入任何语言包时以空词典壳（`typologue-empty`）正常启动，支持直接导入用户文本、配置远端大模型并按需加载任意外部语言包（历史演进见 [CHANGELOG.md](../CHANGELOG.md)）。

标准多语种基础语言包包含以下核心离线资产：

- 课程与公版长文：`lessons.json`（含日语咖啡馆对话、Irodori 入门、VOA 英语 6 课连续课程、韩语图书馆对话等 14 篇短课）与 `works.json`（《吾輩は猫である》《猫の事務所》两部完整公版长文）。
- 词典与字形数据库：SQLite 索引词典（JMdict / Tomoshi Open Dictionary 日语词典、ECDICT 与 CMUdict 英语词典及不规则变形索引、韩语词典）、KanjiVG 汉字部件构成与 KANJIDIC2 音训/笔画参考。
- 内嵌输入法规则：`romaji/japanese-romaji.json`（`kind: "romaji"`，5,461 字节），既随日语语言包分发，也在 `app/shared/rules/japanese-romaji.json` 中保留引擎默认规则表，确保无包冷启动时用户自导日语文章依然拥有完整宽容匹配。
- 语法目录与语义关系：`grammar/{japanese,english,korean}-{constructions,expressions}.json`，提供结构化语法条文、出处锚点与跨课对比关系。
- 随包语音：`voice/` 下的教材原声 MP3（VOA 连续课程）与 48 kHz 16-bit 单声道 Open JTalk 合成 WAV。

### 资源导入、校验与切换事务（`app/src-tauri/src/resource_install/`）

本地导入 `.typopack` 语言包、GGUF 语言模型、CTranslate2 翻译模型或神经语音包时，引擎通过 `resource_install.rs`、`releases.rs`、`journal.rs` 与 `progress.rs` 执行可中断、可恢复的原子安装协议：

1. 预检与估算：读取归档清单，展示实测文件大小与估算解压占用空间，校验硬件运行时兼容性（`inference/compatibility.rs`）。
2. 暂存与全量校验：解压至独立暂存目录并逐文件比对字节数与 SHA-256，期间推送进度并允许取消；进入最终发布提交阶段后锁定取消按钮，防止半残安装。
3. 多版本共存与重启生效：新旧版本按指纹隔离存放，在多个已导入版本间切换或停用后于下次启动原子激活；仅允许删除既非当前运行也非下次选中的非活跃版本，并提供「安装校验通过后删除原始下载文件」的可选清理项（Windows 侧由 `original/windows.rs` 校验文件句柄与文件 ID 防止误删）。
4. 锁恢复保障：注册表事务结束时显式释放文件锁，防止 Linux 下重复文件描述符导致后续操作误报 `busy`。

![Web 端离线资源管理界面](../screenshots/web-resources-wide.png)

![Flutter 端离线资源管理界面](../screenshots/flutter-resources-wide.png)

## 3.2 词典检索、语法匹配与知识关系图谱

在打字练习、课文回顾与语言要素页面中，离线检索需满足高频点击下的毫秒级响应（Linux 宿主机实测热查询 `$< 5\text{ ms}$`）：

- 词典与词形还原（`pack.rs`、`pack/morphology.rs`）：对英语动词不规则变位与词形屈折（如 `booked` 指向预约动词义项而非仅返回名词）、日语动词活用及助动词、韩语否定/可能/禁止谓词结合语法索引共同还原词元，优先呈现权威词典顺序与符合当前句子语境的义项。
- 汉字拆分与字源参考（`kanji.rs`）：选中含汉字的日语词汇时，同步展示 KanjiVG 部件拆分（例如 `温 = 氵 + 昷`）与 KANJIDIC2 笔画、音读、训读和基础释义。
- 语法检索与跨课关系（`grammar_catalog.rs`、`lexical_relations.rs`、`personal/relations.rs`）：支持按句子、课程等级（A1 / Literature 等）与词性筛选，并将跨课出现的同源词、对比请求表达等关联渲染为可交互的「语言要素」列表与关系图谱。

![Web 端单词详情与允许变体展示](../screenshots/web-word-detail-wide.png)

![Web 端语言要素列表与详情分栏](../screenshots/web-elements-list-wide.png)

## 3.3 本地模型分析与译文防错校验管线

当用户安装本地 GGUF 语言模型（如 Qwen2.5 或 Qwen3）和/或专用神经翻译模型（如 OPUS-MT / CTranslate2）后，`app/src-tauri/src/analysis/`、`contextual_cards.rs` 与 `sentence_translation.rs` 协同执行全离线课文解读：

- 异步流式与缓存优先：打开课文概览或练习页时，先立即呈现语言包自带或已缓存的摘要、词典义项与权威语法条文，绝不因模型推理阻塞打字；后台调度器按当前句向前预取 1 句（`lookahead: 1`），结果写入 `analysis_cache.rs` 后通过事件流无刷新增量呈现。
- 有界上下文解码约束（`contextual_cards.rs`）：针对小参数本地模型容易产生幻觉或对同一词位选出互相冲突义项的问题，解码器强制约束输出只能引用提示词中提供的精确 `entryId` 与原句字符区间，同一词位仅保留单一最佳语境义项，并在截断前校验说明长度避免尾部残缺词。
- 对话与权威语法提示增强（`analysis/dialogue.rs`、`long_overview.rs`）：对短对话显式注入说话人轮次约束，防止模型遗漏对话目的或混淆说话人与听话人；对自带教材语法注释的课文将其作为已审核证据输入提示词。

### 译文数值、日期与物理单位防错校验（`analysis/summary_sentence.rs`）

小体积离线模型在句子翻译中容易出现「静默篡改数字、星期、周次或物理单位」的典型错误（例如把 `2.5 miles` 译成 `2.5 公里`，把周二译成周三，把 `25 km/h` 错译为距离单位）。引擎在生成阶段与读取旧缓存阶段均执行确定性校验规则：

- 日期、电话、数字与速度守卫：校验源文与译文中的显式数值、日期、速度单位（`km/h`、`mph`）与明确星期/相对周次（上周、本周、下周），出现显式矛盾时拦截错误译文并回退或触发重试，而非污染缓存。
- 扩展物理单位族校验：覆盖长度（米 `m`、英尺 `ft`、英寸 `in`、英里、公里）、温度（摄氏度 `°C`、华氏度 `°F`）、质量（克 `g`、千克 `kg`、盎司 `oz`）与容积（毫升 `mL`、升 `L`）在英/中/日/韩四语间的对应校验，同时放行非物理单位（如 `5G`）以及日语复合词（如 `2リットルボトル`）。
- 缓存升级重验：旧版本已落盘的缓存条目在读取时会经过新版校验器复核，命中缺陷的条目自动扣留而不破坏用户的打字断点。

### 语言包嵌入式 Harness、常驻预热推理器与白名单公开辞典小 Agent（`app/src-tauri/src/local_agent/`、`platform/warm_server.rs`）

针对离线小模型在语境消歧与陌生词上的瓶颈，团队在 `Intel i5-12500H`（AVX2，零 GPU）上对 `Qwen2.5-0.5B`、`Qwen2.5-1.5B`、`Qwen3-4B-Instruct-2507`（均为 `Q4_K_M`）执行了 186 次受控对比实验（完整报告见 [local-llm-harness-and-web-agent-eval.md](../verification/local-llm-harness-and-web-agent-eval.md)，对应架构设计见 [local-agent-harness.md](../design/subsystems/local-agent-harness.md)），并已完整落地以下四条核心工程铁律对应的运行时实现：

- 消除空逃生门与 `MAX_CARDS = 2` 上限，改为逐词 1-Token GBNF 枚举（`contextual_cards.rs::generate_decomposed`）：在原单次 JSON 聚合语法（允许直接闭合 `{"cards":[]}`）与贪心解码（`temp = 0`）下，`0.5B` 与 `1.5B` 因联合任务熵过高全部坍缩至空数组（`0/14`，14/14 空逃生），且 `MAX_CARDS = 2` 在 5 目标长句上把召回率硬截顶在 40%。拆解为逐词单 Token 枚举 `root ::= "1" | ... | "K"` 并附带语言包 `wsd_cues` 线索后，`Qwen2.5-1.5B` 词义消歧从 `0/14` 跃升至 `13/14`（92.9%，耗时降 29%），`Qwen3-4B` 从 `10/14` 升至 `14/14`（100%，耗时降 42%），实机真守护进程热推理 `パンを食べた。` 双词消歧耗时仅 0.810 s。
- 确定性字段锁定与白名单公开辞典小 Agent（`local_agent/harness.rs`、`local_agent/web_dict.rs`、`remote_llm/spelling.rs`）：离线状态下即使 `Qwen3-4B` 也会幻觉陌生词读音（`推し活 -> たいしあき`、`눈치 -> メンチ`），联网检索后 `Qwen2.5-1.5B` 虽然 6/6 理解了词义却仍在 3/4 个日语词条中回抄原汉字进 `reading` 字段。引擎通过 `pack.rs` 加载经 SHA-256 校验的 `kind: "harness"` 载荷（缺省回退内置 6 个免费公开辞典白名单源：`jisho_api`、`free_dict_en`、`wiktionary_{en,ja,ko}_rest`、`tatoeba_examples`），严格限定 HTTPS 模板、`--max-redirs 0` 禁止重定向、6 s 超时、查询词不超过 64 字节 / 4 词以及 HTML 与提示词注入剥离，并通过 `localAgentWebLookup`（默认 `false`）控制启停；命中词条后由 Rust Harness 直接锁定 `reading`、`romaji`、`pronunciation`（IPA）与基于 `japanese-romaji.json` 展开的宽容 `keys`，写入 30 天 TTL 的 `web_dictionary_cache`（二次查询实测 4.44 ms）并返回明确来源标识。
- 事实表注入 + 确定性校验 + 禁括号修复 GBNF（`local_agent/facts.rs`、`analysis.rs`）：通过语言包 `fact_rules` 预提取专名、汉字/韩语数词、零数量与否定极性并写入句子翻译提示词，配合 `BRACE_FREE_TRANSLATION_GRAMMAR` 显式禁止 `{` / `}` 输出与最多 1 轮定向修复，使 `Qwen2.5-1.5B` 句子翻译从 `7/11`（63.6%）一次通过达到 `11/11`（100%，0 次返工），实机守护进程翻译 `田中さんは駅に行きませんでした。` 仅耗时 1.057 s 且完整保留 `Tanaka` 与否定极性。
- 桌面端独立常驻预热推理器（`platform/warm_server.rs`、`platform/desktop.rs`）：桌面端冷启动 `llama-completion-avx2` 占单 Token 消歧总耗时的 75%–90%（0.8–2.5 s）。`WarmServer` 采用惰性拉起策略（应用启动时不创建任何模型子进程），首次本地推理时按需拉起独立 `llama-server` 子进程，仅监听 `127.0.0.1:<随机空闲端口>` 并通过权限 `0600` 的临时 `--api-key-file` 校验随机 Bearer 令牌（绝不出现在进程参数表），开启 `--cache-reuse 64` 复用前缀 KV 缓存，并通过后台看门狗在空闲达到 TTL（默认 60 s，可通过 `TYPOLOGUE_INFERENCE_IDLE_SECS` 覆盖）或进程退出 `Drop` 时彻底卸载回收，做到零内存常驻浪费与零孤儿进程。

## 3.4 三层离线语音管线

语音播放模块（`speech.rs`、`platform/desktop_speech.rs`、`platform/linux/speech.rs`、`platform/sherpa/`、`platform/ios/speech.rs`）按音质与可用性从高到低自动路由：

1. 包内录制与预合成音频（最高优先级）：直接播放语言包内置的真实课程 MP3（如 VOA 英语课程）或 48 kHz Open JTalk 预合成 WAV（如日语咖啡馆与入门对话），零合成延迟。
2. 本地神经语音（可选扩展）：通过 Sherpa-ONNX 后端支持本地神经网络 TTS（如 Linux 已完成 Kokoro `jf_alpha` + Open JTalk 清晰度验证，过滤常数静音 PCM 并保留日语主题助词读音提示）。
3. 系统离线语音兜底：Linux 端调用 `eSpeak NG`，Windows/macOS/Android/iOS 调用平台原生 TTS 桥接，确保用户导入的任何自定义英/日/韩文本均可离线朗读。

在生命周期管理上，页面切换或触发「返回」时会立即中止正在播放的音频流并丢弃尚未返回的延迟音频回调（包括 Flutter 端针对挂起语音回复的丢弃保护），彻底避免退回概览页后残留背景朗读。

## 3.5 存储空间可视化与安全清理事务

`storage_inventory.rs`、`analysis_cache/retention.rs` 与 `compaction.rs` 提供全透明的本地空间盘点与分级清理能力：

- 六大分类统计：按语言包、语言模型、翻译模型、朗读语音、文章缓存与其他本地数据汇总字节占用，顶部渲染按占比着色的分段进度条与图例。
- 独立文章缓存目录：展示每篇已缓存课文的细分占用，支持单篇局部裁剪、整库清空与一键重建解读缓存；在清理前先通过 `estimateAnalysisCleanup` 计算精确回收量并绑定 `expectedGeneration` 防止并发误删。
- 异常恢复：若自动压缩期间库存刷新失败，前端保留已有库存快照并呈现显式「重试」按钮，且恢复键盘焦点不中断操作。

![Web 端存储管理宽屏界面](../screenshots/web-storage-wide.png)

![Flutter 端存储管理宽屏界面](../screenshots/flutter-storage-wide.png)

## 3.6 第三方远端大模型 API、订阅登录与结构化输出管线

为了在保持本地优先的同时让用户按需使用高质量闭源大模型，引擎新增 `app/src-tauri/src/remote_llm.rs` 及其子模块（`profiles.rs`、`oauth.rs`、`routing.rs`、`spelling.rs`、`wire.rs`、`wire/schema.rs`、`wire/http.rs`、`wire/mobile.rs`），并在 `analysis/remote.rs`、`articles/text/remote.rs`、`contextual_cards/remote.rs` 中完成业务接入，通过共享 `EngineBridge` 暴露 11 个强类型 RPC 操作。

### 1. 统一 API Profile 管理与凭证隔离（`remote_llm/profiles.rs`、`backup.rs`）

- 协议与认证双模：支持 `openai_compatible`（OpenAI 及兼容网关）、`anthropic` 与 `gemini` 三种协议；每个配置支持 `api_key`（API 密钥）或 `subscription_oauth`（服务商订阅登录，支持 OAuth 2.0 PKCE 本机回环与 Device Code 设备码两种授权流）。
- 存储分层与备份安全：SQLite 将非敏感配置表（`remote_provider_profiles`、`task_model_routes`、`task_model_preferences`）与密钥凭证表（`remote_provider_credentials`）严格分离；`SELECT` 查询在数据库层直接派生 `credentialStatus`（`configured` / `signed_in` / `expired` / `missing`）与掩码提示 `credentialHint`（如 `sk-...7654`），前端永远无法读取原始密钥或 OAuth Token。便携 ZIP 备份（`backup.rs`）仅导出非敏感配置与模型路由，绝不将密钥与 Token 写入备份压缩包。
- 端点安全校验：所有接口地址与 OAuth 端点经 `validate_url` 校验，仅放行 `https://` 或显式本机回环 `http://127.0.0.1` / `localhost` / `[::1]`，拒绝在查询参数中夹带凭证或非法控制字符。桌面端 HTTP 调用（`wire/http.rs`）通过 `curl` 的 `stdin` 管道传入配置与 `Authorization` / `x-api-key` 请求头，杜绝进程命令行参数泄露密钥；Android 与 iOS 分别通过 `MobileHost.kt` 与 `network.m` 复用原生 TLS 网络栈。

![Web 端课文解读设置与远端配置摘要](../screenshots/web-analysis-settings-wide.png)

![Web 端远端 API 配置列表](../screenshots/web-api-profiles-wide.png)

![Flutter 端远端 API 配置列表](../screenshots/flutter-api-profiles-wide.png)

### 2. 强制语法约束结构化输出与思考深度抑制（`remote_llm/wire.rs`、`wire/schema.rs`）

所有远端调用一律禁止自由散文回复，统一绑定严格的 JSON Schema（`additionalProperties: false` 且全部键必填）与输出 Token 上限，并默认将 `reasoningControl` 设为 `off` 以避免推理型远端模型长时间思考拖慢阅读节奏：

| 协议 | 语法约束结构化输出机制 | 思考深度控制（默认 `off` -> `minimal` / `low` / `medium` / `high`） |
| --- | --- | --- |
| `openai_compatible` | `response_format: { type: "json_schema", json_schema: { name, strict: true, schema } }` | `off` 映射 `reasoning_effort: "none"`；其余档位透传 `minimal` / `low` / `medium` / `high`，同时下发 `max_completion_tokens` |
| `anthropic` | 强制工具声明 `tools` + `tool_choice: { type: "tool", name }` 约束返回严格 JSON，并过滤 `thinking` / `redacted_thinking` 块 | `off` 关闭扩展思考；其余档位按比例配置有界 `thinking.budget_tokens` |
| `gemini` | `generationConfig.responseMimeType: "application/json"` + OpenAPI 转换后的 `responseSchema` | `off` 设置 `thinkingConfig.thinkingBudget: 0`；其余档位映射有限预算 |

编辑器内置的「测试连接」按钮（`testRemoteProviderProfile`）会向选定模型发送轻量 `connection_probe` Schema（仅要求返回 `{"ok": true}`，`max_tokens` 限制 32），同时校验网络连通性、认证凭证与结构化语法约束是否被服务端正确执行，并展示端到端往返延迟。

![Web 端 API 配置编辑器与结构化连接校验](../screenshots/web-api-profile-editor-wide.png)

![Flutter 端 API 配置编辑器与结构化连接校验](../screenshots/flutter-api-profile-editor-wide.png)

### 3. 五类场景独立模型路由、优雅回退与陌生词拼写解析（`routing.rs`、`spelling.rs`）

引擎将全部大模型能力拆分为 5 个可独立配置的场景路由（持久化于 `task_model_routes`），用户可为每个场景分别指定本地模式或任一已启用的远端 Profile，并可按场景单独覆盖模型 ID 与思考深度：

- `sentenceTranslation`（句子翻译）：远端返回 `{"translation"}`，同样经过既有数值、日期与物理单位确定性校验器复核。
- `articleSummary`（文章摘要）：远端返回 `{"summary", "citations", "translations"}`，保留 1-based 证据行号引用与多参考语言译文。
- `contextualAnalysis`（语境词汇与语法）：远端返回 `{"wordSelections", "grammarNotes"}`，沿用词条白名单与精确半开词位锚点校验。
- `segmentationTokenization`（结构化分句分词）：远端返回 `{"sentences": [{"text", "speaker", "units": [{"text", "reading", "romaji", "pronunciation"}]}]}`，并校验拼接后与原文逐字一致。
- `wordSpelling`（陌生词拼写与读音）：由 `resolveWordSpelling` 按需触发，返回 `{"reading", "romaji", "pronunciation", "keys", "gloss"}` 并按 `(language, surface, reading_hint, reference_language, provider_fingerprint)` 缓存在 `word_spelling_cache` 中，供练习页右侧单词面板即时展示读音、键位提示与简明释义。

全局开关 `fallbackToLocal` 默认开启：当任意远端调用遇到离线断网、凭证过期、超时、限流或结构化 Schema 校验失败时，引擎自动透明降级至本地对应能力（本地词典/分词器/专用翻译/本地 GGUF 模型），不打断正在进行的打字练习。

![Web 端按场景模型路由界面](../screenshots/web-model-routing-wide.png)

![Flutter 端按场景模型路由界面](../screenshots/flutter-model-routing-wide.png)
