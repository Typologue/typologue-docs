# 核心数据模型

Typologue 面向任意目标语言与文字体系，将“文章原文”、“分句分词与读音”、“键盘输入计划”以及“个人练习与笔记”拆分为彼此独立的数据层。得益于这种分层，修改自导文章、切换参考语言或升级外部语言包时，既不会破坏半途暂停的打字进度，也不会让收藏和笔记丢失原句出处。

## 核心标识与文本坐标

| 标识符 | 作用范围与生命周期 |
| --- | --- |
| `articleId` | 书库中单篇条目的稳定标识（订阅资讯优先按 `(sourceId, externalItemId)` 或 `(sourceId, canonicalUrl)` 解析，手动导入在未指定编辑已有文章时分配全新 ID）。 |
| `revision` | 文章规范化 UTF-8 正文、标题、作者、语种、有序段落块结构、内容摘要哈希、规范化/提取配置及原书 `sourceRuby` 注音的不可变快照。仅刷新资讯元数据不改变修订版；编辑标题或正文会追加新修订版并完整保留练过的旧版本。 |
| `parseId` | 在固定分句器、分词器与词典资源配置下，对某一 `revision` 生成的不可变句子与词元解析结果。 |
| `inputPlanId` | 针对某次 `parseId` 与选定 `inputProfile`（输入模式、宽容/严格变体规则、标点策略及状态机版本）生成的可执行输入计划；同一解析结果下的不同选段可共享或独立绑定计划。 |
| `portionId` | 单个 `revision` 与 `parseId` 内一段非空、连续的完整句子区间 `[startSentence, endSentence)`（交互选段期间配带临时 `proposalId`，标记来源为 `deterministic`、`recommended` 或 `manual`）。 |
| `sessionId` | 绑定到确切 `(articleId, revision, parseId, portionId, inputPlanId)` 链条的单次练习尝试，记录状态（`inProgress`、`paused`、`completed`、`abandoned`）、前台专注耗时、断点序号与错词计数。 |
| `itemId` | 带来源命名空间的知识条目标识，对应经核实的词典义项（如 `jmdict:1606640:1`）、专名实体、固定表达或语法构式；尚无匹配义项的生词使用限定在该次解析内的临时键 `(parseId, normalizedForm, reading?)`。 |

所有文本定位统一在经 NFC 归一化与 `LF` 换行的正文上采用从 0 起算、左闭右开的 UTF-8 字节区间 `[start, end)`，且边界严格落在合法 Unicode 标量边界上；时间戳统一采用 UTC 毫秒纪元，语种采用 BCP 47 标签。光标与输入目标对齐扩展字素簇，由各前端适配层按需换算为原生字符串索引。

## 文章结构、口语发音分离与输入计划

- 文章、段落块与说话人元数据：每个 `ArticleRevision` 按顺序保存互不重叠的 `Block` 区间（`paragraph` 正文段落、`heading` 标题、`quote` 引文、`listItem` 列表项）以及从 HTML 或 EPUB `<ruby>` 提取的有序不重叠 `sourceRuby` 注音。句子绝不跨越段落块边界；对话体中的说话人姓名 `speaker` 作为句级元数据独立保存，不混入打字正文切片、字词计数或语音合成文本。
- 词元、词法子单元与安全换行切片：有序词元（`lexical`、`punctuation`、`whitespace`、`number`、`symbol`、`unknown`）完整划分整句跨度，携带词法信息（原形 lemma、候选原形读音、词性、活用类型与活用形、语域及候选词义）以及描述词干、助词和词尾的可选词法子单元。多字日语词汇可携带经校验的 `readingFragments` 切片，将字素对齐的汉字区间与假名、罗马音字符串中的 UTF-8 字节区间一一映射，保证窄屏必须在词内折行时也只会沿完整音拍边界断开（缺少切片对齐信息的词组保持整体不拆分）。
- 示例（夏目漱石《我是猫》首句 `吾輩は猫である。`）：
  - 词元将 `[0, 24)` 依次划分为：`吾輩` `[0, 6)`、`は` `[6, 9)`、`猫` `[9, 12)`、`で` `[12, 15)`、`ある` `[15, 21)`、`。` `[21, 24)`。
  - `吾輩` 携带读音 `わがはい`（`wagahai`），并对齐切分为 `吾` `[0, 3)` -> `わが` `[0, 6)` / `waga` `[0, 4)` 与 `輩` `[3, 6)` -> `はい` `[6, 12)` / `hai` `[4, 7)` 两段；语法构式 `である` 则跨越两个词元覆盖 `[12, 21)`。
