# 离线资源、模型解读与朗读

Typologue 应用本体默认不捆绑任何语料库（以 `Pack::empty` 干净启动），所有四类离线资源（语言包 `LanguagePack`、本地语言模型 `LanguageModel`、专用句译模型 `TranslationModel` 与神经语音包 `SpeechModel`）统一在独立的 `typologue-resources` 仓库中维护并按需导入；同时支持接入第三方远端大模型并强制启用结构化输出。

## 四类外部离线资源与原子安装事务

`typologue-resources` 顶层目录与四类外部资源一一对应：`language-packs/`（严格按语种独立构建的全量语言包 `typologue-lang-<lang>.typopack` 与可选语料包 `typologue-corpus-<lang>.typopack`）、`language-models/`（GGUF 模型归档）、`translation-models/`（由 Git LFS 托管的 `ja-en`、`en-zh-CN`、`ko-en` 三个 `CTranslate2` INT8 `.tar` 归档）以及 `speech-models/`（由 Git LFS 托管的英语 VCTK 与韩语 Mimic 3 KSS 两个 `Sherpa-ONNX` VITS `.tar` 归档）。

各语种语言包内含完整离线 SQLite 词典（日语 `JMdict` / `Tomoshi` / `KANJIDIC2` / `OpenJLPT`、英语 `ECDICT` / `WordNet 3.1` / `CMUdict`、韩语 `KRDict`）、`Tatoeba` 双语例句、语法与分级目录及对应文字模块（如日语 `Lindera` IPADIC 分词数据与 `romaji/japanese-romaji.json`）；可选语料包则独立封装该语种的短课、情景对话、完整公版名著及 `48 kHz` WAV / 原声 MP3 音频。引擎通过 `Pack::open_many`、只读 SQLite `ATTACH DATABASE` 联合视图与多激活包记录（`active-packs`）同时加载并叠加任意组合的分语种资源包。

在 `app/src-tauri/src/resource_install/`（`resource_install.rs`、`releases.rs`、`journal.rs`、`progress.rs`）中，所有资源导入共用一套可取消、防中断的原子安装流程：

1. 预检与硬件兼容核验：读取清单，校验系统与芯片架构兼容性（`inference/compatibility.rs`），展示源文件实测大小与安装后预计占用空间。
2. 隔离暂存与逐文件 `SHA-256` 校验：解压至独立私有暂存区并逐个核对字节长度与 `SHA-256` 哈希，期间实时汇报进度并允许取消；进入最终提交阶段后锁定取消按钮，避免产生半成品安装目录。
3. 多版本共存、运行租约与原文件安全清理：不同版本按指纹隔离存放，运行中的引擎持有共享租约，禁止误删当前激活或仍有断点依赖的资源，并在事务结束时显式释放注册表文件锁；若用户勾选安装后清理原下载文件，系统会在提交完成后重新核对文件句柄与身份（如 Windows `original/windows.rs`、Apple 文件协调器、Android `DocumentsContract`）再移至回收站或删除。

![Web 端离线资源管理界面](../screenshots/web-resources-wide.png)

![Flutter 端离线资源管理界面](../screenshots/flutter-resources-wide.png)

## 毫秒级词典检索、语法匹配与词汇关系

- 词形还原与高速检索（`pack.rs`、`pack/morphology.rs`）：Linux 实测热态 SQLite 词典查询稳定在 $< 5\text{ ms}$（`0.3–1.9 ms`），自动将英语动词不规则变形（如 `booked` 还原至预约动词 `book:2` 并关联 `CMUdict` 音标）、日语活用谓词与分读音 `JMdict` / `OpenJLPT` 词条、韩语 `-고 싶다` / `-지 않다` / `-지 못하다` / `-지 말다` 辅助用言词干还原至准确词义。
- 汉字部件拆分与字典参考（`kanji.rs`）：同步呈现内置 `KanjiVG` 部件分组（如 `温 = 氵 + 昷`）以及 `KANJIDIC2` 笔画、音读、训读与英文释义。
- 语法检索与跨篇关联（`grammar_catalog.rs`、`lexical_relations.rs`、`personal/relations.rs`）：结合词元序列规则与 SQLite `FTS5` 三元组索引匹配句型和固定表达，并在“语言要素”中串联 `WordNet` 同义词集、`JMdict` / `KRDict` 参照词及礼貌/口语请求对照关系。

