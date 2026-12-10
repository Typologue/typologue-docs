# 竞品格局与产品定位

调研快照日期为 2026-12-06。竞品观察均来自公开产品页面、官方文档及公开源代码；Typologue 相关条目描述当前设计方案。建议优先参考以下对象：以 Qwerty Learner 作为键盘驱动词汇练习的核心对标，以 Shiritai 和 SuraSura Typing 考察日语学习场景的重叠度，以 TypeLit.io 和 Entertrained 考察整书输入体验。

## 1. 以 Qwerty Learner 为核心对标

Qwerty Learner 面向希望通过反复输入来记忆单词并提升拼写流畅度的键盘用户。其仓库文档涵盖考试与校园词汇、日常及技术英语、编程 API 列表，以及包含 JLPT 各级别在内的日语词汇。它的练习单位是词库章节中的单个单词：学习者选择词库与章节后，在可用的读音、释义与发音辅助下逐词输入，并可在默写模式中对同一批词条进行回忆巩固。应用会记录错词，并基于所选词库提供复习功能。[官方应用](https://qwerty.kaiyi.cool/) · [项目文档与词库列表](https://github.com/RealKai42/qwerty-learner) · [词库章节与复习实现](https://github.com/RealKai42/qwerty-learner/blob/06dcad0c3dfc25e709dfe0413483c03d4277f8da/src/pages/Gallery-N/DictDetail/index.tsx)

| 设计维度 | Qwerty Learner 的现有能力 | 对 Typologue 的设计启示 |
| --- | --- | --- |
| 练习入口 | 提供公开的网页入口、面向不同目标整理的词表目录，以及供重度键盘用户使用的 VS Code 扩展。 | 让学习者能够轻松直达所选段落与上次续读位置。以 Qwerty Learner 为基准，衡量从打开产品到敲下第一个有效按键所需的操作成本。[项目文档](https://github.com/RealKai42/qwerty-learner) |
| 反馈与复习 | 提供即时的拼写练习反馈、发音与默写、单词与章节学习记录，以及基于错题的复习机制。 | 保持输入反馈的即时性。将出错的单词或语法点重新关联回学习者当初遇到它们的具体句子，使复习始终保留上下文语境。[项目文档](https://github.com/RealKai42/qwerty-learner) · [记录数据模型](https://github.com/RealKai42/qwerty-learner/blob/06dcad0c3dfc25e709dfe0413483c03d4277f8da/src/utils/db/record.ts) |
| 数据与交付方式 | 浏览器在 Dexie/IndexedDB 中本地保存学习记录，代码支持数据的导出与导入；发音路径可通过网络请求有道音频。 | 将本地记录与备份视为基础共有能力，重点验证 Typologue 在断网环境下续读段落以及调用已安装语言资源的完整可用性。[本地数据库](https://github.com/RealKai42/qwerty-learner/blob/06dcad0c3dfc25e709dfe0413483c03d4277f8da/src/utils/db/index.ts) · [备份实现](https://github.com/RealKai42/qwerty-learner/blob/06dcad0c3dfc25e709dfe0413483c03d4277f8da/src/utils/db/data-export.ts) · [发音实现](https://github.com/RealKai42/qwerty-learner/blob/06dcad0c3dfc25e709dfe0413483c03d4277f8da/src/hooks/usePronunciation.ts) |
| 学习者目标 | 其文档化工作流优先服务于反复演练精选词表；公开路线图讨论中已出现文章打字相关的功能诉求。 | 将每次学习会话的核心放在学习者自主选择的作品上，围绕连续的原文句子展开练习，并按段落组织复习。[项目文档](https://github.com/RealKai42/qwerty-learner) · [路线图讨论](https://github.com/RealKai42/qwerty-learner/issues/737) |

对于需要刷精选考试词表或职场专业词汇、且希望直接从浏览器或编辑器开练的学习者，Qwerty Learner 具有很强的直接吸引力。社区贡献的词库赋予了它可观的覆盖广度，而维护者的路线图也指出，随着词库规模增长，需要在词条格式、翻译与发音质量上持续治理。Typologue 服务的则是自带特定目标文本、并希望跨越多个学习时段深入读懂整部作品的学习者。[词库贡献指南](https://github.com/RealKai42/qwerty-learner) · [词库质量路线图](https://github.com/RealKai42/qwerty-learner/issues/737)

## 2. 按学习任务划分的市场替代方案

| 产品 | 公开文档中的学习体验 | 对 Typologue 的检验维度 |
| --- | --- | --- |
| Shiritai | 集日语浏览器阅读扩展、故事与自定义文本打字工具，以及单词与语法复习系统于一体。 | 针对学习者自选日语文本进行打字练习时，最接近的直接替代品。[Shiritai 深度分析](#211-shiritai) |
| SuraSura Typing | 面向日语的集成式句子输入、解析与复习流程，提供素材包与自适应练习。 | 单个日语句子内部学习体验的最接近对标。[SuraSura Typing 深度分析](#212-surasura-typing) |
| TypeLit.io 与 Entertrained | 两者均提供整书照打体验。TypeLit.io 通过 Premium 会员支持个人书籍或文本导入，并在文档中说明了包括日语在内的多按键 IME 输入限制；Entertrained 则提供小说、诗歌与非虚构作品目录。 | 以它们为整书阅读节奏与专注度的基准，评估 Typologue 的语言辅助能否在不打断阅读节奏的前提下帮助学习者读完段落。[TypeLit.io](https://www.typelit.io/) · [TypeLit.io 导入与语言支持](https://www.typelit.io/premium) · [Entertrained](https://entertrained.app/) |
| LingQ 与 Readlang | 基于真实内容的语境化阅读与词汇学习工具。LingQ 文档涵盖个人内容导入及读写听结合练习；Readlang 文档涵盖行内翻译、语境感知讲解、内容导入，以及由查词记录生成的复习闪卡。 | 语境识词与文档导入领域已有成熟方案，需重点检验“逐句输入”与“随时回到原文段落”对目标读者是否带来足够高的额外价值。[LingQ](https://www.lingq.com/en/) · [LingQ 导入指南](https://www.lingq.com/blog/complete-guide-importing-lingq/) · [Readlang 功能介绍](https://readlang.com/features) |
| Lute | 支持自托管的阅读环境，具备自定义文本与 EPUB 导入、词条追踪、词典查询，以及按目标词数并兼顾句子或段落边界的分页机制。 | 本地掌控与遵循句子边界的分段是双方共通的理念，可进一步对比完整输入会话、个性化耗时估算，以及从复习跳转回精确原文段落的体验。[Lute 使用手册](https://luteorg.github.io/lute-manual/) · [书籍导入与分页](https://luteorg.github.io/lute-manual/usage/books/creating-books.html) |
| Satori Reader | 精选日语连载系列，配备人工撰写的注解、真人配音、离线内容下载，以及依托原文句子的复习功能。 | 在持续辅助阅读体验与语言讲解质量方面，是本次调研中最强的对标产品。[Satori Reader 深度分析](#213-satori-reader) |
| Peroglot 与 Clozemaster | Peroglot 引导学习者自主产出完整句子，并针对词汇或语法中的具体错误安排复习；Clozemaster 则通过完形填空式缺词练习强化语境回忆。 | 这两类产品侧重主动产出与回忆；Typologue 的原文逐字输入服务于专注精读与输入练习，与独立作答有着不同的训练目标。[Peroglot 方法与示例](https://peroglot.com/en/) · [Clozemaster 常见问题](https://www.clozemaster.com/faq) |

### 2.1 日语竞品深度剖析

本节内容于 2026-12-06 依据公开产品页面、帮助文档、更新日志以及 SuraSura 线上分发的应用构建包重新核验。下文对比基于公开可查的工作流；应用重启后的精确断点续读、登录态行为以及端到端离线可用性仍需实机验证。Typologue 所列能力为待实现与评估的设计承诺。

#### 2.1.1 Shiritai

Shiritai 覆盖了三项紧密衔接的任务：浏览器扩展可为学习者正在浏览的网页直接添加振假名；打字工具支持假名、单词、句子、精选故事及粘贴日语文本的输入练习；讲解与复习工具则帮助学习者攻克难点短语并在日后回顾。对于较短的网页文本，这一组合已经构成 Typologue 的有力替代方案。[打字工具](https://www.shiritai.app/tools/typing) · [浏览器扩展](https://www.shiritai.app/extension) · [近期上线功能](https://www.shiritai.app/roadmap#recently-shipped)

| 考察维度 | 已核实的工作流与设计启示 |
| --- | --- |
| 内容与输入 | 练习器逐句推进内置故事，同时接受平文式（Hepburn）和训令式（Kunrei）罗马音输入（如 `shi`/`si`），并能处理拨音 `nn` 与促音双写。其公开的自定义文本入口最多接受 500 个日语字符，并在浏览器端推导出假名读音。更新日志记录了逐键反馈、错题重试与本地进度保存，这些特性已经完整覆盖短段落练习场景。[打字工具](https://www.shiritai.app/tools/typing) · [更新日志](https://www.shiritai.app/roadmap#recently-shipped) |
| 辅助讲解与离线行为 | 浏览器扩展可在已加载的受支持页面上提供离线读音标注与查词，词典释义语言涵盖中文与英文；对选中文本的深度讲解则通过网络服务完成，并会将对应摘录发送至服务端。公开文档所体现的核心差异在于：分析究竟在何处运行，以及断网后还有哪些能力继续可用。[扩展能力说明](https://www.shiritai.app/extension) · [讲解数据处理说明](https://www.shiritai.app/privacy) |
| 复习与产品演进方向 | 扩展支持将单词连同释义和来源句子一并保存；网站支持基于 FSRS 的单词与语法复习，并提供兼容 Anki 的词汇导出功能。其路线图另将文章难度分析与可下载词汇表列为开发中特性。保存来源例句与维护个人复习集已是行业共通思路。[复习页面](https://www.shiritai.app/words) · [产品路线图](https://www.shiritai.app/roadmap) |

Typologue 最有力的回应在于面向长篇作品的全周期管理：将导入或抓取的原文作为同一份学习条目加以维护，跨会话保留精确阅读位置，允许学习者自主挑选下一段完整内容，并将句子讲解与复习融入同一学习流中。针对短文本或已打开的网页，Shiritai 在即开即用方面树立了更高的门槛；500 字符上限只是当前的产品参数，真正持久的价值取决于学习者导入整部作品之后能够围绕它开展哪些持续学习活动。[长篇作品设计](../subsystems/segmented-study-and-pace.md) · [Shiritai 打字与自定义文本](https://www.shiritai.app/tools/typing)

#### 2.1.2 SuraSura Typing

在单个日语句子内部，SuraSura 与 Typologue 的重叠度最高。学习者可从动漫、JLPT 或其他目录素材包开始，用罗马音输入屏幕上句子的读音，按需查看单词提示，随后展开翻译、音频、语法拆解或单词详情，还可通过间隔重复让难词重新出现（包括在新的例句中再次练习）。这是一种通过打字提升认读与回忆能力的完整方案。[主应用与设置](https://surasuratyping.com/) · [动漫素材包工作流](https://surasuratyping.com/anime-japanese-typing)

| 考察维度 | 已核实的工作流与设计启示 |
| --- | --- |
| 输入与学习辅助 | 可选开启振假名或罗马音提示，按 Space 键请求读音提示，查看可选的英文翻译与声调标注，并在输入完成后展开句子拆解。应用还提供不限时练习选项。可见日语输入、语言讲解与从容专注的练习体验在此已经实现共存。[输入控制与功能指南](https://surasuratyping.com/) |
| 进度与复习 | 自适应出题综合考虑句子难度与生难词，提供每次仅引入一个新词的可选模式，支持设置每日新词上限，并具备收藏词复习、本地还原点与可选账号同步。其会话计时器与每日目标也有助于把握练习节奏。[应用与设置](https://surasuratyping.com/) · [数据与同步说明](https://surasuratyping.com/#privacy) |
| 内容与离线范围 | 已核实的入口集中于目录素材包与配套练习。浏览器构建包包含后端请求失败时的兜底句子加载逻辑，站点文档亦说明支持本地进度保存；这些证据确认了降级路径与本地记录的存在。但在本次查阅的公开工作流中，用户自备书籍导入、任意书籍断点续读以及对自有文本的完整离线分析尚未得到验证。[动漫素材包工作流](https://surasuratyping.com/anime-japanese-typing) · [线上应用构建包](https://surasuratyping.com/app.js) |

两者的根本分歧在于“下一句怎么选”。SuraSura 可以根据学习者的词汇薄弱点智能挑选最有针对性的例句；Typologue 则忠实遵循原作行文顺序，把个性化能力用在本次停驻点划分、预计学习耗时以及当前句子的按需辅助上。若目标是借助多样化例句强化汉字读音，SuraSura 更契合需求；若学习者希望始终沉浸在同一部作品中，并在原初场景里重温学过的单词，则正是 Typologue 的核心用武之地。[SuraSura 自适应学习](https://surasuratyping.com/) · [Typologue 每日份量设计](../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)

#### 2.1.3 Satori Reader

Satori Reader 聚焦于其自有出版连载的持续精读体验。学习者可以开启或续读某一章节，根据自身已有水平调节汉字与振假名显示比例，播放单句或整章的真人录音，点击句子即可查看贴合当前语境的释义与注解。其仪表盘汇总了已开始和已收藏的章节，复习功能可以完整保留来源句子及其配音，移动端应用还支持下载已发布内容供离线阅读。[连载书库](https://www.satorireader.com/series) · [阅读、复习与离线功能](https://www.satorireader.com/features) · [离线访问说明](https://www.satorireader.com/pricing)

| 考察维度 | 已核实的工作流与设计启示 |
| --- | --- |
| 内容编校质量 | 官方团队说明所有连载均由人工创作或授权改编，并经由人工配音、语境义项甄选、翻译、注解与校对。其帮助文档专门区分了词典词条原型读音与具体句中读音的差异。在日语讲解质量与读音准确度方面，Satori Reader 堪称强有力的行业标杆。[编校声明](https://www.satorireader.com/ai) · [语境读音帮助说明](https://www.satorireader.com/help) |
| 阅读连续性与复习 | 分集结构、已读状态、书签与句子快照共同维系了跨会话的连续性；真人配音、语境注解以及团队人工答疑则为故事阅读提供了扎实支撑。[产品功能](https://www.satorireader.com/features) · [官方应用商店页面](https://apps.apple.com/us/app/satori-reader/id1382950847) |
| 工作流边界 | 公开工作流围绕其自有目录的阅读与听力展开；所查阅资料中并未记载将用户自带的外部书籍导入并进行打字练习的流程。Typologue 的切入机会在于：将实用且有据可查的语言辅导迁移到学习者自行挑选的作品上，并以逐句输入作为核心阅读交互。[连载书库](https://www.satorireader.com/series) · [Typologue 本地语言证据设计](../subsystems/local-analysis.md#3-offline-language-packs-and-evidence) |

在“解释某个单词或语法结构在此句中究竟起何作用”这一问题上，应将 Satori Reader 视为质量标杆。面对学习者自行提供的文本，Typologue 能够检索版本原带注音与语言包证据，并借助本地模型筛选最符合语境的语法点。这些结果的准确度、资源覆盖面，以及在证据缺失时的稳妥降级表现，将决定更广泛的内容自由度究竟能兑现多少实际价值。[Satori Reader 编校声明](https://www.satorireader.com/ai) · [Typologue 句子分析设计](../subsystems/local-analysis.md#31-sentence-analysis)

#### 2.1.4 日语工作流的核心分叉点

| 学习者任务 | 最接近的已核实替代方案 | Typologue 的预期优势及其局限 |
| --- | --- | --- |
| 阅读或输入网上偶遇的一段日语摘录 | Shiritai 提供低门槛的浏览器浮层标注与短文本自定义练习。 | 如果学习者只需要一次性的快速释义，同视图段落辅助所带来的额外收益有限。 |
| 借助多样化例句练习日语读音并扩充词汇 | SuraSura 负责筛选练习句子并通过重复训练巩固错词；Qwerty Learner 则服务于更聚焦的纯词表场景。 | 严格沿着原作行文顺序推进服务的是另一种阅读目标；应在保持原作顺序不变的前提下，动态适配学习份量与辅助深度。 |
| 依托高质量讲解通读日语连载作品 | Satori Reader 提供精编注解章节、真人朗读、语境复习与离线下载内容。 | 能够覆盖精选目录之外的自选素材，但语言包覆盖率与读音准确度必须足够可靠，才能赢得学习者信任。 |
| 分多天逐句输入一部自选长篇作品 | Shiritai 支持较短的自定义输入与精选故事；Satori Reader 仅在其自有出版连载中提供连续性。 | 将单一权威原文、精确保存的断点位置、可手动调整的下一份量、个性化耗时估算与溯源原文的复习整合于一体。这是所调研公开工作流中最突出的差异化优势。 |
| 在不向外部服务上传私人原文的前提下开展学习 | Shiritai 支持本地读音与查词；SuraSura 具备本地进度与兜底句子；Satori Reader 支持已下载章节的离线访问。 | 安装对应语言包后，可在本地对学习者自有原文执行离线翻译与语言分析，并将进度与笔记完整保留在设备上；但需与首次运行时的资源配置门槛及模型存储占用做好权衡。 |

仓库内置的青空文库版《我是猫》提供了一个直观对照：去除版本自带的注音标记与校注符号、排除段落空白后，其正文前三个自然段即包含 599 个基础字符（含标点），已经超过 Shiritai 文档中 500 字符的自定义文本上限。学习者固然可以拆成更短的片段分段粘贴，但 Typologue 的设计工作流会将这三段乃至全书统一归档为同一条记录，支持在开练前预览并调整下一份量（附可选翻译），并在复习阶段依托同一记录恢复进度、随时重开此前学过的句子。至于 SuraSura 与 Satori Reader，当目标作品不在其素材库或书库内时，可改用各自自有素材对比其公开的单句或分集工作流。青空文库测试样本（`resources/language-packs/definitions/ja/corpus/README.md`） · [Shiritai 自定义输入](https://www.shiritai.app/tools/typing) · [交互式段落预览](../subsystems/segmented-study-and-pace.md#22-interactive-article-preview)

## 3. Typologue 的竞争定位

Typologue 最具辨识度的定位，是一款面向“希望通过逐句输入读完一部外语作品”人群的原生阅读器。它的核心价值单元，是在学习者自主选择的作品中完成一次完整的学习会话：学习者选定一段语义连贯的份量，查看基于个人学习历史推算的预计耗时，在贴合目标语言特点的辅助下逐句输入原文，并在次日无缝回到上次保存的位置；所有单词、语法、笔记与复习条目都始终锚定在它们最初出现的段落上。[产品需求](vision-and-prd.md#1-product-vision-and-core-principles) · [分段学习与耗时估算](../subsystems/segmented-study-and-pace.md) · [语境语言分析](../subsystems/local-analysis.md)

这一方案的预期优势体现在整个工作流的连贯性上。读者拿到一部日语小说后，可以在同一流程内顺畅完成导入、按完整句子边界选取份量、借助对齐的假名与罗马音指引进行输入、查看依托语言资源的句级解析，以及隔日断点续读；韩语段落则启用专属的音节到谚文字母（jamo）输入逻辑。学习者还可自由选用熟悉的参考语言，甚至选择一门自己仍在巩固中的第三语言。安装所需资源后，文本段落与学习历史均可长期离线留存在本机。打字练习、振假名标注、翻译、本地记录与错题复习在市场上各自都不乏先例，Typologue 这一工作流主张能否成立，归根结底取决于这些环节在学习者自有文本上协同运转的可靠程度。[输入与参考语言](vision-and-prd.md#3-views-and-responsive-layout-specifications) · [本地存储设计](../architecture/storage-and-backup.md)

内容供给则是另一项独立的竞争缺口。Shiritai 为学习者准备了精选故事，SuraSura 提供了编排好的句库合集，Satori Reader 则围绕精编加注的连载构建课程，这些内容让学习者一打开产品就能立刻找到合适的学习材料。Typologue 的导入工作流最契合心中已有目标作品的读者；而对于依赖应用推荐下一篇读物的学习者来说，仅靠少量订阅源与自动生成的注解，难以保证可用素材的质量与循序渐进的难度梯度。因此，应将语料供给与学习交互分开独立评估。[日语竞品深度剖析](#21-japanese-competitors-in-depth) · [学习材料质量](vision-and-prd.md#14-learning-material-quality)

真正可持续的竞争优势，应来自语言数据的质量与阅读体验的深度：通过可溯源的词典与语法词条建立证据体系，持续打磨经过验证的读音与输入行为，并将修正记录关联到真实文本之上。随着时间推移，一套可迁移的个人笔记和经核验的学习进度积累，会让这款阅读器对拥有者越来越有价值。相较于浏览器优先的竞品，资源配置门槛与本地存储占用是眼下最直接的取舍；而如果学习者被迫反复重新导入、找不到丢失的进度，或不得不绕开错误的输入读音，那么长篇作品定位的说服力就会荡然无存。因此在验证设计时，必须将初次配置成本与学习质量一并纳入观测。[语言包证据](../subsystems/local-analysis.md#3-offline-language-packs-and-evidence) · [本地存储与备份](../architecture/storage-and-backup.md)

| 待验证的核心主张 | 对比方式与可观测结果 |
| --- | --- |
| 新读者能在可控的配置成本内进入有效练习。 | 将打开一篇短文本的流程，与 Qwerty Learner 进入词表以及 Shiritai 进入故事或自定义文本的流程进行对比；记录到达首个有效按键的耗时，以及学习者在查找或导入资源时是否需要额外协助。 |
| 长篇语言练习在跨会话时仍保持连贯。 | 先用相同的短篇开头分别在 Typologue 与 Shiritai 自定义文本模式中测试，再使用仓库内置的《我是猫》样本突破自定义输入字数上限。跨两次学习会话检查完整句子边界、前文回看选项、精确续读位置，以及预计耗时与实际专注学习时长的偏差；另以 TypeLit.io 或 Entertrained 作为整书工作流参照。测试语料样本（`resources/language-packs/definitions/ja/corpus/README.md`） |
| 语境辅助准确可靠，且不打断学习者对原文的专注。 | 使用版本原带注音与经核验的语言参考资源提供单词读音、可接受按键序列与语法说明；检验原文内辅助的触达速度能否媲美 SuraSura 的提示，且贴合当前句子的精准度能否对标 Satori Reader 的注解。将共享文本准确度测试与基于各产品自有素材的工作流对比分开执行；记录阻碍输入的错误读音、缺乏依据的讲解，以及学习者能否从复习条目准确跳回原文出处。 |
| 已安装的本地资源足以支撑完整的离线学习会话。 | 在安装资源后切断网络连接，使用本地文件完整走通从导入到复习的全流程；重启应用后验证断点续读、打开句子分析证据并测试备份恢复，同时记录前期配置耗时与存储空间占用。 |

## 4. Qwerty Learner 的运营模式

| 核心问题 | 公开证据与结论 |
| --- | --- |
| 资金从何而来？ | 2024 年 1 月，维护者将该项目描述为非商业、开源、由捐赠支持且利用业余时间维护的项目。线上发布的站点构建包内包含捐赠文案；公开代码提供支付宝与微信的可选赞赏渠道，并说明会向中国大陆地区符合条件的捐赠者寄送贴纸作为答谢。在所查阅的公开来源中，捐赠是已确认的资金渠道。[维护者路线图](https://github.com/RealKai42/qwerty-learner/issues/737) · [捐赠界面](https://github.com/RealKai42/qwerty-learner/blob/06dcad0c3dfc25e709dfe0413483c03d4277f8da/src/components/DonatingCard/index.tsx) · [站点捐赠条款](https://github.com/RealKai42/qwerty-learner/blob/06dcad0c3dfc25e709dfe0413483c03d4277f8da/src/components/Footer/index.tsx) |
| 托管成本可能有多高？ | 主站 HTTP 响应表明其部署在 Vercel 上，文档中记录的 GitHub Pages 镜像也同样对外提供该应用。在符合条件的托管方案下，发布纯静态前端的费用可低至 $0；其中 Vercel Hobby 面向符合条件的个人非商业用途免费。但该项目实际使用的托管套餐、域名分配、带宽开支以及第三方音频接口的安排在公开资料中均未披露，且日常维护同样需要消耗开发者的个人时间。[主站](https://qwerty.kaiyi.cool/) · [GitHub Pages 镜像](https://realkai42.github.io/qwerty-learner/) · [Vercel Hobby 条款](https://vercel.com/docs/plans/hobby) · [GitHub Pages 托管说明](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) |
| 项目是否实现收支平衡？ | 线上构建包与当前源码均附带捐赠呼吁，声明由开发者个人承担运营成本，捐赠可用于抵扣这部分开销。由于公开资料中缺乏收据、账单与运营结余数据，资金缺口及收支平衡状况目前无法确定。[主站](https://qwerty.kaiyi.cool/) · [线上捐赠文案](https://github.com/RealKai42/qwerty-learner/blob/06dcad0c3dfc25e709dfe0413483c03d4277f8da/src/components/DonateCard/index.tsx) |
