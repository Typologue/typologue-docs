# 运行时与语言包

本规范定义跨平台应用运行时、可选前端以及便携式外部语言包契约。构建完成的应用程序完全不包含内置语料包（零内置语料、零内置语言包），可从空数据目录干净启动，使学习者既能立即导入自有文本，也能在运行时按需从独立的 `resources` 仓库加载可选 `.typopack` 语言包与模型。界面语言、学习语言与参考语言偏好相互独立。用户账号、登录体系和云端遥测均不属于应用运行时范畴。历史原型里程碑（`v0.1.0`–`v0.1.5-rc.14`）及已退役的内置入门包设计记录于 [CHANGELOG.md](../../CHANGELOG.md)。

## 运行时与构建

TypeScript 前端在 Tauri 中渲染 HTML。Flutter 前端编译为 Flutter Web 应用并运行在同一 Tauri 外壳中。单次构建选定其中一个前端，使用 `app/shared/` 中的构建必需元数据仅暂存 UI 资产（`generated/ui`），并编译公共 Rust 应用，对 `resources` 与 `docs` 零依赖。标准学习模式与专注模式在两种构建中共用同一套练习引擎。桌面构建生成原生可执行文件与平台安装包（Linux `.deb`、macOS `.app` 与 `.dmg`、Windows NSIS `.exe`），以及可选的便携式浏览器 `.tar` 包（`typologue-daemon` 搭配本地回环桥接）。Android 将前端与 Rust 核心打包为适用于 Android 11 及以上版本的 APK；iOS 则打包适用于 iOS 与 iPadOS 15 及以上版本的未签名 IPA 或模拟器应用。四类外部资源（`LanguagePack`、`LanguageModel`、`TranslationModel`、`SpeechModel`）均可在运行时通过“资源 -> 导入”从外部 `resources` 仓库（`language-packs/`、`language-models/`、`translation-models/`、`speech-models/`）按需加载。