![Web 端单词详情与允许变体展示](../screenshots/web-word-detail-wide.png)

![Web 端语言要素列表与详情分栏](../screenshots/web-elements-list-wide.png)

## 本地模型稳定运行、译文校验与白名单公开辞典查询

### 异步调度与数字、物理单位防错校验（`analysis/summary_sentence.rs`）

打开课文概览或练习界面时立即展示语言包自带或已缓存内容，后台按当前句向前预取 1 句（`lookahead: 1`）并增量写入 `analysis_cache.rs`。无论是新生成的句子译文还是读取历史缓存，校验器都会自动核对源句与译文中的数字、日期、电话号码、明确星期与相对周次、速率（`km/h`、`mph`）、长度（`m`、`km`、`mi`、`ft`、`in`）、温度（`°C`、`°F`）、质量（`g`、`kg`、`oz`）、容积（`mL`、`L`）以及对话说话人归属，拦截互相矛盾的译文。

### 小模型约束与按需热推理进程（`local_agent/`、`platform/warm_server.rs`）

基于在普通无独显 CPU 上对 `Qwen2.5-0.5B`、`Qwen2.5-1.5B` 与 `Qwen3-4B`（`Q4_K_M`）开展的 186 次对照实验（详见 [本地小模型评测](../verification/local-llm-harness-and-web-agent-eval.md) 与 [课文解读与模型设计](../design/analysis-and-models.md)），运行时采用四项机制保证小模型稳定输出：

- 逐词单 Token GBNF 词义选择（`contextual_cards.rs::generate_decomposed`）：摒弃过去带 `{"cards":[]}` 空数组出口的整包 JSON（`0.5B` 与 `1.5B` 在其中 14/14 次全部输出空数组，且 `MAX_CARDS = 2` 限制了长句召回），改为配合语言包 `wsd_cues` 词法提示逐词执行 `root ::= "1" | ... | "K"` 单 Token 选择，使 `Qwen2.5-1.5B` 准确率提升至 `13/14`（`92.9%`）、`Qwen3-4B` 达 `14/14`（`100%`），热态守护进程对 `パンを食べた。` 完成双词选义仅需 `0.810 s`。
- 结构化字段直接锁定与白名单公开辞典查询（`local_agent/harness.rs`、`local_agent/web_dict.rs`、`remote_llm/spelling.rs`）：由 Rust 直接锁定 `reading`、`romaji`、`IPA` 及展开后的宽容 `keys`，避免小模型抄错假名或回抄汉字。手动开启 `localAgentWebLookup`（默认关闭）后，遇到未收录新词或习语时仅向语言包校验通过的免费公开 HTTPS 辞典白名单（`Jisho.org`、`Free Dictionary API`、`Wiktionary` REST、`Tatoeba`）查询该词本身（禁止重定向、`6 s` 超时、查询上限 `64` 字节、剥离 HTML 与对话控制标记），结果写入 30 天有效的 `web_dictionary_cache`（二次读取耗时 `4.44 ms`）并标明词典来源。
- 事实清单预注入与禁花括号修复（`local_agent/facts.rs`、`analysis.rs`）：翻译前预提取专名音译、汉字/谚文数词、零数量与否定极性注入提示词，配合 `BRACE_FREE_TRANSLATION_GRAMMAR` 禁止输出 `{` / `}` 占位符并限制最多 1 次定向修复，使 `Qwen2.5-1.5B` 达成 `11/11` 一次通过（热态翻译 `田中さんは駅に行きませんでした。` 耗时 `1.057 s`）。
- 桌面端按需热启动 `WarmServer`（`platform/warm_server.rs`、`platform/desktop.rs`）：应用启动时不拉起任何模型进程；首次触发本地模型请求时按需启动仅监听 `127.0.0.1` 的独立 `llama-server` 子进程，通过 `0600` 权限临时 `--api-key-file` 传入随机鉴权令牌（不暴露在命令行参数中），开启 `--cache-reuse 64` 复用前缀 KV 缓存，并在空闲满 `60 s`（可通过 `TYPOLOGUE_INFERENCE_IDLE_SECS` 调整）或退出 `Drop` 时彻底销毁回收内存。