- 朗读发音与打字读音分离（`speechReading`）：当日语词条在词典中的实际口语长音或变音与打字所用的假名拼写不同时（例如 `高校` 显示与打字采用 `こうこう` / `koukou`，而 IPADIC 标注其口语发音为 `こーこー`），解析单元会单独保存 `speechReading` 供语音合成调用（若原书自带 `<ruby>` 注音则优先尊重作者注音）。同理，主题助词 `は` 上方显示 `ha (wa)`、键盘输入接受 `ha`、朗读发 `wa`。
- 画面注音与 `InputPlan` 按键判定解耦：切换假名、罗马音或音标开关仅改变画面展示，绝不改动已开启会话的按键规则。`InputPlan` 由有序 `InputStep`（策略分 `required`、`auto-advance`、`optional`）映射到可见字符目标，从而让多步按键（如拨音 `ん` 的双键 `nn` 或宽容单键 `n`、外来语单音拍 `ファ` `fa` / `ティ` `ti`/`thi` / `ッチェ` `tche`，或由 $c - \mathtt{0xAC00}$ 拆解出的区分大小写韩语双拼 `Dubeolsik` 字母序列）准确折算为一个书面字符。在系统输入法（IME）模式下，每个已上屏字素（合并显示时通过 `imeOffsets` 记录边界）计为一次有效输入，未上屏的组字过程不写入断点与准确率统计。

## 练习断点、长文覆盖状态与节奏统计

- 续练断点与幂等批次：`ResumeCheckpoint` 保存 `sessionId`、单调递增的 `sequence`、`(sentence, unit)` 光标、句内最远到达位置 `reachedUnit`、当前词已提交按键前缀 `typed`、`sentenceRetried` 标记、累计 `accepted` 与 `errors`、去重后的 `skipped` 与 `mistyped` `[sentence, unit]` 坐标、带频次的 `[sentence, unit, count]` `mistakeCounts` 三元组、`complete` 完成标志以及前台专注毫秒数 `elapsedMs`。切换参考语言共享同一学习语言会话与断点；离开练习页会先刷空待提交按键再将会话置为 `paused`。
- 正确率与平静节奏口径：正确率定义为 $\text{accepted} / (\text{accepted} + \text{rejected})$，主动跳过的词与未上屏输入法组字不计入分母。`CPM`（每活跃分钟独立敲完的非空白字素数）与 `WPM`（每活跃分钟独立敲完的词汇词元数）对同一目标在重打时仅计一次，窗口失焦或连续空闲满 $2\text{ 分钟}$ 自动停表，在活跃时长满 $1\text{ s}$ 且在所选单位下产生有效覆盖前不显示数值。
- 作品级覆盖分类与历史归档：`ArticleProgress` 归并同一修订版与解析结果下整篇练习、分段练习及归档尝试的已完成句子，将每段覆盖状态区分为 `typed`（所有必输单元均完整敲入）、`skipped`（含显式跳过词）、`automatic`（无必输单元）或 `unknown`（旧版前缀记录）；后续重打全对可将 `skipped` 升级为 `typed`，同时保留早先归档记录中的跳过标记。对已练范围重新开始会在单次事务中将旧会话归档至 `practice_attempts`（保留 `archivedAt` 时间戳、统计与错词锚点供只读回顾和错词本使用）并分配全新 `sessionId`。

## 知识条目、关联关系、收藏与个人笔记

- 分层解读叠加与多维分级标签：摘要（限定于整篇短文或确切选段，含文本哈希 `digest` 与从 0 起算的原句行号 `evidence`）、绑定 `summaryDigest` 的摘要译文、句子译文及语境词句叠加层均记录服务商、模型、提示词/Schema 版本与依赖语言包版本，并将校验通过的空结果 `empty` 与 `pending`、`failed`、`unavailable` 明确区分。`Classification` 分级记录携带 `scheme`、`label`、`source`、`edition`、可选课程单元 `unit` 与状态（`mapped`、`estimated`、`uncertain`、`inferred`），在词性、专名实体、词法特征、`KRDict` 出版方等级、课程单元与考试估计等独立维度上正交共存。
- 有出处的词汇与句型关系：`ElementRelationship` 通过明确证据（`source`、`edition`、`entry`、`field`、`locator` 及可选 `url`）与限定条件（语域、义项限制或方向）连接经核实的 `itemId`，覆盖 `synonym`、`nearSynonym`、`antonym`、`alternateForm`、`inflection`、`derivation`、`demonstrativeContrast`、`crossReference`、韩语敬语/谦卑语/缩略形/完整形及四类音象征（`small`/`large`/`soft`/`strong`）变体，以及成对语法构式（如礼貌请求 `〜てください` <-> 升调口语请求 `〜てくれる？`，韩语普通否定 `-지 않다` / 不能 `-지 못하다` / 禁止 `-지 말다`）。同属一个筛选分组绝不自动生成全连接边；`ElementReconciliation` 通过无环映射将临时词条 ID 归并至正式义项 ID，且绝不篡改原句跨度。
- 自包含的个人记录快照：`SavedItem` 保存持久化的轻量离线展示快照（词头、原句书写形 `wordForm`、读音、核心释义或句型说明、带输入配置的 `typingHint`、`classifications` 分级、来源署名 `attribution` 以及可选的原句锚点与摘录），由 `Favorite` 收藏状态与一条或多条条目级/原句级 `StudyNote` 学习笔记独立引用。取消收藏绝不会误删笔记，精简或清除解读缓存、更换语言包乃至移除网页离线正文也绝不会级联删除 `SavedItem` 与 `StudyNote`。