在 Android 上，Flutter 启动器会在加载渲染器前，在与 CanvasKit 相同的内容安全策略下检查 WebAssembly 编译支持。若 WebView 阻止了编译，启动器将使用已保存的界面语言或默认中文界面显示更新指引。启动器与更新指引均随应用打包，可离线访问。[Android 验证](../../verification/android.md#portrait-runtime)

## 便携式语言包格式 1

语言包是一个根目录包含 `manifest.json` 的 UTF-8 目录。该清单声明 `schemaVersion: 1`、稳定的 `id`、正整数 `revision`、可用的 `tracks`、`sources` 中的署名记录以及 `files` 中的载荷记录。每条载荷记录声明相对路径 `path`、类型 `kind`、字节长度 `bytes` 以及小写 `sha256`。注册阶段会先校验文件大小与 SHA-256，验证通过后才打开载荷。原生“资源”界面使用系统文件选择器选取本地 `.typopack` USTAR 归档。导入流程会暂存校验通过的内容，并记录下一个待启用的发布版本。Android、iOS 与 iPadOS 通过原地重载学习引擎来打开所选发布版本。原归档文件默认保留。Linux、macOS、Windows、iOS 与 iPadOS 可将符合条件的源文件移至系统废纸篓或回收站；Android 对具备写权限的合规文档提供永久删除选项。源文件清理仅在安装完成校验并提交之后执行。[资源传输](storage-and-backup.md#31-published-pack-and-local-installation-formats)

来源记录可通过 `discoverGroup` 声明同一语言包中另一来源的 ID。被指向的来源提供共享的“发现”页筛选名称，且自身不再隶属其他分组。每篇课文仍保留其原始来源 ID、发布方链接和音频署名。语言包版本 30 使用该字段将四篇 VOA 课文归入同一课程筛选分组。

交换格式版本 1 归档以 JSON Lines 承载词典释义。两种 Linux 前端都会在确认导入前显示源文件大小与预计安装占用范围，随后显示实测安装大小。引擎在设备上本地编译词典及其索引、保留证据定位信息，并沿用现有的发布版本选择与重启流程。[交换归档契约](storage-and-backup.md#31-published-pack-and-local-installation-formats)

| 类型 | 路径 | 内容 |
| --- | --- | --- |
| `curriculum` | `lessons.json` | 编撰课文，包含目标语言、来源、版本号、句子正文、可选说话人、输入单元、句子译文、语法标注，以及可选的课文摘要与参考译文 |
| `works` | `works.json` | 用于分段练习的完整原著作品。每部作品记录其版本号、章节起始位置、原句、段落结尾及打字单元 |
| `dictionary` | `dictionary.sqlite3` | 只读的索引化词头到释义记录行，包含目标语言与参考语言、可选读音、来源及原始词条 ID |
| `morphology` | `morphology/lindera-ipadic/<asset>` | 固定版本的编译态 IPADIC 组件及发布方声明，用于原生日语分词 |
| `grammar` | `grammar/<catalog>.json` | 面向单一学习语言、可选且独立版本化的语法构式目录 |
| `classification` | `classification/<catalog>.json` | 面向单一学习语言、可选且独立版本化的课程或考试分级映射 |
| `romaji` | `romaji/japanese-romaji.json` | 用于日语直接输入的可选版本化宽容罗马音规则表（`schemaVersion: 1`），定义单假名、拗音、促音、拨音以及组合拼写规则 |
| `translations` | `translations.sqlite3` | 可选的关联句对库，包含目标语言与参考语言、原始句子标识符及贡献者署名 |
| `voice` | `voice/<lesson>/<sentence>-<unit>.wav` | 供句子与单词使用的离线 PCM 音频。同目录下的 `passage.wav` 与 `summary.wav` 为启用摘要的课文提供概览朗读。可选的 `passage.mp3`（最大 2 MiB）提供发布方原始录音，并在清单中保留其来源 ID。 |
| `notice` | `notices/<name>.txt` | 适用的署名信息与上游许可证文本 |

语言包版本 5 采用词典数据库版本 2。该版本保留索引化的释义行，并按 `source` 与 `entry` 附加可选来源标签。共享的分类分组与来源版本信息在 `dictionary.sqlite3` 内仅存储一份。版本 1 词典仍可继续解析释义。已安装语言包版本号、课文版本号与来源版本各自保持独立标识。

语言包版本 6 纳入了 2026 年 11 月导出的《韩国语基础辞典》常见韩语词头。三条韩语参考语言轨道分别采用来源提供的英语、简体中文与日语对应释义。每条记录保留原始数字词条 ID 与释义 ID。检索同时匹配词头及发布方列出的谚文活用形，并在有数据时附带该词形的文本读音。入门包收录初级子集，扩展包收录全部具备合规对应释义的常见词头。改编后的文本数据沿用来源的 CC BY-SA 2.0 KR 许可证。[韩国语基础辞典版权政策](https://krdict.korean.go.kr/kor/kboardPolicy/copyRightTermsInfo)

语言包版本 8 采用词典数据库版本 3，用于存储可选的 JMdict 书面写法与 KRDict 词汇关系。引擎对共享词形记录进行分组，在当前参考语言下解析关联释义，并保留词典释义 ID。[词汇关系规则](../subsystems/knowledge-graph-and-notes.md#3-relationship-rules)

语言包版本 9 采用词典数据库版本 4，将 KRDict 发布方分级与现有分类标签分开存储。旧版本读取器仍可获得原始释义与标签。入门包包含发布方的初级词条，扩展包则额外包含中级、高级及明确标注为未分级的词条。

语言包版本 15 采用词典数据库版本 5。可选的 `lexical_sense_relations` 表用于存放额外的来源级有向释义链接，以词典、词条、关系类型及原始序号作为键。每条链接存储精确的目标释义 ID 与书面写法、归一化检索键，以及来源字段提供时的读音。此前的词形表与 KRDict 关系表继续为既有记录提供服务。[词汇关系规则](../subsystems/knowledge-graph-and-notes.md#3-relationship-rules)

语言包版本 16 发布了日语与韩语表达目录第 2 版。日语目录新增固定致谢表达以及索取物品、请求动作句型；韩语目录为表示能力与不能的词条补充了词典引用。已发布的语法词条可在定位信息之外附带佐证 URL。现有目录 ID 与构式 ID 保持稳定。相关构式视图依据已安装语言包解析带目录限定符的词条。[构式关系规则](../subsystems/knowledge-graph-and-notes.md#3-relationship-rules)

语言包版本 10 加入了来自 Lindera 6.2.0 的已校验 IPADIC 2.7.0 数据。新导入的日语文本会借助该数据进行分词，并准备假名读音与提示输入路径。解析器保留原始字节，并从现有本地读取器恢复未解析区域的打字规则。不含 IPADIC 的语言包沿用原有的日语读音路径。既有的文章版本与编撰语言包课文保留各自的单元与打字方案。语料与语言包制备（`resources/README.md`）

语言包版本 19 在格式 1 清单中新增可选字段 `lessonSequences`。每个序列为同一学习语言下至少两篇内置课文 ID 组成的有序列表，每篇课文在全部序列中至多出现一次。编译后的入门包与扩展包将前两篇 VOA 对话链接为序列，并保留各自的课文版本号与输入方案。

语言包版本 20 利用现有词典版本 5 的表结构承载 ECDICT 词性与词形。每行中文释义保留原文及 `headword:ordinal` 标识。编译器记录该行开头可识别的词性标签，并从同一词头的 `exchange` 字段保留兼容的复数、动词变位、比较级及最高级形式。每个词形均引用固定版本的 ECDICT 及在 `exchange` 中的原始位置。[ECDICT 数据格式](https://raw.githubusercontent.com/skywind3000/ECDICT/39cfb9672c0906b63569e0453c2e6abfb9ab182a/README.md#数据格式)

语言包版本 21 采用词典版本 6。`ecdict_exam_tags` 表为每个带有保留释义的精确 ECDICT 词头存储一个经排序且去重的已识别 CSV `tag` 代码 JSON 数组。引擎按来源与词头关联标签行，引用精确词形与代码，并以固定版本的 `classification_editions` 行作为版本依据。同一词头下的各个释义共享该词头的标签。旧版词典仍可正常打开并展示既有元数据。本地化考试映射（`resources/curriculum/ecdict-exams.json`）· [ECDICT 数据格式](https://raw.githubusercontent.com/skywind3000/ECDICT/39cfb9672c0906b63569e0453c2e6abfb9ab182a/README.md#数据格式)

语言包版本 22 采用词典版本 7。当公开的 JMdict ID、主写法或备选写法以及读音与已索引日语词典词形匹配时，编译器会将 OpenJLPT 词条写入 `jlpt_exam_terms`。该表以 JMdict 词条、写法、读音与等级为键存储每条估算分级。引擎为匹配的 JMdict 与 Tomoshi 词典行（包括链接至此类行的编撰释义）读取这些估算分级。语言包随附来源版本与 OpenJLPT 许可证声明。语言包来源（`resources/README.md`）

语言包版本 23 采用词典版本 8。其 `cmudict_pronunciations` 表按对应的小写 ECDICT 拼写与原始 CMUdict 行号索引每条已发布的 ARPAbet 音标序列。编译器校验固定版本的词典与符号表。发音查询通过已解析的英语词典释义进行关联，保留原始 CMUdict 行 ID 与来源版本，并按来源顺序返回匹配的拼写变体。语言包来源（`resources/README.md`）

语言包版本 24 采用词典版本 9。日语主释义行保留其首选读音。`japanese_sense_readings` 按来源、释义词条与词头存储一个有序的附加读音 JSON 数组。编译器对 JMdict 的写法、读音与释义限制取交集；当词条 ID、释义序号与原始英文释义一致且对应词形在两份快照中均存在时，将这些限制共享给 Tomoshi。纯假名写法保留其自身读音。OpenJLPT 会同时对照首选读音与附加读音校验其写法和读音。[JMdict 格式](https://www.edrdg.org/jmdict/jmdict_dtd_h.html)

语言包版本 25 采用词典版本 10。WordNet 3.1 释义以其公开的 sense key 与词性索引为英语释义行。编译器存储同义词集（synset）归属关系、词级反义词与派生词指针，以及公开的屈折变化例外。`wordnet_links` 视图用于解析目标释义的直接相邻节点。入门包保留内置英语课文词汇及其直接关联端点的释义；扩展包收录完整的公开释义索引。两个语言包均携带来自源数据文件头的 3.1 许可证。[Princeton WordNet 归档目录](https://wordnetcode.princeton.edu/) [WordNet 文件格式](https://wordnet.princeton.edu/documentation/wndb5wn)

语言包版本 26 采用词典版本 11。`kanjidic_characters` 表以精确书写标量字符为键索引 KANJIDIC2 汉字记录。每条载荷存储来源的主笔画数、日语音读、训读与人名读音，以及英文含义。未发布读音或含义的条目对应空数组。入门包与扩展包均包含版本 `2026-334` 的完整字符集。[KANJIDIC2 字段规范](https://www.edrdg.org/kanjidic/kanjidic2_dtdh.html) [固定上游发布版本](https://github.com/scriptin/jmdict-simplified/releases/tag/3.6.2%2B20261201004531)

语言包版本 27 采用词典版本 12。`track_classifications` 为每组 `(target, reference)` 索引已安装释义行所引用的去重分类载荷 ID。引擎使用这一轻量索引提供“语言要素”中的单词分组选项以及精确的日语释义映射。早期带分类的词典则直接从其释义行推导相同选项。

语言包版本 32 为来自 `exchange` 的兼容 ECDICT 屈折词形补充了索引检索行。每行保留规范词头、精确释义 ID 与分类；同一拼写下精确词头优先于屈折别名。来源的音标字段归属词头，屈折行将该字段留空，并按当前练习的拼写解析已发布的 CMUdict 发音。[英语屈折词形验证](../../verification/contextual-linux-quality.md#english-inflection-follow-up-with-r32)

语言包版本 37 在入门包与扩展包中均内置了 `romaji/japanese-romaji.json`（`kind: "romaji"`）。当启用宽容匹配的日语直接输入运行时，引擎从当前激活语言包加载经校验的规则表，通过对照各单元固定 `keys` 校验过的假名序列匹配器评估单元拼写，并将该规则表下发至 Web 与 Flutter 前端，以实现零延迟预览与动态打字提示。严格直接输入模式（`lenient: false`）不加载该表，仅接受首条按键路径。既有的 r36 检查点可无缝升级且不丢失部分输入，错词练习也依据同一份语言包内置规则校验作答。日语罗马音规则（`resources/curriculum/japanese-romaji.json`）· [内置罗马音验证](../../verification/draft-linux/README.md#embedded-japanese-lenient-romaji-with-r37)

草案词典查询对活用分词使用已存储的日语原形（lemma）及兼容读音，同时保留原文词形用于输入、回顾与原文朗读。当两种词形解析到同一上游释义时，共享词汇与收藏标识。单词详情中的词头与读音随所选释义显示，列出的原文出现位置则保持与其原始句子绑定。

一条学习轨道为 `{id, target, reference}`。草案 1 中的语言标签为 `ja`、`en` 与 `zh-CN`，ID `ja-zh-CN`、`ja-en` 和 `en-zh-CN` 分别标识三种学习配置。课文通过稳定 ID 与正整数版本号选定。句子与单元索引在固定版本号内均从 0 开始，所有单元拼接即还原为精确原句。每个单元携带可见文本 `text`、可选假名读音 `reading`、可选显示罗马音 `romaji`、可选语境罗马音发音 `pronunciation` 以及可选 `keys`。缺省或为空的按键列表表示自动略过的显示单元。上方注音显示 `romaji`，在提供 `pronunciation` 时以括号追加显示；下方提示胶囊以首个按键串开头。主题助词 は 显示为 `ha (wa)`，接受按键 `ha`，实际读音为 `wa`。课文摘要为 `{text, translations}`。数据版本 2 新增了摘要与罗马音；数据版本 3 新增了可选发音字段，并在不改变固定课文或单元索引的前提下修正了夏目漱石开篇课文中两处主题助词的按键方案。旧版语言包可省略这些字段。备选拼写不区分大小写且均从同一单元边界起算。语法标注声明 `form`、`source`、覆盖单元索引的左闭右开 `anchor` 以及按参考语言索引的讲解映射。句子译文按参考语言分别索引。编撰释义附着在练习单元上，使课文能够在泛用词典释义之前优先呈现契合语境的词义。

语音文件在来源注册表中声明其合成来源。运行中的外壳通过平台接口读取字节并在本地播放。推理模型权重以原生 GGUF 容器保存在 `resources/models/` 下。Linux、Windows 与 macOS 共用桌面 llama.cpp 适配器，从“资源”界面安装匹配的配套归档并在重启后加载所选发布版本。若配置文件未设置受管选项，适配器会依次检查配置文件目录与应用程序可执行文件同目录下的已解压文件。宿主可覆盖运行程序、模型路径与线程数。[配套资源格式](storage-and-backup.md#31-published-pack-and-local-installation-formats)

两种前端构建对内置录音片段、系统语音合成以及标记为本地的 Web Speech 语音使用同一套语境朗读入口。引擎优先播放可用的语言包录音，也可使用已安装的离线语音为学习语言合成音频。Linux 使用 eSpeak NG，macOS 使用内置 `say` 命令，Windows 通过 Windows PowerShell 与 `System.Speech` 使用 SAPI，Android 使用 `TextToSpeech`，iOS 与 iPadOS 使用 `AVSpeechSynthesizer`。日语篇目沿用固定读音与语境发音（包含主题助词）。导入课文、长文选段、回顾以及已保存原句均使用其精确的原文地址。对于没有整篇录音的文章，客户端会按顺序播放其可用的单句录音。生成的摘要在引擎能够准备读音时，使用显示的缓存文本与已安装语音朗读。[草案本地语音绑定](engine-protocol.md#24-draft-local-speech-binding) · [离线语音验证](../../verification/draft-linux/README.md#offline-sentence-and-word-speech)

当原生引擎检测到受支持语言已安装系统语音时，“资源”与“存储管理”会列出系统朗读语音。详情页展示语音提供方、`0 B` 应用自有占用空间，以及针对每种已检出语言的本地试听。语言包录音保留各自的独立条目与发布版本关联。[系统语音线框图](../wireframes/preview.html#system-speech)

集成了 Sherpa-ONNX 运行时的 Linux、macOS、Windows 及移动端构建支持受管 VITS 语音。“资源”详情展示适用语言、实测安装大小以及精确发布版本的试听。导入、选用、停用与移除均走受管发布流程。Android、iOS 与 iPadOS 原地生效选择变更。在缺少内置录音时，精读、概览与回顾共用所选学习语言的神经语音播报。桌面端配置（`app/README.md`）· 移动端配置（`app/README.md`）· [语音包线框图](../wireframes/preview.html#voice-pack)

桌面端提供方以及集成 eSpeak 的移动端构建可读取携带自有前端数据的韩语 VITS 归档。每个导入的发布版本都会将这些数据与模型及词表一并保留并计入空间占用。固定版本的 Sherpa-ONNX 运行时可使用另行获取的 Mimic 3 KSS 语音。韩语语音制备（`app/README.md`）· 移动端构建（`app/README.md`）

### 输入配置与课文解读设置

两种前端均保存学习者的默认日语输入方式、直接罗马音宽容度、标点处理方式及可选触感反馈。每次新开练习都会将匹配规则固化进其检查点。日语输入法模式接受经 NFC 归一化的已提交字素簇，且不将未提交的组字过程计入打字统计。直接输入的宽容匹配模式在存在内置规则表时使用语言包嵌入的 `romaji` 规则表（涵盖标准日语输入法平文式、训令式、日本式、小假名、促音、语境单 `n` 及组合拗音拼写，适用于内置课文、完整作品与导入课文），同时保持对显式单元按键列表的兼容。直接输入的严格模式选取语言包中的第一条按键路径。关闭自动跳过标点后，将为受支持的标点符号生成显式打字目标。学习偏好或参考语言变更时，已有检查点保持原有输入方案不变。

韩语文本采用标准两套式键盘布局，支持现代谚语音节以及组合或兼容字母（jamo）。紧音辅音与按住 Shift 输入的元音保留按键大小写。两端客户端均在导入文本、资讯源、每日学习量与参考语言偏好中提供韩语支持。入门包提供日语与英语课文，并自版本 6 起提供韩语查词。韩语查词使用固定单元与精确索引词形。韩语语音是否可用取决于本地宿主环境。

课文解读设置控制标准学习模式下摘要、单词与语法面板的显示状态。专注模式中的查词与课文回顾保留各自访问这些材料的独立入口。

### 离线语法目录

在打开短篇课文、导入课文或已确认的长文选段时，两种前端都会在句子语法列表中收到内置及已发布目录的匹配结果。每条匹配会向语法标注补充 `constructionId` 与 `evidence: {catalogId, revision, entryId, edition?, locator?}`。回顾界面按来源与构式分组，回顾与个人详情展示署名以及可用的版本和定位信息。编撰卡片保留其原始标注与条目 ID。当范围变化时，引擎重新计算匹配结果；已存储的原文、打字单元与练习方案保持原有版本号不变。[目录规则与覆盖范围](../subsystems/local-analysis.md#31-sentence-analysis)

版本 11 包含两份 schema-1 格式的 JSON 目录。每份目录包含 `id`、目录 `revision`、`language`、`edition` 与 `entries`。每条条目包含 `id`、展示形式 `form`、来源 `locator`、本地化讲解 `explanation` 及匹配规则 `rule`。日语 `japaneseSequence` 规则提供若干组相邻分词的备选序列，每个分词可约束其精确表层形式、原形、词性或活用形，且每组序列至少包含一个用于建立索引的表层形式或原形。韩语 `finalHangulWord` 规则提供词尾变体，支持可选的前置收音以及显式的整词匹配资格。安装器会将目录与语言包其他载荷一并校验。日语目录（`resources/curriculum/japanese-constructions.json`）· 韩语目录（`resources/curriculum/korean-constructions.json`）

版本 13 在同一语法载荷格式中新增 `sourceAlias`。其 `variants` 为精确的日语或韩语表层形式，可包含词间空格；可选的 `context` 取值为 `anywhere`、`sentenceStart` 或韩语专用的 `koreanProspective`。引擎在打开符合条件的编译态或交换态发布包时构建只读索引。当同一构式的多个变体在同一起始位置同时匹配时，优先采用最长的已校验变体。索引构建不改变既有的课文与输入版本号。日语表达（`resources/curriculum/japanese-expressions.json`）· 韩语表达（`resources/curriculum/korean-expressions.json`）

版本 31 新增韩语专属语境 `koreanGoConnective` 与 `koreanJiConnective`。它们要求前方存在一个以 고 或 지 结尾并带词干的谚文单元，且与精确助动词变体之间以空白分隔。原文锚点自该前置单元开始。带此类语境的结果会出现在语法列表中，并可关联课程分级，但固定表达筛选器会将其排除。

版本 14 将源自 JMdict `vs` 的 `verbalNoun` 释义标签加入日英与日中词典索引，在保留原始来源标签的同时复用现有的词性分类字段。[JMdict 词性标签](https://www.edrdg.org/jmdict/jmdict_dtd_h.html)

### 课程与考试等级

版本 12 分别收录了日语与韩语阅读课程分级。schema-1 分类目录声明其 `id`、独立的 `revision`、`edition`、`language`、`scheme` 以及本地化 `levels`。每条条目声明 `id`、`level`、`status`、可选的本地化 `unit`、`locator` 及精确目标 `targets`。每项目标通过 `kind`、`source` 与 `entry` 标识一条词典释义或语法构式。目录 ID 即资产在清单中的来源标识。课文中的编撰词汇可通过 `glossSenses` 将其各条参考释义链接到来源与词条 ID，同时保留原始释义文本与编撰标识。日语课程分级（`resources/curriculum/japanese-levels.json`）· 韩语课程分级（`resources/curriculum/korean-levels.json`）

## 引擎绑定与学习状态

Tauri 命令名为 `engine`。其入参为 `request: {operation, payload}`，其中 `library` 操作省略 `payload`。外壳在阻塞工作线程上执行这些操作，使文件读写与本地推理能够独立于界面渲染完成。两种客户端消费完全一致的数据结构。

| 操作 | 载荷 | 输出 |
| --- | --- | --- |
| `library` | 无 | 协议版本、平台、构建字段、语言包标识、推理与语料能力、学习轨道、课文摘要及来源注册表 |
| `importArticle` | 请求 ID、学习语言、可选标题与来源 | 文章 ID、固定版本号及用于学习流程的选择项 |
| `loadArticle` | 导入文章 ID 与可选版本号 | 原始正文、来源信息、字节跨度、固定课文与检查点 |
| `listFeeds` | 可选语言 | 生效的来源注册表 |
| `saveFeed` | 可选来源 ID、标题、语言、公开 URL 及启用状态 | 带稳定 ID 的已保存来源 |
| `listFeedArticles` | 可选语言与来源 ID | 缓存的文章预览列表 |
| `refreshFeeds` | 最多四个已启用来源 ID | 最新条目预览与各来源刷新结果 |
| `previewArticleOverview` | 选择项 | 固定篇目、当前检查点与语音可用性，不创建也不激活练习会话 |
| `open` | 选择项 | 固定课文、方案标识、检查点与展示计数 |
| `beginPractice` | 选择项、客户端会话 ID 与输入配置，可选解析 ID 与显式替换字段 | 固定学习内容与具名会话的检查点 |
| `resumePractice` | 会话 ID 与可选参考轨道 | 当前或已归档学习内容，定位至已保存光标 |
| `listPracticeSessions` | 可选文章、状态、当前标记、学习语言、数量上限与续页游标 | 一页具名练习摘要，包含原标题与选段范围，供归档列表展示 |
| `workPreview` | 轨道 ID、作品或导入文章 ID、版本号、可选目标与分段偏好、可选显式起止位置、可选窗口起点 | 建议或续接的绝对范围、数量、进度、全篇目标对比、章节列表及有界原句窗口 |
| `beginWorkPortion` | 轨道 ID、作品 ID、版本号、起点与左闭右开终点 | 供 `open`、`savePracticeProgress` 与 `overviewAnalysis` 使用的固定选择项 |
| `savePracticeProgress` | 方案与会话 ID、选择项、预期版本、变更 ID、结果光标、有界评估变更及可选 `requestedStatus` | 检查点、`rejected`、持久化会话状态与展示计数 |
| `input` | 旧版选择项、预期 `sequence`、`key`、可选 `elapsedMs` 及可选的会话与变更 ID 对 | 检查点、`rejected` 与展示计数 |
| `restart` | 选择项、预期 `sequence` 及可选的会话与变更 ID 对 | 新会话以及位于首个输入单元的检查点 |
| `retrySentence` | 选择项、预期 `sequence`、可选 `elapsedMs` 及可选的会话与变更 ID 对 | 位于当前句首个输入单元的检查点，保留已完成句子与累计指标 |
| `skipWord` | 选择项、预期 `sequence`、可选 `elapsedMs` 及可选的会话与变更 ID 对 | 跳过一个输入单元及其后所有自动排版单元后的检查点 |
| `lookup` | 带 `unit` 的地址 | 语境释义，随后附带最多六条所选参考语言下的索引词典释义 |
| `reviewVocabulary` | 选择项 | 每个可回顾单词的编撰释义或匹配词典释义，按句子与单元出现位置分组并附带已保存的生词标记 |
| `setReviewUnfamiliar` | 选择项、回顾 ID、生词标记 | 幂等地更新该单词的生词标记 |
| `speak` | 地址（带 `unit` 朗读单词，不带则朗读整句） | WAV data URL |
| `speakOverview` | 选择项、取值为 `passage` 或 `summary` 的 `part` 以及可选的生成摘要 `summaryDigest` | WAV data URL |
| `overviewAnalysis` | 选择项、最多两个有序 `references`、可选 `retry` 及可选 `retryTranslation` | 状态、生成摘要及其摘要指纹，以及各参考语言的译文文本与状态 |
| `examples` | 句子地址 | 最多四条精确原文匹配的语料库译文及贡献者记录。入门包返回空列表 |
| `analyze` | 句子地址 | 使用所选参考语言与编撰笔记作为上下文生成的模型讲解 |

选择项为 `{trackId, lessonId, revision}`。现有的轨道 ID 是用于选择受支持目标语言/参考语言组合的传输查询键。地址为 `{selection, sentence, unit?}`。检查点包含 `sessionId`、`sequence`、`sentence`、`unit`、`typed`、`accepted`、`errors`、`complete` 以及 `elapsedMs`（旧 SQLite 记录默认为 0）。当练习完成时，句子光标等于课文句子总数。应用在 `study.sqlite3` 中按语言包 ID、学习语言、课文 ID 与课文版本号存储当前检查点，并优先使用已有的学习语言记录。首次打开练习时会分配会话 ID，并在需要时迁移最靠前的旧版按参考语言存储的光标；此前的概览只读操作可展示该光标而不会提交迁移。

打字与快捷键操作会比对会话与序号，并在单个即时 SQLite 事务中同时更新进度与最新确认回执。两种客户端在单句内对常规打字结果进行批处理，并在每次保存时附带方案 ID 与累计专注练习时长。引擎依据精确方案校验匹配器光标、输入变体与错误计数。携带最新变更 ID 且内容完全一致的重复请求将直接返回该次确认回执。方案、会话或版本冲突会返回 `version_conflict`，客户端随后重新加载当前检查点；版本号变化会返回 `revision_changed`。切换专注模式或参考语言保留当前输入方案与同一学习语言检查点。当更新后的语言包使已保存的部分按键串失效时，应用在同一单元恢复并清空该按键串及其正确按键计数。课文库返回供“继续学习”与“已学课文”行使用的检查点与句子计数字段。离开未完成的学习页面会在队列中的输入落盘后保存有效用时并暂停当前练习；继续练习会重新激活同一会话，且不计入离开期间的时间。[草案练习变更协议](engine-protocol.md#draft-practice-mutations)

两种客户端在 WebView 存储中以 `study-preferences-v1` 共享本地偏好格式。其中记录当前学习目标 `target`、全局参考语言顺序 `order`、可选的按目标语言配置 `profiles`，以及本地注音与打字显示偏好。缺失某目标语言配置时继承全局顺序。允许留空槽位，且列表最多包含两种不同于学习语言的受支持参考语言。界面语言独立存储。句子面板每次显示一种参考译文；标准学习模式与课文概览中的摘要则按优先级顺序展示原文摘要及已启用的参考译文。线框布局在宽屏下将课文与摘要并排展示，在竖屏下上下堆叠。

快捷键命令产生的检查点编辑与打字使用相同的序号校验和事务机制。`reachedUnit` 记录当前句在历次尝试中到达的最远单元，旧记录中缺失该字段时继承当前光标所在单元。`skipped` 与 `mistyped` 数组存放去重的、从 0 开始的 `[sentence, unit]` 对，为空时可省略。成功完整输入某个单元会清除该单元的跳过标记。重打本句会开启一次全新的匹配器尝试，并设置 `sentenceRetried` 标志直至光标推进到下一句。实时节奏不计入显式跳过的单元，且每个已完成的打字单元只计一次。在启用对应共享偏好时，外接键盘开始发送直接按键后可收起触控软键盘。[快捷键绑定与偏好设置](storage-and-backup.md#5-preferences-transfer-and-evolution)

词典索引使用 `(target, reference, search, rank, entry)`，并对拉丁字母词头进行大小写折叠。记录行保留展示词头、读音或发音、释义与来源。译文数据库在句子表上以 `(language, text)` 建索引，并以两条上游句子 ID 构成链接主键；查询结果携带 `originalId`、`referenceId`、双方贡献者信息及参考译文。

应用错误携带 `code`、`retryable` 与诊断字段 `detail`。本地语音播放优先采用已导入语言包的 WAV 片段、已导入神经语音包，或由可用平台语音合成的 PCM 音频。平台接口暴露平台标识、波形校验、可选语音合成与模型推理能力。桌面适配器管理一个按需延迟启动的热 `llama-server` 工作进程（支持空闲 TTL 卸载与 `llama-completion` 回退），限制并发度、CPU 线程数与输出 token 上限，并回收超时任务。当尚未导入任何外部语言包时，所有桌面与移动端运行时均可使用空内存词典外壳（`typologue-empty`）干净启动，完整支持用户课文导入、设置、远程 LLM 路由与外部资源导入。两种移动端桥接均调用系统已安装语音，并通过公共播放路径返回有界 PCM WAV。[语音操作](engine-protocol.md#24-draft-local-speech-binding)

### 导入课文与公开资讯源

草案支持将粘贴文本、`.txt`、`.md`、`.markdown`、符合条件的 EPUB 章节以及可读的公开 HTML（日语、英语或韩语）导入与短篇课文一致的学习流程。单次导入限制为不超过 16 KiB 的可读 UTF-8 文本。引擎统一换行符并将 Unicode 归一化为 NFC，在磁盘保留原始可读正文，并以左闭右开 UTF-8 字节偏移量持久化段落与句子跨度。Markdown 提取器读取块级标题、列表、引用与围栏代码块；HTML 提取器从文章或主内容区筛选可读文本块，并保留可用的标题与作者元数据。英语单元采用可打印 ASCII 单词序列；日语利用可用的索引词典读音与假名直接罗马音；未识别字符仍保持可见。导入后的课文携固定输入方案打开，常规分析服务可在其源文本限额内生成课文概览。

新导入的日语文本会将已识别的外来语假名保留为完整音拍，提供直接按键及符合条件的宽容备选拼写。这同时适用于经 IPADIC 解析及本地回退解析的文本，包括来源 ruby 注音提供的读音。旧版本与已暂停的尝试保留各自已存储的按键与原文跨度。[输入规则](domain-schema.md#32-reading-alignment-and-japanese-input) · [Linux 验证](../../verification/draft-linux/README.md#loanword-kana-in-new-japanese-imports)

新导入的英语、日语与韩语文本会在原句中保留带小数点的数值（包含 ASCII 小数点与全角小数点）。分句保持精确标点与原文位置。既有版本保留其固定分句。

文件选择器接受最大 32 MiB 的 EPUB 容器，并按出版物阅读顺序列出符合条件的 XHTML 文档。共享读取器校验目录、本地资源边界、压缩方式与 CRC，支持存储（stored）与 deflate 压缩的 UTF-8 资源。所选 XHTML 文档在提取前的体积上限为 512 KiB。学习者可自行另行保留原始 EPUB 文件。[EPUB 打包与阅读顺序](https://www.w3.org/TR/epub-33/#sec-ocf-container)

章节选择器优先使用归档内 EPUB 3 导航文档或 EPUB 2 NCX 中发布的标题。EPUB 3 目录标签包含图片的文本替代内容。对于缺乏明确标题的文档（包括仅含多个片段标题的文件），仍可使用文件名作为标签。选择器仅列出路径长度在引擎 512 字节 UTF-8 上限内的文档。出版物署名的创作者信息用于补全缺失的章节署名。已保存版本将解析后的章节标题、作者连同精确路径、可读正文及来源注音一并保留。[EPUB 3 导航](https://www.w3.org/TR/epub-33/#sec-nav-toc) · [EPUB 3 文本替代](https://www.w3.org/TR/epub-33/#sec-nav-restrictions) · [EPUB 2 NCX](https://idpf.org/epub/20/spec/OPF_2.0.1_draft.htm#Section2.4.1)

日语网页与 EPUB 导入会在发布方基础文本跨度上保留可用的假名 ruby 注音。来源读音为该段文本提供显示的假名、罗马音与可接受按键；其余文本则采用已安装词典或本地读音规则。已保存版本保留这些标注与固定打字方案，支持离线重开与备份。[HTML ruby](https://html.spec.whatwg.org/multipage/text-level-semantics.html#the-ruby-element) · [草案课文记录](storage-and-backup.md#2-article-and-parse-records)

公开 URL 与资讯源抓取在桌面端使用 `curl`，在 Android、iOS 与 iPadOS 上使用系统 TLS。引擎对响应体积、请求耗时、并发请求数与重定向次数施加硬性上限，并对每个 HTTPS 目标重新校验与解析。移动端宿主连接经校验的数值 IP 端点，同时使用原始主机名执行证书验证与 HTTP 请求。Apple 传输层优先直接路由，并使用系统信任库评估证书链。当解析器通过公认 NAT64 前缀返回 IPv4 地址时，引擎还会额外校验内嵌的 IPv4 地址。RSS、Atom 以及旧版 NHK Easy JSON 适配器格式会写入本地预览快照。Atom 从实际生效的订阅源 URL 解析继承与嵌套的 `xml:base`，再应用公开文章 URL 策略，校验通过后才接受备选链接。[Atom 基准 URL](https://www.rfc-editor.org/rfc/rfc4287.html#section-2) 打开资讯条目时会按需拉取全文。资讯源设置与已导入课文持久化存储，且预览条目轮换时基于资讯源的文章标识保持稳定。[Android TLS 套接字](https://developer.android.com/reference/javax/net/ssl/SSLSocketFactory) · [Apple Network 框架](https://developer.apple.com/documentation/network) · [NAT64 地址格式](https://www.rfc-editor.org/rfc/rfc6052.html#section-2.1)

通用 UTF-8 网页导入在识别对应 HTML 语义元素的同时，也识别 `articleBody` 微数据、`role="main"` 与 `role="article"`。提取器会过滤导航地标、图片说明及纯链接块，保留正文中的行内链接文字，并将连续 HTML 换行作为段落边界。其排序优先选择较长的主正文而非极短的文章摘要卡片，并在存在显式声明的正文主体时优先采用。[Schema.org articleBody](https://schema.org/articleBody) · [WAI-ARIA 地标区域](https://www.w3.org/WAI/ARIA/apg/practices/landmark-regions/)

公开 HTML 导入还会从 JSON-LD 的 Article、NewsArticle、BlogPosting 及受支持的文章子类型中读取标题与作者署名。当页面描述多篇文章时，提取器结合抓取 URL、页面声明的主实体及发布标题定位当前文章；在同一脚本内解析作者引用并保持发布的作者顺序。Open Graph 标题与显式 HTML 作者元数据具有更高优先级；当结构化候选项冲突时，提取器回退采用可用的 HTML 标题与署名。作者与标题随导入版本一同保存，并展示于“发现”页与课文概览中。[文章结构化数据](https://developers.google.com/search/docs/appearance/structured-data/article) · [JSON-LD 图](https://www.w3.org/TR/json-ld11/)

BBC News 适配器读取文章正文组件及其发布署名，并从固定用于打字的文本中剔除图片说明、话题链接与侧边导航。NHK Main 使用当前发布方 RSS 端点；对于要求读者确认发布方使用条款的 NHK 文章，导入流程会保留标题并提供前往原站的链接。由于 NHK Easy 的 JSON 端点当前需要授权，其在内置注册表中默认停用，但已保存的资讯源偏好与已保存课文依然可用。[BBC News 订阅源](https://operations.bbc.co.uk/platform/feeds/UkNews.htm) · [NHK Main RSS](https://www.nhk.or.jp/rss/news/cat0.xml)

当发布方返回 HTTP 401 或 403 时，URL 表单与离线副本控件会提示访问受限并提供原文链接。受限资讯源刷新失败时会保留既有的标题快照。[公开抓取失败处理](engine-protocol.md#2-article-lookup-and-resource-operations)

粘贴导入或文件导入课文的当前版本可在“我的练习”或“发现”页中编辑。未作修改直接保存会保持原版本号与检查点不变。仅修改标题会在新版本中完整保留固定措辞、句子与单元数据以及原始 EPUB 读音；修改正文则会重新解析修改后的文本，并保留唯一且未改动行上的 EPUB 读音。源自文件的版本保留其原始文件名、内部路径与署名。每个变更版本均拥有独立的检查点与分段规划历史，而此前练习过的旧版本仍可恢复其原有正文与检查点。本地编辑在重试时复用原请求 ID，并在发布前核验预期版本号。网络文章则保留其导入来源与版本号。

客户端重试已完成的导入或安装其他语言包时，现有导入课文的检查点会被完整保留。导入校验覆盖 Unicode 归一化、原文跨度、日语词典与假名输入、校验失败、并发重试以及重新打开 SQLite 后的部分输入恢复。[存储契约](storage-and-backup.md#2-article-and-parse-records) · [引擎协议](engine-protocol.md#2-article-lookup-and-resource-operations)

“发现”页支持按导入时输入的地址或发布方最终跳转地址检索已保存的公开文章。提交已知地址会打开该学习语言下的当前已保存版本。如果当前来源筛选隐藏了该结果，将自动切换至“全部来源”。通过搜索导入新 URL 时，返回列表会保留原搜索词，以便新保存的文章保持可见。已移除离线副本的条目仍保留相同地址匹配，并显示“下载离线副本”。[URL 搜索验证](../../verification/draft-linux/README.md#reopening-saved-public-urls-in-discover)

导入文章 ID 同时可作为分段规划的作品 ID。当正文超出当前每日学习量或已存在确认过的选段时，应用可打开与内置长文一致的句段选择器。已开始的整篇会话保留其原有检查点；已完成的导入选段会出现在学习历史中，并可重新打开其固定句段。导入后，正文及已确认的选段范围均可离线访问。

可选启用的 `public_article_and_feed_smoke` Rust 测试验证了 HTTPS URL 导入、预览清理后基于资讯源的稳定重开，以及来自 NHK Main、Yahoo Japan、BBC、NPR、Yonhap 与 Hankyoreh 的条目。验证环境中 NHK Easy 在重定向后返回了 HTTP 401，VOA 连接则在 TLS 握手阶段失败。离线回归测试独立于在线端点，覆盖 RSS、Atom 与 NHK Easy 载荷解析。

英语“发现”页包含 Wikipedia Featured（维基百科特色条目）。维基百科通过 Atom 发布带日期的预览标题、条目 ID 与条目页，目录中不指定难度等级。选中后，引擎抓取对应摘录，从学习文本中移除维基百科的图片说明与导航元素，并保留带日期标题、维基百科贡献者署名及原始条目链接。[发布方 Atom 订阅源](https://en.wikipedia.org/w/api.php?action=featuredfeed&feed=featured&feedformat=atom) · [维基媒体文本署名与许可](https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use#7._Licensing_of_Content)

日语“发现”页使用日文版特色条目 Atom 订阅源并读取其本地化条目页。韩语“发现”页使用韩文维基百科经评审的特色条目分类，打开每篇文章的导言部分，同时排除信息框表格、参考文献角标与后续章节；此外还收录韩语 KBS WORLD Radio 娱乐资讯源，其文章导入器读取发布方正文，并将图片来源署名与相关报道模块排除在打字篇目之外。上述三个来源与其他“发现”页来源共用相同的筛选、版本保留与离线打开流程。[日语特色条目订阅源](https://ja.wikipedia.org/w/api.php?action=featuredfeed&feed=featured&feedformat=atom) · [韩语特色条目](https://ko.wikipedia.org/wiki/위키백과:알찬_글) · [KBS WORLD Radio RSS 目录](https://world.kbs.co.kr/service/about_rss.htm?lang=k)

可选启用的 `wikipedia_featured_refreshes_imports_a_readable_excerpt_and_reopens` 测试对线上订阅源与导入流程进行了实测。Linux 守护进程于 2026 年 12 月 7 日接收到 10 条条目。11 月 28 日与 12 月 3 日的摘录分别导入为一个阅读段落，各含 10 句与 9 句。不含 `curl` 的全新守护进程离线重新打开了全部 10 条预览；清理预览后，仍以完全一致的正文、学习选择项与署名信息重新打开了两篇已导入文章。[11 月 28 日摘录](https://en.wikipedia.org/wiki/Special:FeedItem/featured/20261128000000/en) · [12 月 3 日摘录](https://en.wikipedia.org/wiki/Special:FeedItem/featured/20261203000000/en)

“发现”页在两种布局下均展示就绪篇目的句子数、字符数与预计打字用时。用时估算基于当前学习语言所选学习单位及其输入配置下的近期节奏，较长篇目以小时为单位显示。宽屏预览窗格将所选条目固定在列表一侧，展示精确版本的开篇内容，并按学习者的参考语言顺序显示可用的编撰摘要译文；点击后短篇课文进入课文概览，长文进入选段编辑器。资讯源条目在点击“打开”抓取正文前展示缓存的发布方元数据；导入后，已保存的课文在结果中替代原标题并保留来源、难度、发布日期与发布方链接。竖屏布局点击行项后直接打开。[预览绑定](engine-protocol.md#2-article-lookup-and-resource-operations)

“发现”页卡片在有数据时展示首句原文。竖屏单列堆叠卡片；宽屏按可用结果宽度排布最多三列，并在选中预览时自适应重排于预览窗格旁。来源选择器直接应用所选来源，同时保留搜索词与学习语言。青空文库筛选同时涵盖两部内置版本，并保留各自的独立来源溯源。[响应式发现页](../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg)

### 完成与回顾

已完成课程课文的回顾界面在库中存在后续课文时会显示“下一课”。点击后打开常规只读课文概览，并将当前回顾页保留为“返回”目标；点击“开始练习”则通过常规练习流程激活下一课自身的检查点。

Web 与 Flutter 回顾页面打开时呈现完整原文、已保存概览及六项完成指标。两端使用与标准学习模式一致的、由引擎推导的篇目总计与已完成打字覆盖统计。尚无有效评估输入的练习显示准确率不可用；节奏指标在累计有效时长达到 1 秒且在所选单位下完成首个完整目标后才显示可用。独立的单词与语法标签页在宽屏下将原句与当前聚焦条目并排展示，在竖屏下则于独立页面打开该原句。单词详情展示可用读音、释义、来源及在当前选择项中的所有出现位置。原句页面在已确认版本中定位这些出现位置，并可返回调用方。内置音频在原句及可朗读单词上保持可用。

课文回顾与已完成选段摘录均采用已保存的日语单词读音以及现有假名与罗马音显示偏好。跳过标记随书面单元保留，每条回顾句子保持所选尝试的跳过状态。[只读日语注音](../../verification/draft-linux/README.md#japanese-readings-in-overview-and-review)

编撰释义会将全篇相同的语境释义归并展示。词典结果按上游来源与释义 ID 分组，并附带来源链接。当语言包缺少编撰释义时，匹配的索引词典词条会作为该出现位置的候选释义；若均无匹配，则保留精确词形与读音作为未解析条目，点击后仍可打开带已保存出现位置的单词详情，并支持标为生词、收藏或记笔记。生词状态持久化在磁盘的 `unfamiliar_words` 表中。误打锚点以去重的句子与单元对形式记录在当前检查点中。草案支持按句子、生词与错词筛选。携带来源元数据的日语词典释义提供独立的词性、名称类型与词汇特征筛选，释义行展示分类标签，详情页展示来源版本。库列表单独列出已完成的长文选段，并可重新打开已保存范围。

两种前端均可从“我的练习”中的“以往练习”打开已归档会话，包括被较新尝试取代的未完成会话。归档回顾将原始选段范围与所选会话已保存的指标及错词锚点结合展示。查看回顾不影响当前激活的练习会话；生词标记、笔记与收藏仍归属各自常规的学习者记录。[归档会话操作](engine-protocol.md#draft-practice-mutations)

### 收藏与学习笔记

两种前端都在导航栏暴露“收藏”，并在课文与选段回顾中提供“语言要素”入口。学习者可收藏单词、构式或句子，编辑笔记，并打开精确原句。笔记可独立于收藏关系存在；同一条目可同时拥有通用笔记以及附着在各处原文出现位置上的独立笔记。在学习者打开原句并返回期间，编辑器保留未保存的草稿文本。

草案按经校验的来源释义归并词典观察记录，并按经佐证的构式归并语法标注。收藏同一经校验释义的另一处出现位置时，会将其固定原文锚点追加到同一记录。在按范围清理缓存并重启后，笔记与摘录仍可离线阅读。便携式备份保留符合条件的快照与自撰笔记。“语言要素”既可浏览单篇课文，也可浏览同一学习语言下所有已学来源中的单词、语法与句子。“收藏”可分页浏览其他已学来源中与所选释义或构式精确匹配的原文，并对存在歧义的释义匹配加以标注。“相关表达”链接已建档的日语与韩语构式，展示每条链接的目录溯源，且当关联形式出现在源篇目中时可直接打开佐证原句。[个人记录契约](engine-protocol.md#7-optional-knowledge-review-personal-records-and-cleanup)

### 完整原著作品与已保存选段

Linux 0.1.4 可从已安装的语言包中读取青空文库完整原著作品：夏目漱石《我是猫》与宫泽贤治《猫事务所》。语言包编译器生成独立的带校验和文件 `works.json`。每部作品包含常规课文标识与句子字段、由 `{title, start}` 组成的 `chapters` 数组，以及原句上的 `paragraphEnd` 标志。章节与句子索引均从 0 开始，每个起始位置均指向同一版本内的句子。无分章作品包含一个索引为 0、标题为 null 的章节。两部完整作品与单独编撰的夏目漱石开篇课文并存。样本来源（`resources/language-packs/definitions/ja/corpus/README.md`）

| 原著作品 | 章节数 | 句子数 | 段落数 | 非空白字符数 |
| --- | ---: | ---: | ---: | ---: |
| 《我是猫》 | 11 | 9,106 | 2,245 | 318,338 |
| 《猫事务所》 | 1 | 221 | 111 | 6,210 |

编译器会将标题、作者与出版声明从练习正文中分离，解码源字形注记，并保留重建后的正文与来源 ruby 注音跨度；其余读音则使用已安装的 Open JTalk 日语词典补齐。语言包版本 17 为两部作品新增第二版：当完整分词器读音与来源假名以及单个无歧义汉字串两侧的字面假名一致时，编译器可跨越来源 ruby 边界恢复读音，从而将未覆盖的汉字与叠字符号在《我是猫》中从 262 处降至 80 处、在《猫事务所》中从 2 处降至 1 处。样本来源（`resources/language-packs/definitions/ja/corpus/README.md`）

语言包版本 28 新增第三版作品，为剩余全部 81 处汉字与叠字符号补齐了经审校的语境读音。每条编撰条目精确定位第二版原句中的一段切片。编译器会拒绝拆分既有打字单元或与来源 ruby 跨度重叠的条目，并验证生成作品中不存在缺少按键的汉字。三个版本共用相同的原著正文、句章边界与来源 ruby 注音。“我的练习”会标注旧版本选段并打开其原始输入方案与检查点；“发现”页与新作品列表则使用最新版本开启新练习。读音数据与来源审校（`resources/README.md`）

课文库独立于短篇课文广播完整作品元数据。`workPreview` 读取原文与进度而不会创建分析任务。草案默认以 240 个日文字符为目标，统计非空白原文字符，将选段边界保持在完整句子上，在所选一侧考虑目标值 15% 范围内的章节与段落结尾，并将文末余段一并纳入。预览每次最多返回 36 句，起点与终点均可按句独立微调。确认选段会创建一个不可变选择项，ID 为 `<work-id>--<start>-<end>`，引擎仅将该切片返回至练习界面。落在本地模型文本与句数限制内的已确认选段，与短篇课文共用同一套概览引擎，并按该精确范围生成缓存键。

`study.sqlite3` 中的 `work_portions` 表存储语言包、作品、版本号、选段 ID、绝对起点与左闭右开终点、最远覆盖终点、完成标志及确认顺序。引擎在单个事务中提交已完成句子与练习检查点。覆盖进度取全部已记录句子跨度的并集，重练选段后依然保留，并在两种日语参考语言配置间共享。“继续学习”列出各已保存版本最近确认的未完成选段。打开作品或选择已保存选段即可恢复该精确选段及其匹配器检查点；在选段编辑器中重新选中完全一致的较早未完成选段同样会直接续接。从完成界面选择下一段时会预览最早的未读范围，自动停靠仅限于下一段已覆盖跨度之前的未读句子。返回操作会恢复完成页的滚动位置，并在键盘操作进入后恢复键盘焦点。旧版语言包可省略 works 载荷并正常打开；包含此类完整作品的语言包需要 0.1.4 或更高版本应用。

预览界面从单一数据库快照投影已记录跨度及其当前与归档检查点。当完整输入句数与总遍历句数不一致时，页脚同时展示两者。跳过、自动略过或状态不详标记随原句一并呈现。上述已提交记录已可通过备份格式 1 完整迁移。不含显式跳过地完成一句会在全篇计数中覆盖其先前的跳过记录，而每次尝试在完成摘录与课文回顾中仍保留各自标记。

当整部作品遍历完毕时，若仍存在曾跳过的句子，选段编辑器会默认打开至最早的跳过句。任意原句行均可作为单句可编辑草稿的起点。确认一个已完成的范围会开启全新练习并将原检查点归档。关闭未确认的草稿会返回调用方并回到其已保存阅读位置。

两种 Linux 前端在首句与末句上分别展示独立的行内起点与终点标记。标记吸附于整句边界，且不会越过对侧边界。在视口边缘按住拖动会滚动预览，并在需要时请求重叠的文本窗口。聚焦标记响应方向键，相邻步进按钮提供同等调整。每次确认吸附均通过 `workPreview` 更新选段长度与预计用时。确认选段即固化当前显示的精确范围。

在已配置本地模型且至少存在两个可选终点时，选段编辑器在展示确定性草稿后会请求一次可选的智能分段建议。引擎会对照精确作品版本、当前进度与分段设置校验模型返回的 ID。未被用户改动过的草稿会直接采纳有效建议并保持滚动锚点；用户触碰边界控件后，可通过“恢复建议”应用最新有效结果。若结果不可用或校验无效，则继续保留确定性选段。

双语预览在宽屏下采用相邻双栏排布，在竖屏下将每条译文与对应原句上下堆叠。语言选择器列出当前激活的参考语言配置。每次请求最多覆盖 8 条可见原句，并优先处理选中行。编撰译文或带署名的精确语料库匹配可立即呈现；缺失译文时优先调用已配置的专用方向翻译模型，其次回退至共享本地指令模型。单次模型请求限 1 句且不超过 768 UTF-8 字节。单个可替换预览槽位在精读与概览任务之后调度。学习者确认选段后，标准学习模式直接复用已存储的同句结果。缺失译文时保留原句及其位置。在链接了翻译运行时的 Linux、macOS、Windows 及移动端构建中，“资源”与“存储管理”会展示每个已安装翻译发布版本的实测字节数与翻译方向。原生客户端负责校验本地归档、将更新限定在当前方向，并提供版本选择与卸载功能；运行中的租约会保护模型直至引擎释放。桌面配套配置（`app/README.md`）· Android 配置（`app/README.md`）· iOS 与 iPadOS 配置（`app/README.md`）

### 短篇课文的运行时概览

当符合条件的课文在启用摘要且本地模型可用时打开，概览任务会自动启动。超过 12 句或 1,600 UTF-8 原文字节的短篇课文最多可拆分为 4 个按句对齐的分块。每次请求先读取缓存结果，并可在不等待推理完成的前提下入队下一阶段概览任务与最多两个翻译任务。结果挂起期间，两种前端通过 EngineBridge 等待已提交的概览更新，并在等待返回后重新读取当前快照。前端按来源识别语言包摘要，待生成摘要就绪后将其替换，并在该精确文本的译文逐一到达时追加展示。已安装语音可朗读生成的摘要文本。失败任务支持重试，同时保留已完成部分。[概览预算](../subsystems/local-analysis.md#4-scheduling-and-lifecycle)

摘要面板按参考语言展示准备状态与重试入口。单语言操作携带已校验的摘要指纹，并保留其他可用译文。清理缩减分析缓存后，学习者也可单独重新准备缺失的某条译文。[概览分析协议](engine-protocol.md#3-article-analysis-protocol)

课文概览使用与精读句子检视器一致的显示偏好渲染固定日语单词读音。此行为在摘要准备期间以及通过来源链接打开概览时均生效。[只读日语注音](../../verification/draft-linux/README.md#japanese-readings-in-overview-and-review)

工作线程采用带一个可替换预览槽位的有界优先级队列，并在应用内合并针对同一挂起结果的重复请求。运行程序使用 GBNF 约束 JSON 输出。引擎校验所请求文本的结构形态，并检查摘要依据均由精确课文或已确认选段内去重的句号组成。原文与摘要译文通过独立任务发送。基于证据的语境卡片生成与分析事件仍是 [本地分析设计](../subsystems/local-analysis.md) 与 [路线图](../product/roadmap.md) 中的里程碑。

经校验的结果存入 `study.sqlite3` 的 `article_analysis` 表，字段为 `fingerprint`、`lesson`、`kind`、`language` 与 `value`。指纹键包含提示词版本、运行时与模型标识、语言包与课文标识、课文版本号、原句集合、任务类型及输出语言；译文键还包含精确的生成摘要文本。因此模型或篇目变化都会生成独立缓存条目。调整参考语言顺序可直接复用全部已有译文；新增参考语言仅将缺失译文入队。挂起与失败状态仅存在于进程内存中，重启后下次合规打开即可续跑缺失任务。

概览提示词与单句语法规则在概览指纹中各自维护独立版本。其变更会重新生成概览各阶段及基于概览派生的译文，同时保留独立单句分析的既有缓存键。单句结果中允许完整的原文首字母缩写词包含内部句点。[概览证据与调度](../subsystems/local-analysis.md#4-scheduling-and-lifecycle)

在短篇课文基准样本测试中，Qwen2.5 1.5B Q4_K_M 候选模型出现了遗漏原文细节或反转原意的情况。Qwen3 4B Instruct 2507 Q4_K_M 候选模型在夏目漱石开篇课文中保留了两项事实，并在 VOA 课文中准确捕捉了对话双方的交流；但在 Irodori 问候语中仍将两句问候泛化为早安问候，且后续译文延续了这一错误。当前的输出校验器主要检查结构、句界与原文引用，仅凭原文锚点尚不足以证明论断受原文支持。因此已接受设计中的质量评估体系对于通用文章覆盖仍是必需的。

### 语境句子卡片

草案引擎会在当前可见句子的原始卡片之上叠加本地化语法笔记与建议词典释义。引擎对照精确固定单元跨度与所提供证据校验模型选择，并允许包含该句的任意已确认选段读取同一份缓存结果。本地提供方测试覆盖了非法跨度、经校验的空结果、重启与重叠选段，以及被缓存清理作废的迟到结果。[语境卡片协议](engine-protocol.md#51-draft-contextual-card-binding)

原生客户端在标准学习模式与回顾期间执行有界后台扫描，以在当前可见句及其预读范围之外提前准备句子译文与语境分析。扫描严格限定在已确认范围内，离开页面时暂停，返回时直接读取已有结果；打字进度保持原有固定检查点不变。[篇目分析协议](engine-protocol.md#3-article-analysis-protocol)

在 Linux CPU 冒烟测试中，Qwen3 4B 在约 20 秒内为「猫です。」中的 猫 选出了 Tomoshi 释义 `1467640:1`。在专项提供方样本测试演练语法笔记校验期间，原始语法卡片始终保持可用。

### 练习历史

“我的练习”展示所选学习语言在最近七个 UTC 日历日内的活跃天数。每篇课文每日最多计入一次练习篇数，并在其最终检查点提交时计入一次完成篇数。已完成的来源条目在已知时显示其记录的完成日期。练习历史与检查点一同存储，并纳入便携式备份与恢复范围。

### 错词练习

“我的练习”可为所选学习语言打开词汇专项练习。已完成的课文或选段可打开限定于其固定版本号或选段范围的错词练习，包括彻底重练后的早期练习尝试。每张卡片保留原始输入模式，并在答错后提供提示。点击其来源可在上下文中打开精确观察到的原句，关闭原句视图后保留已输入答案与提示。错词练习的尝试与课文进度及每日练习历史保持独立。[草案错词练习协议](engine-protocol.md#22-draft-mistake-drill-binding)

## 验证

验证套件同时覆盖独立无包运行（`npm test`，零外部 `resources/`）与完整外部语言包运行（`TYPOLOGUE_TEST_PACK=<dir> npm test`，通过递归发现 `manifest.json`），此外还包含无头 Chrome 158 双前端 UI 回归测试以及真实硬件上的本地语言小 Agent 测试（`A1`–`A7`）。详尽的线性验证日志与历史原型测试记录（`v0.1.0`–`v0.1.5-rc.14`）归档于 [`verification/draft-linux/README.md`](../../verification/draft-linux/README.md)、[`verification/android.md`](../../verification/android.md)、[`verification/local-llm-harness-and-web-agent-eval.md`](../../verification/local-llm-harness-and-web-agent-eval.md) 以及 [`CHANGELOG.md`](../../CHANGELOG.md)。

## Linux 推理评估

基准测试环境为 Intel Core i5-12500H（支持 AVX2、无暴露 GPU 设备）上的 Debian 13 x86_64 容器，使用 Qwen2.5 Instruct 1.5B Q4_K_M，最大输出 96 token，temperature 为 0。CLI 与常驻服务条目在模型加载、缓存状态、对话模板格式化及采样实现上存在差异。表中耗时为按提示词顺序实测的单次请求秒数。三条提示词分别要求：用英语解释日语主题助词、用中文解释 `mada` 的含义，以及用中文解释英语自我介绍中为何出现 `am`。实验同时检查功能输出质量与可见内存占用。

| 引擎 | 英语讲解日语 | 中文讲解日语 | 中文讲解英语 | 实测备注 |
| --- | ---: | ---: | ---: | --- |
| [llama.cpp v1.1.1](https://github.com/ggml-org/llama.cpp/tree/v1.1.1) | 2.45 | 1.22 | 3.27 | 冷启动 CLI，首条提示词输出速度 27.45 tokens/s，早期运行峰值 RSS 为 1,801,356 KiB。正确识别了主题助词，但对英语系动词给出了错误解释 |
| [mistral.rs v0.9.5](https://github.com/EricLBuehler/mistral.rs/releases/tag/v0.9.5) | 2.38 | 1.54 | 3.28 | 常驻进程实测内存 3,276,448 KiB。误将主题名词识别为助词，并在示例中将 `am` 称为助动词 |
| [KoboldCpp v1.126.1](https://github.com/LostRuins/koboldcpp/releases/tag/v1.126.1) | 1.88 | 1.28 | 2.34 | 常驻工作进程实测内存 1,256,796 KiB。正确识别了主题助词，随后错误地将 `am` 称为缩略词 |
| [Ollama v0.40.21](https://github.com/ollama/ollama/releases/tag/v0.40.21) | 4.47 | 0.81 | 2.25 | 首次请求包含模型加载耗时。使用同一 GGUF 文件，得出了同样错误的缩略词解释 |
| [llamafile 0.10.7](https://github.com/mozilla-ai/llamafile/releases/tag/0.10.7) | 2.49 | 2.83 | 3.00 | 冷启动 CLI 并使用其自有对话模板。早期冷启动峰值 RSS 为 1,071,324 KiB。混淆了主题名词与主题助词 |

在两轮重复的 llama.cpp CPU 线程扫描测试中，采用 64 token 预填充与 64 token 生成对比不同线程数。Qwen2.5 1.5B 在 1、2、4 线程下的生成速度分别为 16.93、26.10 与 35.40 tokens/s；0.5B 档位在相同条件下分别为 38.14、54.07 与 64.09 tokens/s。应用默认采用 2 个 CPU 线程以给 UI 与后台任务留出余量，并暴露有界覆盖选项。该扫描衡量吞吐量，课文提示词检查则单独衡量回答质量。

[vLLM v0.34.0 CPU 运行测试](https://github.com/vllm-project/vllm/releases/tag/v0.34.0) 单独使用了 Qwen2.5 0.5B safetensors、float32、eager 模式与 1 GiB KV 缓存。初始化耗时 16.59 s，两条提示词分别耗时 13.21 s 与 2.79 s，峰值 RSS 为 4,864,628 KiB。其正确识别了日语主题助词，但对中文提问的英语学习提示词却用英语作答且时态有误。这些指标对应的是不同的模型与运行时配置。

归档的 [llama.rs 实现](https://github.com/rustformers/llm)（提交 `b11ffb1`）基于 Rust 1.79 构建，在当前工具链下的构建中止于固定版本的 `time` 依赖。生成的 CLI 在独立运行时检查中拒绝了 Qwen2 架构及其 GGUF 文件头；其归档主分支采用 GGMLv3，实验性 GGUF 分支仅支持 Llama 架构。最终选定 llama.cpp 作为应用推理提供方，原因在于其本地 CLI / 服务端生命周期、稳定的 GGUF 兼容性以及可控的 CPU 资源边界。当推理功能关闭时，编撰释义、语法与译文仍独立可用；模型讲解按需触发，其准确度取决于所用模型本身。

关于历史发布里程碑（`v0.1.0`–`v0.1.5-rc.14`）、语言包版本演进记录（`r1`–`r37`）以及已退役设计（如原内置入门包），请参阅 [CHANGELOG.md](../../CHANGELOG.md)。