## 三层离线语音与透明存储清理

- 离线语音降级路由（`speech.rs`、`platform/sherpa/`）：按“语言包原生录音（`MP3` / `48 kHz` `WAV`） -> 已导入的 `Sherpa-ONNX` VITS 神经语音 -> 操作系统离线语音（`eSpeak NG`、`SAPI`、`say`、`TextToSpeech`、`AVSpeechSynthesizer`）”顺序自动选取，离开当前页面时立即中止播放并丢弃滞后音频回调。
- 空间统计与代次保护清理（`storage_inventory.rs`、`compaction.rs`）：按六大分类与单篇文章盘点实测字节占用，执行精简或清空前先通过 `estimateAnalysisCleanup` 计算精确可回收空间，并绑定 `expectedGeneration` 防止并发误删。

![Web 端存储管理宽屏界面](../screenshots/web-storage-wide.png)

![Flutter 端存储管理宽屏界面](../screenshots/flutter-storage-wide.png)

## 第三方远端大模型、订阅登录与结构化路由

`app/src-tauri/src/remote_llm.rs` 及其子模块（`profiles.rs`、`oauth.rs`、`routing.rs`、`spelling.rs`、`wire.rs`、`wire/schema.rs`、`wire/http.rs`、`wire/mobile.rs`）提供 11 个强类型 `EngineBridge` 操作，用于按需连接云端模型或本机 OpenAI 兼容网关：

- 凭证分表隔离与安全传输：将非敏感配置表（`remote_provider_profiles`、`task_model_routes`）与密钥表（`remote_provider_credentials`）严格分离，密钥只写不回显（界面仅返回末尾掩码提示如 `sk-...7654`，且绝不打入 `.zip` 备份包）；仅放行 `https://` 或本机回环 `http://127.0.0.1`，桌面端通过 `curl` 标准输入管道传递请求头避免 `ps` 进程表泄露密钥，并支持 OAuth 2.0 回环 PKCE 与设备码订阅登录。

![Web 端课文解读设置与远端配置入口](../screenshots/web-analysis-settings-wide.png)

![Web 端远端 API 配置列表](../screenshots/web-api-profiles-wide.png)

![Flutter 端远端 API 配置列表](../screenshots/flutter-api-profiles-wide.png)

- 强制结构化输出与默认关闭思考：统一绑定严格 JSON Schema（`openai_compatible` 使用 `response_format.json_schema`、`anthropic` 使用原生 JSON Schema 或强制单工具 `input_schema`、`gemini` 使用 `responseSchema`），并将 `reasoningControl` 默认设为 `off`（映射 `reasoning_effort: "none"`、`thinking: disabled`、`thinkingBudget: 0`）。`testRemoteProviderProfile` 通过发送上限 32 Token 的 `{"ok": true}` 探测请求，一次验证鉴权、结构化约束与往返延迟。

![Web 端 API 配置编辑器与结构化连接校验](../screenshots/web-api-profile-editor-wide.png)

![Flutter 端 API 配置编辑器与结构化连接校验](../screenshots/flutter-api-profile-editor-wide.png)

- 五类场景独立路由与自动本地回退：支持为 `sentenceTranslation`、`articleSummary`、`contextualAnalysis`、`segmentationTokenization`（附带无损原文拼接核验）与 `wordSpelling` 分别指定本地或远端配置，并在开启 `fallbackToLocal` 时于断网或超时情况下透明回退至本地能力。

![Web 端按场景模型路由界面](../screenshots/web-model-routing-wide.png)

![Flutter 端按场景模型路由界面](../screenshots/flutter-model-routing-wide.png)
