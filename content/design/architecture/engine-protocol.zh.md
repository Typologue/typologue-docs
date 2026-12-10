# 引擎协议与消息模式

首个 Tauri 绑定实现了本协议的草案学习子集。[草案应用契约](runtime-and-language-packs.md)

EngineBridge 是界面与本地引擎之间的类型化边界。这些操作和消息在 IPC、FFI 和回环 HTTP 上具有相同的语义。[领域模式](domain-schema.md)定义了此处引用的记录，[存储模式](storage-and-backup.md)定义了持久化方式。运行时和 UI 绑定共同实现本契约。

## 1. 约定与兼容性

协议使用具名操作及类型化的请求与结果记录。序列化传输层对常规记录采用 UTF-8 JSON，使用驼峰命名（camelCase）字段名和稳定的字符串枚举值。消息使用不透明字符串 ID、语言标签、UTC 纪元毫秒时间戳，以及领域模式定义的字节坐标。有界偏移量、计数和游标使用可在各客户端之间安全交换的非负整数。未指定的可选字段予以省略。使用带标签的结果变体来明确表示缺失、待处理状态和失败。原生绑定可以暴露等价的类型。

建立连接时应公开协议的主版本号、次版本号及能力集。次版本变更可在提供安全默认值的前提下新增可选字段或能力。消费方应忽略未知的可选字段，并在遇到不受支持的可选变体时跳过其内容或刷新快照。破坏性的字段、枚举、操作或语义变更必须升级主版本号。传输层自行决定序列化与调度方式，而有序结果、冲突处理和取消操作保持相同的语义。HTTP 仅绑定至回环地址，并通过已授权会话为本地 UI 提供服务。文件对话框或显式导入导出服务向适配器提供不透明句柄。文件路径与存储凭据始终保留在所属宿主内部。

操作要么返回其声明的结果，要么返回包含错误码、可重试标志及可选结构化详情的错误。常见错误码包括 `not_found`、`invalid_request`、`version_conflict`、`revision_changed`、`resource_unavailable`、`cancelled` 和 `unsupported_version`。在操作明确允许的情况下，传输失败也支持重试。

### 1.1 草案守护进程绑定

回环宿主通过显式指定的语言包和配置文件目录启动 `typologue-daemon --pack PATH --data-dir PATH`。宿主负责管理网络监听器与会话授权。核心进程从标准输入读取以换行符分隔的 UTF-8 JSON，并为每条请求输出一行换行符分隔的响应。信封版本为 `1`，`request` 的内容与 Tauri 绑定采用相同的操作和载荷。

```json
{"version":1,"id":"library-1","request":{"operation":"library"}}
```

每条响应包含 `version`、`id` 以及 `result` 或 `error` 之一。错误采用 `{code, retryable, detail}` 格式。非空请求 ID 最长可达 128 个 UTF-8 字节。无法解析的帧或无效 ID 将收到为 null 的 ID。有效信封内若包含格式错误的操作或不受支持的版本，则保留该信封的 ID。96 MiB 的单行上限不含换行符，可容纳经过 base64 膨胀后的 64 MiB 便携式备份。进程会排空超长行并在下一个分隔符处恢复读取。遇到 EOF 时若存在未结束的行，进程会在退出前返回一条错误。

前台操作按输入顺序执行。单独的工作线程负责处理 `waitForOverview`，最多支持 1 个活跃等待和 4 个排队等待，每次等待超时为 750 ms，超出上限的等待将收到可重试的 `busy` 错误。由于概览响应可能乱序到达，宿主通过 ID 匹配完整响应。关闭标准输入会排空已接受的概览等待，并允许当前活跃的分析任务执行完毕。桌面端提供程序允许单次活跃推理请求最长运行 60 秒。排队中的分析任务可在重新打开后再次请求。守护进程在退出前会释放 SQLite 配置文件。

## 2. 文章、查词与资源操作

| 操作 | 请求字段 | 结果 |
| --- | --- | --- |
| `listFeeds` | 可选语言筛选条件 | 资讯来源描述符列表。 |
| `refreshFeeds` | 来源 ID 列表与可选续页游标 | 文章元数据及各来源的刷新状态。 |
| `saveFeed` | 可选来源 ID、名称、语言、URL 及启用状态 | 带稳定 ID 的生效来源描述符。 |
| `listFeedArticles` | 可选语言与来源 ID | 已缓存的资讯条目预览列表。 |
| `discoverPreview` | `{trackId, articleId, revision, kind}`，其中 `kind` 为 `lesson` 或 `work` | 精确的本地阅读预览，包含 `opening`、`sentenceCount`、`characters`、`words`、可选的编辑摘要 `summary` 以及 `summaryAudio` 可用状态。 |
| `speakDiscoverSummary` | 与 `discoverPreview` 相同的锁定地址 | 该指定修订版本上已存储编辑摘要的 WAV 数据 URI。 |
| `previewArticleOverview` | 精确的学习 `selection` | 锁定的 `lesson`、当前 `checkpoint`、`hasAudio` 以及完整概览所需的 `overviewSpeech`。 |
| `importArticle` | 客户端生成的请求 ID、语言、来源变体（纯文本、URL 或已授权文件句柄）、可选标题 | 文章 ID 与内容修订版本引用。重放相同的请求 ID 与输入将返回已有的导入结果。 |
| `loadArticle` | 文章 ID 及可选的修订版本 ID 与解析 ID | 文章元数据、修订版本、规范正文与文本块、基础解析或待处理状态、支持的输入方案，以及已保存的文章进度（如有）。重新打开会话时，解析其锁定的修订版本与解析结果。 |
| `lookupWord` | 语言加上学习项 ID，或解析、句子与词元引用，以及可选的释义语言 | 匹配的辞典释义与出处依据。基础查词不需要分析任务。 |
| `speakText` | 文本或文章/卡片引用、语言及可选语速 | 音频任务 ID 与状态。 |
| `listResourcePacks` | 可选的类型与语言筛选条件 | 资源包发布描述符与安装状态。 |
| `inspectResourceImport` | 已授权的本地文件句柄及可选的预期资源包 ID | 预览 ID、资源包元数据、实测源文件大小、预计安装后大小范围、预计峰值额外本地字节数，以及源文件移除能力。 |
| `importResourcePack` | 客户端生成的请求 ID、绑定的预览 ID 及 `deleteSourceAfterImport`（默认为 `false`） | 任务 ID。持久化结果包含已提交的发布版本、实测已安装字节数，以及独立的源文件移除结果。重复相同请求会返回已存储的任务或结果。 |
| `watchTask` | 任务 ID | 当前任务快照，随后推送进度与终态。 |
| `cancelTask` | 任务 ID | 若该操作支持取消，则返回取消状态。 |
| `exportPortableBackup` | 已授权的目标句柄与可选导出选项 | 任务 ID，完成后返回导出结果。 |
| `importPortableBackup` | 已授权的源句柄与恢复模式 | 任务 ID，完成后返回校验或恢复结果。 |

文章导入与加载会为整篇短文或已确认的长文片段确保符合条件的分析任务入队。一旦基础正文与打字数据就绪便立即返回。可选的分段边界模型通过第 4.1 节中的独立规划操作运行。分析结果通过独立的结果流推送。资源导入任务会汇报校验、暂存、提交及任何请求的源文件移除阶段。发布前支持取消操作。导入前会拒绝过期预览或已变更的文件。宿主全权管理源文件的精确删除及其权限。取消订阅事件仅释放订阅本身。[导入存储契约](storage-and-backup.md#31-published-pack-and-local-installation-formats)

`listDiscoverDetails` 读取 `{language, unit, inputProfile?}` 对应的当前本地课文与作品。每行返回锁定来源的 `{kind, articleId, revision, characters, opening?, estimate?}`，其中 `kind` 为 `lesson` 或 `work`。当首个完整句子不超过 1,024 个 UTF-8 字节时，将其作为可选的 `opening` 返回。该操作针对所选单位与输入方案使用常规学习节奏估算，且整个列表仅执行一次节奏查询。客户端按类型、ID 和修订版本将详情关联到书库行。未打开的资讯条目在导入文章前显示已缓存的发布方元数据。

草案中的 `discoverPreview` 读取指定修订版本，并在不超过 1,024 个 UTF-8 字节的范围内最多返回其前两个完整句子。计数覆盖所寻址的课文或作品。可选摘要为存储在该精确修订版本上的编辑摘要。该操作为只读。预览面板展示来自 `listFeedArticles` 的资讯元数据，并在用户执行打开操作时调用 `importArticle`。

当 `summaryAudio` 为 true 时，`speakDiscoverSummary` 优先使用已存储摘要的内置录音，否则使用本地语音合成。绑定层也可使用可用的浏览器语音朗读同一段显示文本。若所寻址的面板被替换、隐藏或关闭，则丢弃响应。这两个预览操作都不会创建练习会话或调度分析任务。

`library.canPreviewArticleOverview` 声明了对 `previewArticleOverview` 的支持。该操作读取精确的修订版本或已确认片段范围以及已保存的检查点；对未读段落则提供默认检查点。概览分析使用既有的独立操作。点击开始后使用常规练习操作，并在激活前重新加载已保存的会话。概览读取不会修改会话 ID、输入方案、检查点或活跃记录。

已保存的资讯文章会在书库、打开的课文及作品预览中暴露 `feed: {sourceId, itemId, sourceName?, difficulty?, publishedAt}`。课文与作品预览还会通过 `sourceUrl` 携带解析后的发布方链接。发现页展示已保存的来源与发布信息，每条已保存资讯条目显示一行，并通过常规课文操作打开其本地修订版本。若发布方页面明确要求确认后才能继续访问，则在创建任何文章或检查点之前返回 `article_access_required`。

通过公开 URL 或资讯源导入的文章，其已保存的标题与作者可在书库和已打开的课文中读取。若网页通过结构化文章元数据提供了署名，引擎会在返回导入结果前将该署名关联到当前文章并持久化。打开已保存的修订版本时，直接从本地存储读取该署名信息。[HTML 导入行为](runtime-and-language-packs.md#imported-articles-and-public-sources)

`library.lessons` 中的公开文章行提供可选字段 `sourceUrls: {requested, resolved}`，分别表示经校验的导入地址与最终发布方地址。当前的已移除副本记录也包含相同地址。发现页在规范化地址并移除片段标识符后，可匹配其中任一地址。针对同一学习语言发起完全相同的 `importArticle` URL 请求时，若存在可用的当前修订版本，引擎会复用该版本并记录请求回执，不再发起网络抓取。若仅匹配到已移除副本，则返回 `article_offline_copy_removed`。恢复副本使用既有的显式下载操作。资讯源导入则保留其发布方条目身份。

`offlineArticleCopyStatus({articleId, revision})` 返回当前导入修订版本的 `{available, removable}`。`removeOfflineArticleCopy` 使用同一精确地址，并在写事务内重新检查依赖关系。被保留的副本会返回 `article_copy_retained`。移除成功时返回 `true`，若同一修订版本已被移除则返回 `false`。`listRemovedArticleCopies` 返回每个当前已移除副本的标题、目标、作者、来源 URL、修订版本以及可用的资讯来源署名。相同记录也会作为 `library.removedArticleCopies` 与可用课文一同出现在书库中。当所寻址的修订版本没有正文时，常规修订版本读取与导入回执重放均返回 `article_offline_copy_removed`。`recoverOfflineArticleCopy` 使用相同地址显式重新抓取原始公开来源，并返回恢复后或新修订版本的常规导入结果。恢复失败时保留已移除记录以便重试。[离线修订版本存储](storage-and-backup.md#2-article-and-parse-records)

书库从同一个 SQLite 快照中读取已导入课文与已移除副本。两者均携带增量字段 `importOrder`，即在可用状态、已移除状态及同一导入的所有修订版本间共享的本地顺序值。发现页将本地导入排在内置课文之后、未下载的资讯条目之前，并按 `importOrder` 降序排列。`articleId` 与 `revision` 仍用于唯一标识移除、恢复及学习所针对的记录。

对于在当前活跃语言包中包含 IPADIC 的新日语修订版本，`importArticle` 会保存锁定的源词元单元与输入路径。草案 `loadArticle` 返回 `inputProfile: "local-typing-ipadic-6.2.0-v2"` 及可选的单元级 `japaneseLexical` 记录。该元数据包含 `lemma`、`surfaceReading`、`lemmaReadings`、`partOfSpeech` 以及可用的 `conjugationType` 和 `conjugationForm`。重放导入请求或重新打开已保存的修订版本时，会保留原始解析配置和已接受的输入路径。引擎可在内存中为 v1 IPADIC 单元附加兼容的词法依据。[文章记录](storage-and-backup.md#2-article-and-parse-records)

对于包含可用原文注音（ruby）的日语 HTML 或 EPUB，`loadArticle` 还会返回包含 `{span, reading}` 的 `sourceRuby` 条目。这些区间以 UTF-8 字节寻址提取后的 NFC 正文。常规学习单元暴露作者标注的假名与可接受按键。上下文查看、语音朗读及恢复练习均读取已保存的修订版本及其锁定单元。

草案 `lookup` 使用锁定依据在当前参考语言中检索辞典词形。可用的读音与来源分类会约束候选释义。`contextualSentenceCards` 和 `reviewVocabulary` 复用这些候选结果，并保留原始句子与单元索引。`getPersonalItem` 跨已观测词形使用来源释义身份，并展示所选词头与读音。

当具备日语读音索引时，返回的 `reading` 是该拼写与释义对应的首个兼容锁定读音，并支持以等价假名文字进行匹配。同一来源释义对所请求的拼写最多出现一次。不含读音依据的拼写查询返回辞典的首选读音。来源与释义 ID 保留其辞典序号，并由读音决定适用的 OpenJLPT 分级归属。

`lookupKanji` 接受精确的 `{selection, sentence, unit}` 地址，按原文顺序读取日语单元中不重复的汉字字符。结果中的 `entries` 包含 `character`、`strokeCount`、`onReadings`、`kunReadings`、`nameReadings` 和 `meanings`，其中释义为英文。包含条目的结果还会附带已安装 KANJIDIC2 版本的 `source: {name, edition, url}`。不含汉字索引的语言包或不含可用汉字的单元将返回空的 `entries` 数组。每个单元保持各自独立的读音与输入方案。[KANJIDIC2 字段说明](https://www.edrdg.org/kanjidic/kanjidic2_dtdh.html)

原生 `choose_resource_file` 绑定返回所保留源句柄的令牌、实测 `sourceBytes` 以及 `estimatedInstalledBytes`。交换格式包会设置 `buildsDatabase` 并补充 `estimatedInstalledMinBytes`，使既有估算值成为范围上限。当提供 `estimatedPeakAdditionalBytes` 时，该值表示转换期间预计的总工作区增量。`commitResourceImport` 接收该令牌及可选的 `deleteOriginal`，返回实测已安装大小与源文件处理结果。使用相同令牌与源文件移除选择重复提交时，返回持久化回执。`cancelResourceImport` 返回是否在发布前成功接受取消请求。

符合条件的 Android 语言包预览会同时包含 `originalRemoval: "delete"` 与 `canDeleteOriginal: true`。UI 会将用户主动勾选的移除操作标注为永久删除。Android 宿主会在内存中为该预览保留所选 URI 与文件身份。安装完成后，宿主会重新校验临时写入授权、提供程序能力与源文件身份，再调用文档提供程序。确认删除后返回 `deleted`。[Android 文档删除](https://developer.android.com/reference/android/provider/DocumentsContract#deleteDocument(android.content.ContentResolver,android.net.Uri))

在 iOS 或 iPadOS 上，当文件选择器提供对稳定常规文件的访问且该文件符合移除条件时，语言包预览将 `canDeleteOriginal` 设为 `true`，并默认使用移至废纸篓的标签。宿主仅在传输期间保持安全作用域，在协调写入内重新校验文件身份，并在系统移动成功后返回 `trashed`，若无法完成移动则返回 `retained`。[安全作用域 URL](https://developer.apple.com/documentation/foundation/nsurl#Security-Scoped-URLs) · [协调删除](https://developer.apple.com/documentation/foundation/nsfilecoordinator/writingoptions/fordeleting)

`getResourceImportProgress` 接受 `{token}`，为匹配的活跃安装返回 `{stage, bytesRead, totalBytes, canCancel}`；若该令牌无活跃安装则返回 `null`。各阶段依次为 `staging`、`verifying`、`publishing` 和 `removingOriginal`。在暂存阶段，`bytesRead` 为暂存读取器到达的最远归档字节位置，`totalBytes` 为实测归档长度。原生前端在暂存阶段显示进度比例，在其余阶段显示不确定进度指示器。若进度读取失败，只要同一安装仍在运行，即保留上一阶段并重试。事务进入发布阶段后不再接受取消。可选的源文件移除操作拥有独立阶段，并在回执中记录独立结果。

`getResourceImportResult` 接受 `{token}`，返回已存储的 `commitResourceImport` 响应；若匹配的导入仍在运行则返回可重试的 `busy` 错误；若无结果则返回 `null`。该操作可解析因提交中断而遗留的持久化意图。两端前端均会在本地保留尚未确认的令牌、源文件名、大小及用户勾选的移除选项。恢复后的结果使用相同视图，并在确认后清除客户端交接状态。若无法确认或记录源文件移除结果，结果中的 `sourceOutcome` 为 `unconfirmed`。

### 2.1 草案备份绑定

草案外壳将本地 ZIP 与 CSV 导出绑定到 `exportStudy`，其中 `kind` 为 `backup` 或 `mistakes`。备份请求包含 `preferences`，内含界面 `locale` 和共享的 `study` 偏好设置对象。IPC 结果包含 `filename`、`extension` 和 `base64`，供由宿主处理保存的场景使用。Linux、Windows、macOS、Android、iOS 和 iPadOS 均暴露 `library.canSaveStudyExport`，并将 `save_study_export` 绑定到相同请求。原生命令在保存文件后返回 `true`，在选择器取消时返回 `false`。导出字节保留在原生侧。Android 通过存储访问框架（Storage Access Framework）创建新文档，iOS 与 iPadOS 通过“文件”应用导出副本。[Windows 文件对话框](https://learn.microsoft.com/en-us/windows/win32/dlgbox/open-and-save-as-dialog-boxes) · [macOS 保存面板](https://developer.apple.com/documentation/appkit/nssavepanel) · [Android 文档创建](https://developer.android.com/training/data-storage/shared/documents-files#create-file) · [Apple 文档导出](https://developer.apple.com/documentation/uikit/uidocumentpickerviewcontroller/init%28forexporting%3Aascopy%3A%29)

### 2.2 草案错词练习绑定

`generateMistakeDrill` 接受 `trackId` 和可选的精确 `selection`，为当前学习语言返回最多 24 个练习单词。每个条目携带观测到的表层词形、可选读音、锁定的 `inputProfile` 以及最多 5 条出处行。每条出处行包含来源 `selection`、从零开始的 `sentence` 与 `unit` 索引、标题和原文节选。生成器会合并具有相同可接受输入与输入模式的重复输入词形与读音。同一作品的重叠片段对每个单词仅贡献一个源位置。

`checkMistakeWord` 接受某条出处行的 `selection` 与位置、生成的输入方案以及 `input`。它在对应精确修订版本上解析该单词，返回用于反馈的 `correct` 与 `expected`，以及可选提示。错词练习校验不会改动原段落的检查点或练习历史。错词练习与 CSV 导出共用同一批已提交的检查点观测记录。重练段落时，引擎会在写入全新检查点的同一事务中保存此前非空的尝试记录，因此错词练习与 CSV 导出仍可解析其锚定观测。当同一单词的预期输入不同时，错词练习会区分不同的输入方案。

`getMistakeSource` 接受某条出处行的 `{selection, sentence, unit}` 并读取锁定修订版本。它按原文顺序返回观测句前后各最多 4 句邻近句子。每行包含相对于整篇文章的从零开始的 `sentence` 索引、`text` 以及 `highlighted` 标志。片段内的相对锚点会先按其已确认范围换算，随后上下文可在同一修订版本内向外延伸至范围之外。若修订版本或锚点缺失，则返回 `null`，此时出处对话框改用错词练习保留的节选。

`getPassageContext` 接受来自学习页或回顾页的 `{selection, sentence, units: [start, end]}`，以句子与半开单元区间寻址锁定选区。结果包含前后各最多 5 句上下文，且在安装了精确作品修订版本时可延伸至已确认片段之外。每行包含原文章中的 `sentence` 索引、`text`、`highlighted`，以及在锁定来源提供说话人名称时的 `speaker`。当单元区间能够还原原句文本时，高亮行还会包含 `span: [prefix, selected, suffix]`。说话人数据保持在 `text` 和 `span` 之外。个人记录与错词练习中的原文上下文也携带相同字段。读取上下文不会影响练习与分析状态。

`listPracticeAttempts` 接受精确的 `selection` 以及可选的排他性 `before` 序号。它按序号降序返回最多 20 条既往尝试记录，包含 UTC 纪元秒级的归档时间、正确与错误计数、耗时毫秒数以及完成状态。该读取操作不会触碰活跃的打字检查点。

`library.resumablePortions` 列出每个已保存作品修订版本中最近确认的未完成片段。每条记录携带与 `completedPortions` 相同的作品、修订版本、范围、计数和章节字段，外加其已保存的 `checkpoint`。带有 `resume: true` 的 `workPreview` 响应也可在 `resumablePortion` 中返回相同记录。显式指定范围同样可以解析更早的未完成练习。这些读取接口使前端能够通过常规会话操作恢复精确的已保存片段。确认选段与读取其既有进度属于相互独立的操作。

`library.works` 包含内置的当前修订版本及保留的早期修订版本。早期修订版本条目带有 `historical: true`。发现页与新作品列表展示当前修订版本，而已保存片段则在完整列表中解析其精确的作品 ID 与修订版本。`workPreview` 接受精确修订版本，并在适用时将返回的 `work` 标记为历史版本。

`stageBackup` 接受所选 ZIP 的 `filename` 与 `base64` 字节，返回包含不透明 `token`、文件名以及所引用语言包身份与修订版本的预览。`cancelBackup` 释放暂存副本。`restoreBackup` 仅针对已验证的令牌替换本地学习存储，并在成功后消耗该令牌。替换事务在持有 SQLite 写锁期间分配新的 `generation`，并将其与恢复后的 `preferences` 一同返回。事务会将这些偏好设置记录在 `library.restoredPreferences` 中，直到当前前端完成应用并向 `acknowledgeRestore` 传回匹配的 `generation`。在成功恢复之前提交的任务不能将结果发布到替换后的存储中。

原生应用通过 `library.canChooseStudyBackup` 声明支持，并为两端前端提供 `choose_study_backup`。该命令打开系统 ZIP 选择器，并返回与 `stageBackup` 相同的已校验预览；取消选择时返回 `null`。桌面端选择器接受可选的 `labels`，用于设置平台支持的 `title`、`open` 和 `cancel` 文案。Android 会将所选文档复制到私有临时存储中读取，iOS 与 iPadOS 则通过“文件”选择器执行带安全作用域的协调读取。两端移动端实现都会在读取完成后释放文档访问权限。所选 ZIP 大小上限为 64 MiB，且仅向前端传递预览元数据。[Android 文档选择](https://developer.android.com/training/data-storage/shared/documents-files#open-file) · [Apple 文档选择器](https://developer.apple.com/documentation/uikit/uidocumentpickerviewcontroller)

草案 Tauri `importArticle` 接受 `{requestId, language, title?, source}`。来源变体包括 `{kind: "text", text}`、`{kind: "file", name, base64}`、`{kind: "url", url}` 和 `{kind: "feed", sourceId, itemId}`。文件选择器提供显示文件名以及大小受限的 UTF-8 `.txt`、`.md` 或 `.markdown` 字节。返回结果为 `{articleId, revision, selection}`。即使预览已被清理，资讯条目导入也会复用已有的保存文章及锁定修订版本。导入后的选区使用既有的打字与检查点操作，其当前修订版本会出现在 `library.lessons` 中。草案 `loadArticle` 接受 `{articleId, revision?}`，返回导入的原始正文、来源、元数据、文本块与句子区间、锁定课文及检查点。网络来源保留请求 URL 与最终 URL。

EPUB 选章使用 `{kind: "epub", name, chapter, xhtml, chapterTitle?, publicationAuthor?}`。选择器校验电子书后提供相对 XHTML 路径与章节正文。每个可选署名字段包含 1 至 160 个无控制字符的 Unicode 标量值，存在时参与请求重放校验。引擎优先使用导航目录中的章节标题，其次回退到 XHTML 标题和文件名主干；当章节无署名作者时使用出版物作者。显式传入的 `importArticle.title` 仍拥有最高优先级。引擎将解析后的标题和署名与可读正文一同存储，并在文件来源中包含 `chapter`。不含这些可选字段的请求保留先前的校验、标题回退与重放格式。

公开抓取遇到 HTTP 401 和 403 时会报告 `public_access_denied` 且 `retryable: false`。资讯刷新会在受影响来源的状态中暴露该失败，并保留其已缓存预览。发生该失败时，文章导入与 `recoverOfflineArticleCopy` 会保留所请求的链接并展示发布方跳转操作。返回 HTTP 200 但包含已识别条款确认提示的文章页面会报告 `article_access_required`。两种情况均保留任何已保存的修订版本元数据。瞬态传输错误则走常规下载重试流程。

对于本地文本或文件来源，可随新的请求 ID 和文本来源一并发送可选的 `edit: {articleId, expectedRevision}`。当规范化正文与生效标题一致时，引擎直接返回现有修订版本与检查点。仅修改标题时，引擎沿用已保存的解析结果、原文注音与输入规则创建新的修订版本与检查点。修改正文时会重新解析编辑后的文本，并保留文件导入的原始文件名、章节路径与署名；仅当某条原文注音对应的未改写整行在前后两个版本正文中均恰好出现一次时，才会迁移该注音。重放已提交的请求会返回其原始修订版本。过期的预期修订版本会返回 `revision_changed`。“我的练习”使用书库中的可选 `historical` 标志来标注带有进度或已确认片段的早期修订版本。

将已导入文章 ID 传入 `workPreview` 和 `beginWorkPortion`，即可规划并确认其按完整句子划分的片段。`workPreview.exceedsTarget` 将完整文章与提供的每日学习量进行比较。`library.lessons[].hasPortions` 记录该导入文章是否拥有已确认片段。已导入片段会出现在 `library.completedPortions` 中，并与内置片段共用相同的 `open`、`input` 和回顾操作。

可选字段 `library.lessons[].nextLessonId` 指定语言包顺序中的下一课内置课文。客户端通过返回的书库解析其当前修订版本与学习语言，使用 `previewArticleOverview` 打开后续课文，并仅在点击开始后激活练习。

`listFeeds({language?})` 读取内置来源注册表及本地覆盖与新增项。`refreshFeeds({sourceIds})` 每次最多接受 4 个已启用来源，返回 `{items, statuses}`。每条状态包含 `sourceId`，以及为 null 的 `error` 或引擎错误对象。刷新为每个来源输出有界快照；请求失败时，已缓存预览仍可通过 `listFeedArticles` 访问。每条预览包含 `sourceId`、`itemId`、可选的 `externalId`、`language`、`title`、`url` 以及可选的 UTC 纪元毫秒级 `publishedAt`。成功刷新后会替换客户端的预览快照。更早发起的缓存读取不能重新发布已被替代的快照，也不能上报其滞后的投递失败；当前缓存读取失败仍会向学习者展示。来自上一个学习语言的过期请求不能在当前发现页上报告来源列表或刷新错误。当选中的资讯预览条目离开当前快照时，两端前端均会关闭该预览。Atom 会依据重定向后的有效源 URL 以及源、条目和链接上作用域内的 `xml:base` 来解析相对条目链接，引擎选择首个符合常规公开文章 URL 策略的 alternate 链接。对于 Atom，无论元素先后顺序如何，有效的 `published` 字段均提供 `publishedAt`；若发布时间缺失或无效，则回退到更新时间。来源编辑与资讯刷新仅作用于发现流程。[Atom 基准 URL](https://www.rfc-editor.org/rfc/rfc4287.html#section-2) 书库能力字段 `canImportUrl` 表示桌面端 `curl` 运行时或移动端系统 TLS 传输可用。所有传输均遵循相同的公开 HTTPS 目标、重定向及响应限制。

内置的 `wikipedia_category` 类型从韩语维基百科特色条目分类中读取正文命名空间成员，使用发布方的数字页面 ID 作为 `externalId`，并通过对应的公开文章 URL 打开导语。由于分类成员不包含文章发布日期，因此省略 `publishedAt`。KBS WORLD Radio 的 RSS 提供不带时刻的发布日期，引擎将其存储为 UTC 午夜，以便发现页显示发布方声明的日历日期。日语维基百科 Atom 来源与英语来源使用相同的导入和缓存操作。

### 2.3 草案回环浏览器绑定

可选的桌面端启动器通过 `127.0.0.1` 提供编译后的 Web 或 Flutter 前端。注入的引导脚本负责适配既有的引擎调用接口：它从 URL 片段中读取随机启动令牌，将该片段从浏览器历史记录中移除，并将令牌保存在标签页的 sessionStorage 中以支持刷新重载。服务器校验精确的回环 Host 与 Origin，并要求两种传输均携带该令牌。浏览器在本地完成文件选择与下载。原生选择器命令与语言包发布版本变更在浏览器传输下不可用。

桌面端 `--browser` 构建会将目标平台的守护进程可执行文件、编译后的 `ui/` 和 `pack/` 目录以及 Node 启动器打包为 TAR 归档。解压后的 `launch.mjs` 相对于自身路径解析这些文件，并接受与开发启动器相同的路径和端口覆盖参数。两者均接收显式 `--data-dir` 指定学习配置文件目录。归档内包含与原生应用同一构建暂存产物中选定的 UI 与入门语言包。浏览器构建说明（`app/README.md`）

客户端向 HTTP RPC 端点发送包含 `version: 1`、客户端 `id` 和常规 `request` 的 JSON 信封。本地 WebSocket 承载 `waitForOverview` 通知，在 WebSocket 不可用时可退回 HTTP。响应返回相同的版本与 ID，并附带 `result` 或结构化 `error`。启动器通过有界 NDJSON 将相同的操作和载荷转发给 Rust 守护进程，并进行独立的响应关联。浏览器传输采用有界 HTTP 请求体与带掩码的 WebSocket 帧。[WebSocket 协议](https://www.rfc-editor.org/rfc/rfc6455.html)

### 2.4 草案本地语音绑定

`speak({selection, sentence, unit?})` 返回 WAV 数据 URL；省略 `unit` 时朗读所选句子。引擎根据锁定修订版本或已确认片段解析地址，并优先使用已有的内置录音片段。桌面引擎使用与学习语言匹配的已安装语音，系统提供程序分别为 Linux 上的 eSpeak NG、macOS 内置的 Speech Synthesis Manager 以及 Windows 上的 SAPI。对于日语，优先使用语境助词发音或可选的 `speechReading`，其次使用锁定单元读音或原文假名。包含未解析汉字的地址对该提供程序保持不可用。当将学习中的句子、单词或段落交给本地浏览器语音朗读时，两端客户端同样使用锁定的日语读音。

学习载荷可包含 `nativeSpeech: {sentences, words}`。其中的布尔数组按学习界面的句子和单元序号排列，指示原生提供程序可以朗读哪些地址。学习载荷上的 `hasAudio` 保留其“存在内置录音片段”的原义。

`overviewSpeech` 声明 `passageClip` 和 `summary` 的可用性。可选列表 `sentenceClips` 包含按顺序排列的句子序号，用于通过 `speak` 连续朗读整个所选段落；当每个待朗读句子都可从语言包录音读取或由锁定文本合成时该列表可用，独立标点可保持静默。优先播放精确的整段录音，否则按顺序请求分句音频。当播放被替换或学习者离开当前视图时，客户端取消该播放序列。

`speakOverview({selection, part, summaryDigest?})` 返回音频数据 URL。`passage` 请求优先读取语言包列出的锁定原始 MP3，否则读取内置 WAV。`summary` 请求返回内置摘要录音或本地合成的 WAV。`overviewAnalysis` 结果可为可朗读的生成摘要附加 `speechDigest`。传入该摘要哈希后，`speakOverview` 读取锁定选区当前的已缓存摘要，并在合成前校验其文本。读取音频绝不会将分析任务加入队列。宿主中标记为本地且语言匹配的 Web Speech 语音也可朗读可见文本。

回环守护进程通过有界工作线程处理语音请求，从而在不阻塞前台打字和导航的情况下运行合成。

## 3. 文章分析协议

| 操作 | 请求字段 | 结果 |
| --- | --- | --- |
| `getArticleAnalysis` | 文章 ID、修订版本 ID、可选的解析 ID 与片段 ID、请求的输出语言及范围（文章概览、片段概览、句子集合或可用回顾结果） | 包含范围、配置指纹、已提交游标和类型化分析单元的分析快照。 |
| `setAnalysisFocus` | 视图订阅 ID、文章 ID、修订版本 ID、解析 ID 及当前句子 ID | 优先级更新后的确认。在当前句子切换时发送。 |
| `watchArticleAnalysis` | 与快照相同的视图身份和范围，加上其游标 | 订阅 ID，以及按序推送的已提交变更或快照重置事件。 |
| `closeSubscription` | 订阅 ID | 确认。调度器会继续维护该文章剩余的分析工作。 |

每个分析单元携带结果类型、范围、输出语言、层级、依赖指纹和状态。状态区分 `queued`、`running`、`ready`、`empty`、`failed` 和 `unavailable`。就绪的摘要携带文本与依据；就绪的译文携带文本及适用的原文修订版本或哈希；就绪的卡片单元携带已校验的单词或语法卡片及其出现位置。失败状态包含持久错误码并标明是否可重试。空单元表示卡片分析成功但匹配数为零。不可用单元标明缺少的资源或被禁用的能力。

游标由文章 ID、修订版本 ID、可选解析 ID、请求范围、配置指纹和已提交序号构成。注册流并在同一排序边界下重放后续已提交结果。重复的单元事件可根据键与提交序号忽略。若缺失重放覆盖范围，则发送带权威快照的重置事件。配置或范围变更需要获取新快照。被保留的锁定历史修订版本仍然有效；若视图跟随当前修订版本，则需显式发送修订版本变更信号，由其重新打开新修订版本。UI 丢弃来自旧订阅的事件，并保持会话输入状态绑定到锁定的输入方案。传输监听器按订阅 ID 路由事件，使适配器可在初始化期间暂存更新而不丢失数据。

草案概览响应在摘要或摘要译文处于待处理状态时附加游标 `{articleId, sequence}`。`waitForOverview(cursor)` 在相关提交完成、摘要或译文失败、游标过期或达到 750 ms 超时后返回 `{sequence, changed, reset}`。进程内缓冲区为概览与句子更新保留 64 条通知。失败状态保存在进程内存中并支持重试。客户端在返回后（包括超时后）重新读取当前活跃选区和参考语言。发生页面导航或参考语言变更后，来自旧视图的结果将被丢弃。

生成的 `summary.evidence` 包含所请求的精确课文或已确认片段内不重复的从零开始的句子序号，顺序与经校验的结果一致。对于片段而言，序号 0 指向该片段的首句。当译文处于待处理、重试状态或在重启后读取已提交摘要时，引擎均暴露相同的依据列表。

待处理的句子译文与语境结果附带分析游标，包含相同的文章与序号字段，外加不透明的 `job` 指纹和 `stream` 身份。该指纹已纳入锁定来源、精确句子、输出语言及提供程序依赖。`waitForAnalysis(cursor)` 在指定任务完成、游标需要重置或经过 3 秒后返回相同的状态字段。Tauri 外壳和回环宿主均将这些有界等待与前台请求分开服务。客户端在视图或语言切换时丢弃过期等待，并在返回时重新读取匹配的句子窗口。有界超时也使客户端能够在无提交发生但队列容量变化时重新尝试。丢弃等待不会影响已提交结果及其他请求。

对于学习页的查词、例句查询、句子讲解或朗读响应，在应用结果前必须将请求的选区（包含其修订版本与参考轨道）以及请求的句子或单词地址与当前地址进行比对。学习者阅读当前修订版本时，来自早期修订版本的响应仍可能以相同的句子与单词序号抵达。

`library.canPreparePassageAnalysis` 声明对 `preparePassageAnalysis` 的支持。它针对锁定课文或已确认片段接受 `{selection, references, position?}`，最多支持两种按序排列的参考语言，位置从 0 开始。引擎按原文顺序遍历每个句子、按请求顺序遍历每种参考语言，先检查译文再检查语境分析。每次请求最多检查 8 个单元，并最多入队 1 个后台任务。响应为 `{next, cursor?}`：带游标时表示客户端应通过 `waitForAnalysis` 等待后再从 `next` 重试；无游标且 `next` 为数值时继续扫描；`next` 为 null 表示范围扫描完成、参考语言选择为空、服务缺失或受自动清理策略约束而终止。整轮扫描必须保持相同的选区与参考语言顺序。

后台任务共享既有的句子缓存指纹。可见译文与显式请求可提升匹配的排队任务优先级。工作线程优先执行这些请求、概览工作及预览任务，再执行后台分析。客户端在标准学习模式或锁定回顾视图可见时推进扫描，并在重新打开时检查已提交结果。当视图关闭或挂起时，停止请求后续单元；正在执行中的结果只要文章缓存纪元仍有效，仍可提交。

对于需要分块处理的短文或已确认片段，`overviewAnalysis` 会分别将按句对齐的分块笔记与最终综合任务加入队列，并可在每次提交后发布游标更新。在最终综合就绪之前，概览始终保持 `pending` 且 `summary: null`。某一步骤失败时，重试会复用同一精确范围内已提交的经校验笔记，从缺失步骤继续执行。摘要翻译在最终综合完成后启动，并沿用既有的参考语言流程。[概览预算](../subsystems/local-analysis.md#4-scheduling-and-lifecycle)

移动端原生挂起或内存压力会暂停文章分析工作线程，即使仅配置了独立翻译模型也不例外。已接受的任务保留在有界队列中，已提交的结果仍可访问。被中断的前台请求或概览步骤保持待处理状态，并在工作线程恢复资格后于同一缓存纪元继续执行。等待中的请求无需重新提交即可观察到恢复后的结果。已经执行中的同步独立翻译若其范围仍然有效，可以完成并提交。

生成摘要或源码分块笔记中的书写数字必须获得其引用行的支持。由连字符、斜杠或冒号连接的数字序列必须作为一个整体匹配。每次中间合并均须保留来自每个输入笔记的至少一条引用。英文最终综合最多可引用 4 条支持所选细节的原文行。当英文对话的最终步骤能够直接使用源码笔记时，它会读取结尾行以及输入预算内可容纳的笔记引用，结果包含一条结尾引用。只有当某条笔记对应的行被引用时，该笔记才提供数字依据。无效数字会导致该步骤在输出提交前失败。后续重试使用同一来源范围，且只有在获得经校验的摘要哈希后才会启动摘要翻译。

英文对话步骤若将同一描述归属给另一位已知人物，且所引用的原文行仅支持另一人的姓名，同样会判定失败。该规则适用于[概览设计](../subsystems/local-analysis.md#4-scheduling-and-lifecycle)中定义的简单说话人绑定陈述。它复用既有的失败状态与重试机制，摘要翻译则等待经校验的结果产生。

生成的 `summary` 包含 `digest`，即其经校验 UTF-8 文本的 SHA-256 哈希。`translationStates` 映射表为每种受支持的请求参考语言报告 `pending`、`ready`、`failed` 或 `unavailable`。就绪译文保留在 `summary.translations` 中。若源摘要包含书写数字，就绪译文必须完整保留这些规范化后的数字出现次数，允许调整顺序及使用等价标点或数字全半角。若源摘要出现受支持的星期名称，译文也须保留相应星期名称及其出现次数。引擎在读取时会重新校验较早缓存的译文，并将未通过校验的结果视为缺失。要准备或重试单一译文，请随当前有序 `references` 发送 `retryTranslation: {reference, digest}` 并将 `retry: true`；后续轮询保留 `retryTranslation` 并将 `retry: false`。引擎会从缓存读取已校验摘要与其他译文。过期哈希返回 `revision_changed`。在自动清理策略保持生效的情况下，精确请求仍可在精简后准备所选译文。

协议使用有序事件 `unitCommitted`、`snapshotReset` 和 `revisionChanged` 并附带相应游标。瞬态状态可包含在快照中或单独发信号通知，但不推进持久游标。单元提交可能以任意句子顺序到达。阅读 UI 与回顾列表共用同一份数据。连接断开后可通过重新获取快照恢复。

## 4. 练习协议

Android Tauri 宿主接受用于当前学习页输入框的 `set_study_keyboard_capture({enabled})`。客户端会按焦点状态、学习页导航和共享键盘偏好顺序串行化这些变更。宿主在 Activity 线程上应用该设置并返回结果布尔值，初始状态为关闭。启用后，来自实体字母键盘的可打印按键可以在 Android 向下传递原始事件前收起系统输入法，同时输入框保持焦点。该捕获状态为瞬态，不包含在引擎请求信封或便携式备份中。

iOS 与 iPadOS 的 Tauri 宿主提供无参数的 `has_study_hardware_keyboard`，返回 Game Controller 是否检测到已连接的实体键盘。开启抑制功能后，前端会在已聚焦学习输入框的受信任输入事件上查询宿主；若返回肯定结果，则在任何活跃输入法组字提交后，对该编辑器应用 WebKit 的 `inputmode="none"` 提示。输入框保持焦点，按键按所选输入方案处理。点击开始输入时恢复先前的输入模式。离开输入框、应用失焦或关闭该偏好设置时释放捕获。[Game Controller 键盘 API](https://developer.apple.com/documentation/gamecontroller/gckeyboard)

| 操作 | 请求字段 | 结果 |
| --- | --- | --- |
| `beginPractice` | 客户端生成的会话 ID、文章 ID、修订版本 ID、解析 ID、所选片段 ID 或提案 ID，以及输入方案选项 | 会话、解析后的输入计划、零检查点与已保存版本，并激活所选片段的分析任务。使用相同会话 ID 和参数重复调用返回已有会话。 |
| `resumePractice` | 会话 ID | 锁定的文章与解析引用、锁定的输入计划、持久化检查点与统计总计。 |
| `listPracticeSessions` | 可选的文章或状态筛选条件、分页大小与续页游标 | 包含进度与已保存版本的会话摘要列表。 |
| `savePracticeProgress` | 会话 ID、预期已保存版本、变更 ID、累计检查点、自上次确认版本以来的有界变更批次，以及可选的请求状态 | 已接受版本、持久化检查点、状态与累计总计；或携带当前版本的版本冲突结果。 |
| `getArticleReview` | 文章修订版本、可选的解析 ID、片段 ID 与会话 ID、卡片类型与筛选条件、分页大小与续页游标 | 分组后的卡片及其出现位置锚点、摘要可用性、分析游标及可选的会话错词元数据。 |
| `setLearnerItemState` | 学习项 ID 与熟悉度状态 | 已保存的学习者条目状态。重复提交相同的替换操作是安全的。 |

回顾分页使用与筛选条件及所选分析快照绑定的游标。若结果变更或学习者状态变化导致排序失效，则返回快照重置。

已安装语言包草案使用带锁定 `Selection` 的 `reviewVocabulary`。它返回有出处依据的编辑释义与辞典释义、精确的句子与单元序号，以及每个回顾 ID 当前的生词熟悉度标志。当已证实单词缺少兼容释义时，结果行会在锁定文章解析内按其精确书面词形与读音归组，将 `sense.source`、`sense.entry` 和 `sense.gloss` 置空并保留原始序号；这些行与保存无辞典释义单词时使用的作用域内词形观测身份一致。`setReviewUnfamiliar` 接受同一选区、返回的回顾 ID 和布尔值 `unfamiliar`，重复标记同一 ID 仅产生一次效果。可选的检查点 `mistyped` 锚点用于支持当前会话的错词筛选。草案 `open` 返回内置句子与单词录音的 `hasAudio`，`library` 返回每个已完成长文片段的作品修订版本、选区 ID、句子范围、章节与字符数。

`lookup` 与 `reviewVocabulary` 中的辞典释义可包含 `classifications: {edition, tags}`。每个标签包含 `axis`、`value` 及支持字段 `sourceTag`。外层释义的 `source` 与 `entry` 定位出处依据，且释义身份不受可用分类影响。草案分类轴包括 `partOfSpeech`、`entity`、`lexical` 和 `publisherGrade`。当 KRDict 显式提供分级时，`publisherGrade` 暴露 `beginner`、`intermediate`、`advanced` 和 `ungraded`。客户端将筛选选项限定在当前选区实际观测到的分类范围内。

练习进度更新携带锁定的计划 ID、游标地址、当前尝试及其已接受与已跳过的步骤 ID，以及匹配器检查点。其变更批次明确列出不重复的新输入或新跳过目标 ID、新结束的句子、按输入步骤新增的错误计数、正确与错误输入增量以及活跃耗时毫秒数。引擎会同时对照锁定输入计划与会话片段校验每个字段，校验范围与允许的状态转换，并原子地应用成功批次。进入完成状态要求所选片段中每个必打句子都存在完成记录。已完成或已放弃的会话为终态，其回顾记录应与下一次练习会话分离。

UI 使用下发的输入计划负责活跃的打字循环与匹配器。每个会话同时最多保留一个在途保存请求，在等待确认期间累积后续输入，并仅在收到确认后推进预期版本。网络或 IPC 失败时，可使用相同变更 ID 和完全一致的载荷重发。引擎识别最后一次已提交变更并返回其确认，不会重复累加计数。遇到过期或冲突版本时，客户端须先重新加载再继续保存。复用同一变更 ID 却携带不同内容属于无效请求。持久化检查点会为已提交的直输保存匹配器状态，以便恢复部分有效的拼写；活跃的输入法组字则随 UI 输入会话结束而失效。原始按键事件不属于本协议。

### 草案练习变更操作

`library.canManagePracticeSessions` 声明对 `beginPractice`、`resumePractice` 和 `listPracticeSessions` 的支持。草案 `beginPractice` 接受 `{selection, sessionId, inputProfile, parseId?, replace?}`。选区锁定某个修订版本及整篇文章或先前已确认的片段。客户端在每次开始练习时生成一次会话 ID。重放相同请求会解析该会话的当前或已归档检查点；对已使用的 ID 更改请求参数返回 `invalid_request`。覆盖现有练习重新开始需要通过 `replace: {sessionId, expectedVersion}` 指明该当前练习；引擎在发布全新游标的同一事务中归档先前的练习，过期的替换请求返回 `version_conflict`。

`resumePractice({sessionId, trackId?})` 解析精确的已保存范围与匹配器。可选的 `trackId` 用于在已保存的学习语言内切换参考轨道。两个操作均返回带 `session` 字段的常规学习载荷。会话摘要包含 `id`、`selection`、`articleId`、`revision`、`parseId`、可选的 `portionId`、`planId`、`status`、`current`、`sequence`、`accepted`、`errors`、`elapsedMs`，以及记录的 UTC 纪元毫秒级时间戳 `createdAt`、`updatedAt` 和 `endedAt`。同一修订版本的各个片段共享文章级解析身份，而可执行输入计划仍专属于其范围和输入方案。草案状态包括 `inProgress`、`paused`、`completed` 和 `abandoned`。查询操作为只读，保留暂停状态。归档未完成的练习会将其标记为已放弃，已完成练习在归档后仍保持已完成状态。已归档练习可按 ID 查看，而写入操作仅允许作用于当前练习。

已归档会话摘要还包含 UTC 纪元毫秒级的 `archivedAt`，以整秒精度反映记录的归档事件（包括从备份恢复的历史记录）。已完成且已归档的练习保留其原始 `endedAt`。

`listPracticeSessions({articleId?, status?, current?, language?, limit?, cursor?})` 按最新优先顺序返回 `{sessions, nextCursor?}`，并以稳定的身份字段打破平局。当 `current: false` 时按归档时间戳排序；其他筛选条件在可用时按记录的会话更新时间排序。使用续页游标时须复用相同的筛选条件。按文章筛选会包含该文章的已保存片段。已完成结果既可能是当前练习也可能是已归档练习，由 `current` 标识。可选的 `language` 按学习语言标签筛选。

`library.canReviewArchivedPractice` 声明支持已归档列表投影。当 `current: false` 时，每条可访问记录包含其锁定来源的 `title`，以及（对于已保存片段）从零开始且终点不含的全局句子序号范围 `range: {start, end}`。锁定来源或输入计划不可用的记录会被跳过，因此不满页或空页仍可能携带续页游标。客户端通过 `resumePractice` 按 `sessionId` 打开所选记录，并将其返回的检查点渲染为只读回顾视图。

`open` 与 `configurePractice` 会在检查点中返回不透明的 `sessionId`。草案 `input`、`retrySentence`、`skipWord` 和 `restart` 调用在既有的 `selection` 和预期 `sequence` 之外，接受该 `sessionId` 与客户端生成的 `mutationId`。两个 ID 必须成对发送，且均为 1 至 128 个 ASCII 字母、数字、连字符或下划线字符。同时省略两者则沿用旧版仅依赖序号的契约。

遇到不确定的投递失败时，使用相同的操作、精确选区、序号、两个 ID、按键及耗时进行重试。只要它仍是该选区最近一次已提交变更，引擎就会返回原始检查点与 `rejected` 标志，即便在应用重启之后也是如此。使用最新令牌却提交不同内容返回 `invalid_request`。遇到更旧的版本或会话时返回 `version_conflict`，客户端需重新打开锁定选区。重练操作会返回新的会话 ID，但在更新的变更替换确认之前，对其自身的重试仍可使用先前的会话 ID。

草案 `open` 与 `configurePractice` 还会返回 `planId`，用于不透明地标识匹配器版本、选定范围、已解析单元、输入方案、有序变体以及当前启用的语言包内嵌罗马音规则表。当日语直输启用宽容匹配且当前活跃语言包内嵌了 `romaji` 载荷时，学习载荷会包含 `romajiRules`，从而确保两端客户端在离线状态下评估完全一致的宽容拼写与动态输入提示。仅更改参考语言不会改变 `planId`。同时收到 `planId` 与 `sessionId` 的客户端通过 `savePracticeProgress` 提交常规输入，发送 `selection`、`sessionId`、取自上次已保存 `sequence` 的 `expectedVersion`、`mutationId`、`planId` 及 `elapsedMs`。载荷以 `checkpoint` 形式携带累计游标 `{sentence, unit, typed, complete}`，并以 `completed`、`tailMistakes`、`acceptedDelta`、`errorDelta` 和 `lastRejected` 描述本次变更。响应为 `{checkpoint, rejected, status, metrics}`。成功批次将 `sequence` 递增一次，并返回已提交检查点及派生的展示计数。

学习载荷与练习变更确认均包含 `metrics: {characters, words, typedCharacters, typedWords}`。前两项计数描述完整锁定段落或已确认片段，采用片段规划器的计数规则。已输入计数由已提交覆盖进度、显式跳过以及已解析匹配器推导得出，不含自动排版内容与临时匹配器前缀。重新打开或重放同一已保存状态会得到完全相同的计数。这些字段不为旧版检查点增加额外的存储或回执要求。

每次批次在当前句内发送 1 至 32 个经评估的输入。每条 `completed` 记录给出 `unit` 序号、有序拼写 `variant` 序号、可选的精确已接受 `spelling`（用于日语宽容直输完成显式 `keys` 列表之外的语言包规则拼写），以及该单元活跃期间观测到的 `mistakes`。`tailMistakes` 统计未完成游标处的错误数。输入法保存还可在每条 `completed` 记录上提供 `imeOffsets` 并在批次上提供 `tailImeOffsets`，表示为该单元规范拼写中的绝对 UTF-8 结束偏移量，用于保留在渲染文本中合并显示的独立提交次数。引擎会对照输入计划校验推进步幅、精确拼写与匹配器前缀，并核对两项声称的计数增量。单次变更可以结束当前句并越过下一个打字目标之前的纯展示内容；下一句的评估输入则开启新批次。

`library.canPausePracticeSessions` 声明 `savePracticeProgress` 支持可选的 `requestedStatus`。暂停练习时将其设为 `paused` 并附带剩余活跃耗时。仅变更状态的保存需重复精确的当前游标，发送空的 `completed` 数组、为零的评估增量与 `tailMistakes`，以及 `false` 的 `lastRejected`；该保存仍会推进已保存版本并记录可重放回执。只要会话保持未完成状态，暂停请求也可附带符合既有边界的有效评估输入。继续已暂停会话时，以仅变更状态的载荷将 `requestedStatus` 设为 `inProgress` 且耗时置零。暂停期间不计入活跃练习时长。后续省略 `requestedStatus` 的有效打字批次或继续快捷键也可重新激活当前已暂停的练习。已完成和已放弃的练习会拒绝此类写入。

两端客户端均在待提交输入之后发起显式返回或导航暂停，并在触发手势时冻结活跃计时。应用内导航会保持当前会话与缓冲区存活，直到保存队列排空；若排空期间出现新的导航请求，则覆盖早前的目标页。隐藏或挂起视图时，若连接仍可用也会尝试执行同样的保存。点击继续练习时，先加载锁定游标并确认恢复，再启用输入。常规练习变更响应包含最终生效状态，回执重放也返回相同状态。

两端客户端在一个保存请求在途期间继续即时呈现打字反馈，按有界时间间隔并在句子边界或快捷键操作前刷新缓冲输入。重打本句、显式跳过与整篇重练在前序打字批次获得确认后沿用既有命令。过期的计划、会话或版本需要重新打开。重放最新批次遵循与其他草案变更相同的回执规则。

### 4.1 片段规划与估算操作

Web 与 Flutter 编辑器使用 `previewStudyPortion` 进行确定性规划，使用 `reviseStudyPortion` 进行手动边界调整，并使用 `beginWorkPortion` 确认所展示的片段范围。规划操作接受 `targetQuantity`、`targetUnit` 和 `preferOverTarget`。兼容接口 `workPreview` 同样接受早期的 `targetCharacters` 和 `preferOver` 字段。预览结果包含 `targetQuantity`、`targetUnit`、`characters`、`words` 以及带有范围和进度的 `estimate`。草案请求 `estimateStudyTime` 接受 `{language, quantity, unit}` 并返回 `{minMinutes, maxMinutes, personalized}`。规划与估算均接受可选的输入方案，默认采用直输模式。[草案作品接口](runtime-and-language-packs.md#complete-source-works-and-saved-portions)

`workPreview.coveredSentences` 统计锁定作品修订版本中已遍历的不重复句子数；`typedSentences` 统计具备经校验完整输入记录的句子数；`unknownCoveredSentences` 统计打字记录不可用的已覆盖句子数。`sentences` 中每条已覆盖行携带 `coverage`，取值为 `typed`、`skipped`、`automatic` 或 `unknown`；未访问行省略 `coverage`。客户端兼容仅返回 `coveredSentences` 的旧响应。尝试级回顾则使用所选检查点自身的 `skipped` 锚点。

未指定显式起止范围时，`workPreview` 在存在未完成片段时默认指向最近一个未完成片段。从完成页进入时，客户端传入 `nextUnread: true`，无论是否存在其他未完成片段，都预览首个连续未读范围。自动草案会在下一个已遍历句子之前停止。显式起止端点可以包含已遍历句子，并在对应精确练习未完成时恢复该练习。

对于已全篇学完且未请求范围的作品，返回空草案并将预览窗口默认定位至最早残留的曾跳过句子；若提供了 `windowStart` 则以 `windowStart` 为准。客户端将草案修订为非空范围即可选中该窗口内的句子。确认选段时，若该精确范围的当前练习已完成且包含打字或跳过记录，则携带其带版本的 `replace` 引用调用 `beginPractice`，在打开新检查点的同一事务中归档该已完成练习。

`previewStudyPortion({trackId, articleId, revision, parseId?, targetQuantity, targetUnit, preferOverTarget?, expectedProgressVersion?, inputProfile?, nextUnread?, windowStart?})` 返回 `{proposalId, preview}`。嵌套的 `preview` 沿用 `workPreview` 结构，并以 `draftId` 携带相同 ID，同时提供 `parseId` 和 `progressVersion`。`workId` 作为 `articleId` 的别名受支持。若传入解析 ID 或进度版本，则必须与当前锁定快照一致。`reviseStudyPortion({proposalId, start, end, windowStart?})` 基于原计划派生新的手动提案，并对照同一快照校验范围。提案 ID 不包含 `windowStart`，因此重叠读取可为同一提案获取不同的视口窗口。引擎在内存中保留最近签发的 128 个不重复提案，过期 ID 返回可重试的 `version_conflict`。

向 `beginWorkPortion` 发送提案 ID 与展示的起止端点。引擎在注册事务内校验提案对应的作品、轨道、修订版本、解析、进度及精确范围。发生冲突时，客户端通过新预览恢复意图端点，并将确认权交还给学习者。

`workPreview` 为非空范围返回不透明的 `rangeToken`，用于标识锁定作品修订版本、适用的导入解析出处、精确句子端点及包含覆盖处置在内的已保存作品进度。客户端将其与展示的端点一同发送给 `beginWorkPortion`，引擎在单个写事务内完成校验并注册范围。过期的进度快照或不匹配的范围会在注册前返回可重试的 `version_conflict`（包括完整重打将某句由跳过改为完整输入但未推进覆盖范围的情形）。两端前端针对相同端点重新获取预览，并等待学习者再次确认。旧版请求可省略该令牌。

`getArticleProgress({trackId, articleId, revision, parseId?})` 读取精确的内置或导入文章修订版本，返回 `articleId`、`revision`、`parseId`、规划用 `progressVersion`、`coveredRanges` 及 `nextUnvisitedSentence`。每个范围包含从零开始的 `start`、不含端点的 `end`，以及取值为 `typed`、`skipped`、`automatic` 或 `unknown` 的 `disposition`。到达篇末时 `nextUnvisitedSentence` 为 null。可选的 `unfinishedSession` 包含 `sessionId`、`selection` 及检查点 `sequence`，用于标识最近确认且存有进度的未完成片段（或适用的整篇文章练习）。覆盖统计会合并整篇文章、所有已确认片段及其已归档尝试。不匹配的 `parseId` 返回 `version_conflict`。该读取不会创建练习会话或调度分析任务。

草案书库返回最近 7 个 UTC 日历日的 `recentPractice` 记录（格式为 `{language, day, passages, completed}`）以及已完成选区的 `completionDates`（格式为 `{lessonId, revision, day}`）。这些值均源自已提交的本地检查点与便携式历史记录。

浏览上下文时，前端使用相同的作品修订版本、生效规划设置、精确非空草案范围以及请求的 `windowStart` 调用 `workPreview`。响应最多返回 36 句原文。前端应用新窗口与覆盖标记，同时保留当前草案 ID、进度版本、范围令牌及耗时估算。点击开始时仍会在浏览后校验草案的进度快照。重叠的滚动请求会保持当前可见的原文锚点；若预览已变化或锚点落在返回窗口之外，则丢弃响应。章节跳转或显式翻页操作则定位到请求窗口的首句原文。译文订阅跟随新窗口中的可见句子。

`requestStudyBoundaryRecommendation({proposalId})` 接受来自 `previewStudyPortion` 的提案 ID。每条响应包含 `inputProposalId` 以及 `pending`、`retained` 或 `ready` 状态。若推荐范围发生变化，返回 `ready`、新的 `range` 以及对照原始快照校验过的全新 `{proposalId, preview}`。当编辑器关闭或重新规划时，调用 `releaseStudyBoundaryRecommendation({proposalId})` 释放该提案尚未完成的模型推理工作。

既有客户端绑定也支持可选的 `workPreview.proposalId`，用于标识至少包含两个候选的短名单。客户端随原始规划输入一同发送该短名单 ID，接收 `{state: "pending"}`、`{state: "retained"}` 或 `{state: "ready", range}`。要预览返回的范围或恢复该短名单的确定性止点，可将短名单 ID 作为 `suggestionId` 连同起止端点与相同规划输入传给 `workPreview`。引擎在生成计数与估算的同一读取快照内校验精确解析、短名单、已保存进度和端点；提案变更时返回 `version_conflict`。当延迟到达的自动建议过期时，客户端保留用户编辑后的范围并刷新覆盖进度；点击“恢复建议”可重新请求一份确定性草案。

| 操作 | 请求字段 | 结果 |
| --- | --- | --- |
| `getArticleProgress` | 文章修订版本与可选解析 ID | 已覆盖范围及处置状态、下一未访问句子、进度版本及未完成会话（如有）。 |
| `previewStudyPortion` | 文章修订版本、解析 ID、目标数量与单位、`preferOverTarget` 及可选预期进度版本 | 确定性提案 ID、解析后的进度版本、建议句子范围、实际计数与耗时估算，或篇末结果。不会将任何任务入队。 |
| `requestStudyBoundaryRecommendation` | 来自 `previewStudyPortion` 的提案 ID | 与输入提案 ID 绑定的异步结果。推荐范围变化时返回带相同字段的新提案，否则对原提案返回保留结果。 |
| `reviseStudyPortion` | 当前提案 ID 及请求的起始与不含终点句子序号 | 带已校验端点、计数和估算的不可变手动提案。该修订不会创建分析任务。 |
| `requestPortionPreviewTranslations` | 预览视图 ID、文章修订版本与解析 ID、所选参考语言，以及标有优先级的有界可见句子序号列表 | 该窗口内的已缓存结果与逐句状态，若有待处理工作则附带任务 ID；通过已安装的离线句子翻译提供程序调度缺失句，并在句子集合分析流上发布已提交结果。 |
| `releasePortionPreviewTranslations` | 预览视图 ID | 释放该视图的待处理任务与句子事件订阅；共享任务仍为其他视图及学习消费方保留。 |
| `estimateStudyTime` | 语言、已知时的输入方案引用、目标数量与单位 | 取整后的时长范围与估算依据。不触发大模型推理或文章分析。 |
| `setDailyStudyTarget` | 语言、数量、单位与布尔值 `preferOverTarget` | 供后续选段使用的已保存偏好。省略 `preferOverTarget` 时保留当前值，或为新目标采用该语言默认值。 |

`setDailyStudyTarget({language, quantity, unit, preferOverTarget?})` 校验学习语言并接受 1 至 10,000 的整数数量，返回已保存的 `{quantity, unit, preferOverTarget}`。`library.dailyStudyTargets` 包含已保存的覆盖配置，`library.dailyStudy` 提供通用及按语言区分的默认值。选段预览会对照共享的已保存目标补全省略的规划字段，并将解析后的值锁定到该提案上。既有提案与已确认片段保留各自的规划参数。

`migrateDailyStudyTargets` 接受旧版前端按学习语言标签键控的映射表，并返回引擎已保存的映射表，在升级时补全缺失的覆盖项。备份恢复后，恢复出的映射表（即便为空）优先于旧版值。

每个瞬态提案 ID 都绑定到其修订版本、解析、已保存进度版本、目标设置和精确句子范围。手动修订会对照该解析校验两个序号，并要求非空范围。UI 将响应关联到当前编辑状态，在匹配提案就绪后再启用 `beginPractice`。来自当前规划上下文的有效模型推荐可更新建议范围，同时保持用户已手动编辑的范围不动。开始练习时，引擎对照当前源文本与进度校验已确认提案，并将其精确范围与会话一同持久化；过期引用需要重新预览。恢复练习使用锁定片段与精确检查点。片段完成后合并进度，并返回首个未访问句子（包括遗留在已确认范围之外的空隙）。

`requestPortionPreviewTranslations({viewId, trackId, articleId, revision, parseId, reference, visible})` 接受 1 至 8 个不重复的绝对原文句子序号，每行为 `{index, selected?}`，并支持以 `workId` 作为 `articleId` 的别名。引擎对照已保存的学习配置校验所选参考语言，校验语言对、句子边界与精确解析，随后将 `selected` 行排在前面并保持各自的原文顺序。响应包含 `viewId`、`articleId`、`revision`、`parseId`、`reference`、`translations` 及可用时的待处理 `taskId`。早期客户端仍可提供其解析后的 `referenceLanguages` 列表。

每次请求都会替代该视图早前的事件订阅，并移除对当前窗口之外任务的需求。引擎通过本地提供程序推进首个缺失行的翻译工作，前端在完成后利用游标请求下一符合条件的行。待处理游标在句子集合分析流上携带视图 ID 与任务 ID；视图被替代或释放后，旧游标会收到重置事件。`releasePortionPreviewTranslations({viewId})` 移除该视图的排队需求并唤醒其等待订阅者；其他视图或已确认的学习段落会保留共享任务，已运行中的翻译仍可完成并写入常规缓存。客户端在切换参考语言时打开新视图，忽略已被替代窗口的结果，并在译文更新时保持原文滚动锚点不变。

草案 Tauri `sentenceTranslations` 绑定接受 `{source, reference, indexes}`。学习页使用 `{kind: "study", selection}` 及相对于锁定课文或片段的索引；兼容调用方可使用 `{kind: "work", trackId, workId, revision}` 及绝对原文索引，并通过 `releaseSentencePreview` 释放旧视图。两种绑定均返回 `{index, state, text, provenance, cursor?}` 行，状态为 `pending`、`ready`、`failed` 或 `unavailable`，来源为 `authored`、携带来源 ID 与贡献者的 `corpus`、`dedicatedModel` 或 `localModel`。在编辑译文与精确语料库译文之后，引擎会先检查两个已配置提供程序的缓存，再将推理入队；两者均就绪时独立翻译模型结果优先，已提交的共享模型结果在重新打开后保持就绪。未命中缓存时，先尝试匹配的独立翻译方向，再回退至共享模型。独立翻译结果以其模型、分词器、运行器身份及原始句子地址作为缓存键。

在写入或读取任一提供程序的缓存前，必须检查生成句子译文中的书写数字与受支持的星期名称。数字检查识别等价数字全半角、受支持的东亚日期与时刻标注、小时前导零以及分组电话号码中的空格，必须保留完整的数字组及其数值（含重复项）。受支持的距离单位（英里、公里、米、英尺、英寸）、每小时速率、质量单位（克、千克、盎司）以及容积单位（毫升、升）须与原单位保持配对；摄氏度或华氏度数值须保留其书写数值与温标。校验器识别英文缩写与拼写变体，以及常见中文、日语和韩语单位名称。原文声明的上一周、本周或下一周必须与译文中对应星期前的显式周次一致；同一星期检查也适用于生成的概览参考译文。未通过校验的旧缓存结果会按常规提供程序选择重新生成。编辑译文与精确语料库结果保持原有优先级。

在学习页发起显式重试时，发送 `retry: true` 与单个句子索引。引擎复用已就绪译文或待处理任务，并对该句子与参考语言重新提交失败的最终提供程序。当独立翻译方向是唯一合格提供程序时，失败的独立方向也可重试。常规读取与预览请求保持原有行为。轮询待处理请求时不得携带重试标志，以免重复失败绕过学习者的显式重试操作。

### 4.2 共享与语言偏好操作

草案 `configurePractice` 接受 `{selection, inputProfile}` 并返回常规的 `open` 结果。首次配置会将该输入方案锁定到课文修订版本与当前练习尝试，既有进度保留原有方案。方案包含 `mode`（`direct` 或 `japaneseIme`）、`lenient` 和 `autoSkipPunctuation`。输入法变更操作在 `key` 中携带一个已提交的字素簇，直输变更继续携带单个可打印 ASCII 按键。非默认输入计划通过 `inputKeys[sentence][unit]` 返回，保留原始单元索引。

| 操作 | 请求字段 | 结果 |
| --- | --- | --- |
| `getStudyPreferences` | 学习语言标签 | 共享偏好值（含排序后的参考语言库）、解析后的语言配置与生效参考语言、继承状态、受支持控件及已保存偏好版本。 |
| `updateStudyPreferences` | 显式作用域（共享或某个语言标签）、变更字段及预期偏好版本 | 更新后的值与版本号，或版本冲突结果。在语言作用域下，传入 `referenceLanguages: null` 可恢复继承。 |

`getStudyPreferences({language})` 返回已保存的 `{version, shared, referenceLanguages, languageProfiles}`，以及 `language`、`profile`、`effectiveReferenceLanguages`、`inheritsReferenceLanguages` 和 `supportedControls`。`library.studyPreferences` 返回已保存字段，若配置尚未初始化则返回 null。两端前端通过 `migrateStudyPreferences` 将既有浏览器偏好记录导入引擎；若引擎已完成初始化，则直接返回当前引擎状态。

`updateStudyPreferences({scope, expectedVersion, changes})` 执行部分更新并返回新的已保存记录。在学习语言作用域下，可通过 `display` 或 `typing` 传入已编辑项，或将 `referenceLanguages` 设为有序列表或 null。参考语言编辑器可在共享作用域下同时提交共享 `referenceLanguages` 与 `profileReferences` 映射表，表内每项用于替换单个语言配置的列表或以 null 恢复继承。引擎在单个事务内校验全部变更，若预期版本已过期则返回可重试的 `version_conflict`。

设置页中的输入方案选择与当前活跃阅读会话相互独立。部分更新会保留无关偏好。显示设置变更会即时应用到使用该语言的视图，而恢复的会话保持其启动时确认的输入计划。

每个学习语言配置最多解析两种不重复的参考语言标签。自定义选择会对照当前共享参考语言库及学习语言本身进行校验。在作用域为该学习语言的学习视图中，使用解析后的列表校验文章分析、预览、查词和回顾所请求的译文与讲解语言。参考语言变更会按新的输出范围刷新受影响的展示订阅。缓存结果按输出语言保留，仍被请求的单元无论优先级如何均可直接复用。[参考语言偏好](storage-and-backup.md#52-reference-language-preferences)

## 5. 本地模型输入与输出契约

模型提供程序接收有界、带版本的数据并返回结构化结果。共享引擎负责提供上下文、校验结果、提交存储并发布分析事件。提示词与解码参数归属于[分析设计](../subsystems/local-analysis.md)。文章与资源片段一律仅作为数据处理，提供程序调用不授予任何工具能力。

| 任务 | 输入 | 必需输出 |
| --- | --- | --- |
| 学习边界推荐 | 学习语言、有界的合格候选 ID 短名单、相邻节选及结构断点标记 | 所提供的候选 ID 之一。引擎在返回修订提案前校验成员归属与提案时效。 |
| 摘要 | 短文或所选片段正文，或该范围附带依据的分块笔记、学习语言及最多两种初始参考语言 | 一句自然语言摘要及支撑原文锚点。可选的初始译文必须与精确摘要一致。 |
| 摘要翻译 | 已校验的摘要文本与哈希、源语言和目标语言 | 绑定到该哈希的译文。新增参考语言绝不需要重新生成摘要。 |
| 句子翻译 | 目标句子与锚点、源语言和目标语言、可选的独立上下文 | 目标句子的译文及其锚点。 |
| 单词增强 | 句子与词元对齐信息、筛选后的辞典释义候选、有界上下文 | 候选释义 ID、用法区间及简短且有依据的语境注释。 |
| 语法识别 | 句子与词元对齐信息、语法构式候选与局部依据 | 零个或多个候选 ID、每次出现的一个或多个区间，以及简短的语境讲解。 |

系统接受带版本的结构化记录，或包含相同语义字段的增量解析记录。解码器可输出指向所提供句子切片的有界词元引用，由引擎解析为领域模式的字节区间并拒绝越界引用。标签、分类和来源引用均由引擎根据已检索记录解析。不完整或无效的组件不会成为就绪结果。已校验的摘要可独立于后续译文先行发布。提示词与输出格式变体需通过夹具测试选型，覆盖无依据区间、缺失依据与格式异常等情形。[llama.cpp 语法文档](https://github.com/ggml-org/llama.cpp/blob/master/grammars/README.md)

### 5.1 草案语境卡片绑定

`contextualSentenceCards` 接受 `{selection, reference, sentence, lookahead?, schedule?, prepare?, retry?}`。`selection` 标识短文修订版本或已确认片段，`sentence` 为选区内从零开始的句子索引，`lookahead` 允许 0 或 1 句后续预取且限定在已确认范围内。请求默认为只读。`schedule: true` 为当前句赋予前台优先级并保留一个可替换的下一句任务。`prepare: true` 显式请求对单个选中句执行前台分析，要求 `lookahead` 为 0，且在抑制自动任务的清理策略下依然允许执行。学习者重试时需同时发送 `retry: true` 以重跑失败结果。显式请求之后的待处理状态轮询可保留 `prepare: true` 以维持该请求的优先级与执行资格。

待处理的语境结果行会暴露句子分析游标。学习页将刷新后的结果行应用到同一句子与参考语言，并就地更新现有的语法或释义面板。标准学习模式会在可用语法旁显示准备状态。语法回顾与单词详情页初始读取选中句，并可在结果行待处理时等待更新；它们的“生成本句分析”和“重试本句分析”操作沿用相同的修订版本、句子和参考语言。请求运行期间，基础语法讲解与辞典释义始终可用。

对于带有还原展望词干的韩语能力或不能构式，学习页、语境卡片与回顾均将索引动词行解析到原始单元并保持其输入计划。语境缓存会记录这些请求的精确有序候选列表，确保重新打开句子时旧的数字候选 ID 不会指向不同的发布方释义；不受影响的请求仍可命中既有缓存条目。

语言包来源为 `editorial` 且带有本地化讲解的编辑语法点可携带其既有形式与精确区间作为语境候选，基础行保留其编辑来源与讲解，而 `constructionId` 和 `evidence` 对编辑语法点仍为可选。加入这些候选会改变受影响句子的有序语境输入及其缓存身份，其余句子的缓存键保持不变。

从学习页进入“查看单词”时，可携带当前展示出现位置的精确 `selected` 释义及其原始辞典元数据。当选区、句子与参考语言一致时，客户端在从学习页的调度请求过渡到单词详情页的只读请求过程中会保留就绪的语境叠加层。单词操作则依据所查看的辞典来源与词条解析其已保存记录。

`reviewGrammarNotes({selection, reference, sentences})` 按 1 至 24 个不重复且升序排列的选区内句子序号分批读取已就绪的语境语法笔记，以稀疏行 `{index, notes: [{point, note}]}` 返回在该参考语言下拥有已校验笔记的句子。引擎使用与选中句相同的缓存身份与校验逻辑，且列表读取不将任何推理入队。前端按句子与语法点合并这些笔记，同时将生成或重试操作绑定在当前选中的出现位置上。读取失败的句子仍可再次读取，且保留已就绪笔记。发生瞬态传输错误时，只要同一回顾选区与参考语言仍然活跃，前端会按当前筛选条件重试一次。未选择参考语言时，回顾页展示不含语境笔记的基础语法。

释义、语法标注或已保存条目快照上的可选 `levelAssignments` 数组携带 `scheme`、`status`、`source`、`sourceName`、`edition`、`revision`、`entryId`、`levelId`、本地化 `label`、可选本地化 `unit` 以及 `locator`。学习与语境响应均直接投影来源数据，模型输出不得提供或替换这些分级归属。

ECDICT 考试分级归属使用 `scheme: "exam"`、`status: "estimated"`、`source: "ecdict"`，并以原始标签码作为 `levelId`。同一引用词头行下的所有释义共享相同的归属身份与定位符；`edition` 标识 ECDICT 快照，`revision` 标识考试映射词表版本。

OpenJLPT 词汇分级归属使用 `scheme: "exam"`、`source: "openjlpt"`、`status: "estimated"`，以及 `n1` 至 `n5` 的等级 ID，其定位符由原始分级 CSV 文件名与行号组合而成。匹配的同一拼写与读音在英文 JMdict 与简体中文 Tomoshi 参考辞典中共享同一分级归属。

每条响应行包含本地 `index`、`state`、`grammar` 和 `words`。语法保留 `point`、半开单元 `span`、`form`、`source`、可选 `constructionId` 和原始讲解；目录匹配还携带与学习标注相同的 `evidence`，已发布条目提供 `catalogId`、`revision`、`entryId`、`edition`、`locator` 和可选支撑 `url`。单词行保留 `unit`、`span`、`surface` 及辞典 `senses`。经校验的叠加层可添加最长 96 个字符的语境语法 `note`，或单词的 `selected` 辞典来源与词条；选定单词释义还可附带所请求参考语言中不超过 40 个字符的 `note`，说明该释义在原句中的用法。在 `unavailable`、`pending` 和 `failed` 状态下基础条目依然可用；`ready` 也可表示经校验的空叠加层。缺失的只读结果在调度任务之前返回 `unavailable`。

经校验的来源别名匹配使用与已打开课文相同的语法标注结构和 `point`，其 `span` 按锁定源单元计量，包含该区间内附着的韩语词干与原始空格。

`canGenerate` 标识某句同时具备可用候选且配置了分析提供程序。当清理策略抑制自动分析时，学习视图会为带有该标志的 `unavailable` 结果提供“生成本句分析”操作，仅显式请求当前句并保持该文章的清理策略不变。

提供程序接收单个句子以及数量受限、带版本的候选 ID、精确单元区间与来源片段。解码语法约束每种候选类型的精确 ID 与区间配对及注释长度。第二张卡片必须具有不同的 ID，且当两张均为单词卡片时必须指向不同的出现位置；重叠的目录构式可以同时拥有注释。引擎会校验返回的 ID、区间、唯一性、注释长度和参考语言，并在去除展示空白前检查原始长度。引擎会抑制不完整及不受支持的混合文字注释，同时保留有效的单词释义选择与基础语法讲解。缓存注释同样经过该校验。缓存以规范文章修订版本、绝对句子索引、输入单元、语言包、提供程序、参考语言和提示词依据作为键存储经校验的叠加层。当提示词版本新增单词注释时，在客户端准备当前版本期间，针对同一依据的紧邻上一版本叠加层仍可读。

带有来源标签 `pron.` 且为受支持第一人称或第二人称英文词头的 ECDICT 候选可发布 `selected` 释义，但在新生成结果以及重放已存储叠加层时均省略其 `note` 字段。对包含此类候选的句子，当前提示词仅要求选择释义而不生成注释。在准备当前结果期间，引擎可针对同一依据读取前两个提示词版本的叠加层，且其中其余单词与语法注释仍保持可用。

## 6. 适配器一致性

两端前端均通过从最近一次已确认检查点及其锁定输入计划重放待确认常规按键，来渲染即时的段落光标。每个按键获得确认后即移出重放队列。重打或跳过等输入命令会中断视觉重放，直到引擎确认新游标。发生冲突时，重新打开的检查点会替换基准状态。完成状态、已保存进度与统计数据始终以引擎已确认状态为准。

所有绑定与传输层均须运行同一套测试夹具，验证一致的 Unicode 锚点、乱序卡片投递、缓存加载与重连、两个并发竞争的会话保存、重复变更、输入步骤内恢复，以及在部分文章分析仍待处理时完成练习。仅修改解析器、模型或存储实现的后端升级应使用自身的版本号，并在传输语义保持兼容时维持逻辑契约不变。

## 7. 可选知识回顾、个人记录与清理

协议将图谱查询、个人记录与分析清理声明为相互独立的可选能力，以便在禁用图谱扩展时收藏与笔记依然可用。这些操作使用[领域模式](domain-schema.md#6-language-elements-and-personal-study-records)中定义的稳定 ID 与位置。

草案书库通过 `canReviewAcrossArticles`、`canUsePersonalRecords` 和 `canCleanAnalysis` 描述这些能力。`setCrossArticleReview` 接受 `{enabled}` 并返回已提交的标志。关闭跨文章回顾后，已学语言要素及额外的个人出现记录将返回空结果；携带旧分页版本的请求会收到重置。本篇课文、已保存条目及其锚点、语言包关系以及分析清理仍保持可用。

| 操作 | 请求字段 | 结果 |
| --- | --- | --- |
| `listLanguageGroups` | 作用域（文章修订版本与可选解析，或本地学习书库）、分类筛选条件、分页大小与游标 | 所选作用域内已观测要素的分组与计数，以及索引覆盖状态。 |
| `getLanguageElement` | 学习项 ID、显示语言及可选输入方案 ID | 要素详情、词形、读音与输入表示、可用依据及受限的关系预览。 |
| `listElementOccurrences` | 学习项 ID、文章或书库作用域、分页大小与游标 | 可用的原文出现位置与覆盖状态。 |
| `listElementRelations` | 学习项 ID、作用域、关系筛选条件、分页大小与游标 | 有依据支撑的关系、受支持时的待处理或推断建议，以及续页游标。 |
| `setFavorite` | 学习项 ID、可选来源出现位置、目标收藏状态、预期版本与变更 ID | 保留时的已保存条目 ID，以及当前收藏状态与版本。保存时在同一写操作中物化其持久化快照。 |
| `listSavedItems` | 收藏或笔记筛选条件、分页大小与游标 | 便携式已保存条目快照、收藏状态与笔记摘要。 |
| `saveStudyNote` | 客户端笔记 ID、目标已保存条目或学习项、可选出现位置、笔记正文、预期编辑版本与变更 ID | 已提交笔记与已保存条目引用，或版本冲突结果。 |
| `deleteStudyNote` | 笔记 ID、预期编辑版本与变更 ID | 删除确认；若存在收藏关系则予以保留。 |
| `estimateAnalysisCleanup` | 文章或书库作用域与目标保留层级 | 预计可释放字节数、受影响层级及清理代次。 |
| `trimArticleAnalysis` | 作用域、目标保留层级、预期清理代次与变更 ID | 已提交的清理结果与覆盖状态；用户自有的条目快照、笔记与进度保持不变。 |
| `requestAnalysisRebuild` | 文章修订版本及可选句子或要素作用域，或显式相关项请求 | 本地分析任务或分析游标；来源、语言包或模型不可用时返回不可用状态。 |

`getRelatedGrammarSuggestions` 接受 `{seed, prepare?}`，使用与 `listRelatedExpressions` 相同的种子。显式传入 `prepare: true` 会为锁定来源的出现位置排队或重试本地分析。被动读取返回 `{state, suggestions, cursor?}` 并复用同一分析更新通道。每条建议包含比较类型、目录构式和精确来源出现位置。工作线程仅接受有界输入中的候选 ID，并将提案作为作用域绑定到文章修订版本和模型的可清理分析数据存储。已发布的关系列表则通过独立接口查询。

查询结果区分完整（full）、精简（slim）、部分（partial）与缺失（absent）四种索引覆盖状态。在部分索引上返回空结果仅代表当前可用记录为空。读取操作不会触发大范围推理；学习者可通过显式操作重建已清除的文章或扩展有界的要素邻域。在重试窗口内重复提交已完成的保存或清理变更将返回相同结果；窗口过期后，过期的编辑版本或作用域代次需要先重新加载。复用变更 ID 但修改载荷将被拒绝。当所选作用域变化时，过期分页视图会收到重置。参见[存储与清理语义](storage-and-backup.md#6-optional-knowledge-index-and-durable-saved-items)。

草案 `getPersonalItem` 解析类型为 `word`、`grammar`、`sentence` 或 `saved` 的目标。来源目标携带锁定选区与句子索引；单词目标额外包含单元索引以及可选的来源与词条身份；语法目标额外包含该句中的构式索引；已保存目标携带持久化条目 ID。`editPersonalItem` 接受目标、`expectedVersion` 和 `mutationId`，支持 `setFavorite`、`saveNote` 或 `deleteNote` 动作；保存针对特定句子的笔记时可传入可选 `anchorId`，删除笔记时传入 `noteId`。该编辑返回条目 ID、新版本与收藏状态。`listSavedItems` 接受分类筛选并返回有界分页的持久化快照。`getPersonalSource` 接受同一目标与锚点 ID，存在时返回精确的锁定原文上下文，并在可用时返回保留的原文节选。`speakPersonalSource` 播放可用的单词或句子录音。`listArticleElements` 为单个锁定课文或片段提供分页且有出处依据的条目列表。这些读取仅使用已安装资源与已保存快照，不触发推理。

在打开的笔记编辑器中取消收藏已保存条目时，可随 `setFavorite` 传入 `keepForNote: true`。如果此举移除了对该条目的最后一个持久化引用，编辑响应会额外返回一个 `noteDraftId`。将该 ID 包含在编辑器的已保存目标中，即可继续读取快照及其锚点、保存笔记或恢复收藏状态。该令牌与此次取消收藏返回的条目和版本相匹配，后续任意一次成功编辑都会使其失效。离开编辑器时，使用 `noteDraftId` 调用 `discardPersonalNoteDraft` 释放残留上下文；该丢弃操作是幂等的。

携带 `filter: "word"` 的 `listSavedItems` 会从全部收藏单词快照中返回 `partsOfSpeech` 以及可用时的 `levelOptions`。可选筛选条件 `partOfSpeech` 和 `level: {source, revision, levelId, status}` 在分页前匹配同一快照集合，使用返回游标续页时须复用所有生效筛选条件。省略两个筛选条件时，响应包含未分类的收藏单词。

当原文可解析时，`getPersonalSource` 还会返回对应精确课文或片段修订版本的 `selection`。其上下文使用原文章的句子索引，在锚点前后各最多包含 4 句邻近句子。客户端将返回的 `selection` 传给 `previewArticleOverview`，即可展示经核验的原文而不创建或更改练习会话。原文不可用时，响应省略 `selection`，并在存在时保留节选。

可选字段 `attribution` 包含锚定修订版本的来源 ID、作者以及可用的发布方名称与 URL；即便该修订版本日后无法解析，该信息仍随已保存快照一同保留。锚定的上下文行可返回 `span: [before, match, after]`，三个字符串拼接后还原原句并定位精确观测单元以便高亮强调；`text` 与 `highlighted` 字段也兼容不含区间元数据的客户端和已保存上下文。

辞典单词使用 `{kind: "dictionary", trackId, sense: {source, entry}, surface, origin?}`。所提供的表层词形必须能在该轨道的参考语言中解析到精确的已安装释义。响应返回实时辞典展示、与该释义观测记录一致的条目 ID，以及可选来源选区中经校验的锚点。学习者无需等待出现原文记录即可收藏该精确释义或添加条目级笔记；附着到句子的笔记则需要来自该条目的锚点。已保存目标可重新打开持久化展示快照，并在其轨道的已学来源中查找匹配出现位置。当离线语音能够朗读可用的辞典或已保存单词时，响应会声明 `canSpeakWord`；`speakPersonalWord` 接受这两类目标。已观测单词、辞典单词或已保存单词均可携带供 `listLexicalRelations` 使用的 `lexicalSeed`。

单词目标可包含 `sessionId`，用于读取匹配的当前或已归档练习会话的输入方案，该会话必须属于同一选区与锁定来源输入计划。未提供会话 ID 时，使用该选区当前的输入计划，并在必要时回退到其旧版直输配置。可选字段 `wordOccurrence` 提供精确的 `anchorId`、`planId`、书面 `form`、可选 `reading` 以及可选 `typingHint: {profile, keys}`（最多包含该单词单元的 6 个完整可接受输入）。可选字段 `playableWordForms` 将每个可播放单词的锚点 ID 映射到其锁定书面词形，以便客户端为精确音频片段命名；该字段在执行 `getPersonalItem` 时由已安装来源计算得出。读取不会改变练习状态。快照可保留附带锚点与精简提示的 `wordForm`，以及包含精确辞典释义标签的 `classifications: {source, sourceName?, edition, tags}`；缺少任一字段的旧快照依然可读。

`listArticleElements` 还接受 `scope: "studied"`，每次从所选学习语言的已提交练习记录中分页返回最多 40 个条目。若来源选区已学习则排在最前，其后按最近学习来源排列。每个条目保留各自的修订版本与句子选区。经校验的释义或构式在索引中仅出现一次，重叠片段共享同一原文句子身份。分页时将返回的 `next` 作为下一次请求的 `offset`。

在任一作用域下，未筛选的单词列表均包含缺少兼容释义的已证实词形。这类条目的 `target.sense` 为 `null`，打开后进入与段落回顾相同的锁定词形观测详情。在已学作用域中，此类条目包含 `articleTitle` 以及 `target.selection` 中的修订版本，以便客户端区分不同文章解析下的相同拼写。分组和分级筛选对这类条目同样要求存在匹配依据。跨文章出现位置查询继续使用经校验的释义与构式身份。

对于 `kind: "word"`，可选参数 `wordGroup` 接受 `noun`、`verb`、`adjective`、`verbalNoun`、`demonstrative`、`locationExpression` 或 `placeName`。归属判定基于已安装的释义标签或精确日语释义映射，编辑释义可使用其显式关联的辞典释义。对于 `kind: "grammar"`，可选参数 `expressionsOnly: true` 用于筛选通过已校验来源别名匹配的构式。

单词分页会返回 `wordGroupOptions`，即当前已安装轨道支持的分组 ID 数组；为空数组时仅保留“全部单词”可用。该数组取决于轨道的学习语言与参考语言，并在安装对应映射时包含精确的日语指示词与方位表达释义映射。它在切换作用域、筛选条件、空结果页、分页和重置响应时均保持不变。语法和句子分页省略该字段。

单词与语法分页均接受可选的 `level: {source, revision, levelId, status}` 用于精确分级归属匹配。分页结果中的可选 `levelOptions` 列出已安装目录中该类型与目标语言的所有不重复分级身份，即便当前筛选结果为空也是如此。分组与分级筛选在任一作用域中都会在分页前共同生效。更改筛选条件或作用域会从偏移量 0 开启新分页。省略筛选条件时返回该类型的全部已观测条目。

单词与语法请求接受 `order: "appearance" | "form"`。默认出场顺序在每篇文章内遵循原文位置，在已学课文中沿用既有的文章优先级。词形顺序对日语单词优先按可用辞典读音排序并回退到展示词形，对其他单词与语法按展示词形排序；比较前会规范化兼容字形与大小写，并将日语片假名折叠为平假名，排序键相同时保持出场顺序。筛选、来源选择与去重先于全量结果集排序执行。更改排序方式会重置偏移量。句子请求固定使用出场顺序。

`listPersonalOccurrences` 接受 `{target, offset?}`，返回 `{items, next}`，包含其他已学文章中最多 8 条额外匹配。每条记录包含 `anchor`、指向具体来源的 `target` 及 `matchKind`：已证实构式或唯一匹配的辞典释义标记为 `confirmed`，存在多个兼容辞典释义时标记为 `candidate` 并在客户端标注为待确认释义。将返回的 `target` 与 `anchor.id` 传入 `getPersonalSource` 即可获取精确原文上下文。出现位置发现不会影响既有的收藏与笔记。

`listPersonalOccurrences` 与 `listArticleElements` 会将 `coverage` 报告为 `full`、`slim`、`partial` 或 `absent`。部分恢复的已学作用域仅返回可用选区的链接。执行清除后，首次针对单词或语法请求“本篇课文”会从锁定来源恢复该类型与选区的索引；对已被清除且不可用的列表继续翻页则不会触发恢复。包含句子的显式 `requestAnalysisRebuild` 也会为所选段落及请求的参考语言恢复单词与语法索引。浏览收藏页会保持已清除作用域处于不可用状态，同时确保所有显式保存的锚点仍可访问。

两项结果还携带 `omittedSources`，统计查询中缺失的已清除选区数量；没有符合条件的已学来源时该值为 0。翻页时须将返回的 `pageVersion` 随下一个偏移量一并传入，该版本覆盖查询条件、有序来源及其覆盖状态。版本变化时返回 `reset: true` 与空页，客户端应丢弃已展示页面并从偏移量 0 重新请求；在此次刷新中向 `listArticleElements` 发送 `restore: false` 可保持已清除结果不可用，直到学习者显式打开或恢复该选区。

`listRelatedExpressions` 接受针对已观测或已保存语法项的 `{kind: "personal", target}`，以及针对目录构式的 `{kind: "construction", entryId, trackId, origin?}`。它返回本地化构式卡片及最多 8 条直接精选关联。后续跳转可使用响应中的 `construction.entryId` 作为下一个种子。内置条目保留原有 ID，来自已安装目录的条目使用 `catalogId:entryId`。每条关联携带关系类型、本地化说明，以及包含目录身份、修订版本、边 ID 及可选来源 URL 与定位符的出处依据。仅当两端节点在当前轨道均可用时引擎才纳入该关联。可选的 `occurrence` 包含来自精确原始修订版本的特定来源目标与锚点。同拼写的编辑卡片保留各自独立的身份。该查询仅读取只读目录与学习数据。

`listLexicalRelations` 针对精确辞典释义接受 `{trackId, sense: {source, entry}, surface?}`，返回 `{trackId, referenceLanguage, sense, links}`，包含最多 8 条直接有出处依据的关联行。`alternateForm` 与 `inflection` 携带 `form` 和可选 `reading`；释义关联携带 `relatedSense`，包含其来源、词条 ID、词头、读音以及当前参考语言下的释义。关联类型包括 `nearSynonym`、`antonym`、`demonstrativeContrast`、`crossReference`、`honorificForm`、`lowerRegisterForm`、`shortenedForm`、`fullForm`、`smallSoundVariant`、`largeSoundVariant`、`softSoundVariant` 和 `strongSoundVariant`。

`en-zh-CN` 轨道中的 ECDICT 种子使用查词返回的原始 `headword:ordinal` 词条。语言包修订版本 20 返回兼容的 `inflection` 屈折词形，并附带 `edition`、`entry`、`field` 和 `locator` 出处依据。可选的种子表层词形按不区分大小写匹配。不含 ECDICT 词形数据的语言包返回空列表。

对于能解析到已安装释义的 ECDICT 种子，响应还可携带最多 4 条包含 `phones` 与 `evidence` 的 `pronunciations`。每条 CMUdict 记录提供带重音数字的原始 ARPAbet 音素，并引用其版本、来源词条与从 1 开始的辞典行号。这些发音归属于解析后的拼写，该拼写下的所有释义共享相同的发音变体。

语言包修订版本 25 为精确 ECDICT 种子或释义未解析的英文单词观测新增了可选的 `englishDefinitions`。未解析种子传入 `source: "unresolved"`、空 `entry` 和已证实的 `surface`。该数组最多包含 8 条记录，每条具有 `source: "wordnet"`、已发布的 `entry` 键、`headword`、`reading`、`gloss`、`partOfSpeech` 和 `evidence`，属于该拼写的英文查词结果（适用时包含已发布的词形变化例外）。使用其词头作为 `surface`，即可通过既有的 `{kind: "dictionary", trackId, sense, surface}` 目标打开词条。WordNet 种子复用同一已安装的 `en-zh-CN` 轨道，并将响应的 `referenceLanguage` 设为 `en`；其 `synonym`、`antonym` 和 `derivation` 关联携带精确的 `relatedSense` 目标，并引用同义词集成员或词法指针。[WordNet 释义索引格式](https://wordnet.princeton.edu/documentation/senseidx5wn)

每条关联行包含 `evidence: {source, edition, entry, field, locator, url?}`。JMdict 使用释义 `xref` 或 `ant` 字段中从 1 开始的位置序号，并在存在时返回该处引用的读音；KRDict 使用 `SenseRelation` 中从 1 开始的位置序号。传入的 `surface` 必须符合种子释义，且不会重复出现在返回词形中。每条边的精确目标与请求的书面词形都必须在当前活跃辞典中可解析。新增的辞典边利用既有精选关联之后的剩余配额，并在拼写或屈折词形可用时为其保留最多 2 个位置。旧版辞典保留其受支持的关联；不含关系数据的辞典返回空列表。

日语 `demonstrativeContrast` 关联行连接同一 Irodori 指示词对比家族中的另外两个已安装释义，在所选参考语言中返回 `relatedSense` 并附带指向具体页面的 `evidence.url`。内置映射兼容 JMdict 与 Tomoshi 词条，即使所用辞典版本本身不包含关系表也能生效。

草案 Tauri `estimateAnalysisCleanup` 接受 `{articleId?, tier}`（其中 `tier` 为 `slim` 或 `clear`），返回 `{generation, bytes}`；省略文章 ID 时覆盖当前书库与全部已缓存文章 ID。将同一作用域、`expectedGeneration` 与 `mutationId` 传给 `trimArticleAnalysis`，返回清理代次及从可清理载荷中移除的字节数。`listAnalysisRebuildTargets({articleId})` 解析锁定的短文及已确认片段。当本地引擎具备分析或句子翻译提供程序时，`library.canRebuildAnalysis` 为真。`requestAnalysisRebuild` 接受 `selection`、`references` 与可选的 `includeSentences`，返回 `taskId`、任务状态和当前摘要；省略 `includeSentences` 时仅请求概览及其译文。

当 `includeSentences: true` 时，引擎还会为精确锁定范围内的每种请求参考语言准备句子译文及符合条件的语境单词与语法叠加层，返回 `overviewState` 以及 `sentenceProgress: {prepared, processed, total}`。`prepared` 表示所有适用结果均已就绪的句子数，`processed` 包含存在不可用或失败结果的句子数。未选择参考语言时句子总数为 0，但概览仍正常运行。终态 `partial` 表示部分结果可用、其余请求结果不可用或失败。

`getAnalysisRebuild({taskId})` 读取并推进同一重建请求，每次推进检查有界数量的单元并最多调度 1 个待处理句子单元。`cancelAnalysisRebuild({taskId})` 结束任务并保留已提交结果。每次写入均受请求归属者与清理代次保护，包括被清理或备份恢复中断的任务。常规学习与回顾页直接读取这些相同的已提交句子缓存键。

## 8. 存储清单

草案 `getStorageOverview` 返回一份一致的快照，包含 `generation`、`totalBytes`、`categories` 和 `entries`。`categories` 将 6 个存储清单分类标识符映射到整数字节数。每个条目包含 `id`、`category`、`sizeBytes`、`sizeBasis`，以及文章或资源标题或本地化 `labelKey`。可选的 `children` 将条目细分为记录组或所属资源文件。当学习记录依赖已导入文章解析与输入计划子项所估算 `sizeBytes` 中的一部分时，对应子项会报告 `protectedBytes`，这些字节已包含在子项与父项总计中。草案在概览响应中返回全部条目行。

可选数组 `recommendedPacks` 携带内置发布目录中的 `packId`、`revision`、`language`、`descriptionKey`、`archiveBytes` 和 `archiveSha256`。若某个推荐资源包已安装不低于目录修订版本的版本，则将其省略。推荐归档不计入本地字节总计和清单分页。已安装的目录资源包在其清单条目上包含 `packLanguage` 以便展示本地化名称。资源卡片会将其 `packId` 作为 `expectedPackId` 传给原生文件选择器，预览则独立测量并校验所选文件。

语言包条目的 `release.contents` 按展示顺序列出其清单中不重复的面向用户的载荷类型，可识别的值包括 `dictionary`、`curriculum`、`works`、`grammar`、`classification`、`translations`、`morphology` 和 `voice`。旧版引擎省略该字段时，客户端可省略“资料内容”一行。当 `running` 与 `selected` 同时适用时应一并展示，并在详情与卸载确认中使用 `installedBytes` 表示完整发布版本的大小。

`compactionPending` 表示学习数据库拥有足够可供空闲回收的空闲空间，或其预写日志（WAL）正在等待截断。该标志为真时，存储视图可继续刷新。读取存储清单不会阻碍空闲计时器，当实测条目大小发生变化时，清单代次随之递增。

桌面端宿主命令 `choose_resource_file` 负责筛选受支持的资源归档，接受文案标签以及从“导入更新”入口打开时传入的可选 `expectedPackId`，返回暂存的资源预览，取消时返回 null。响应携带令牌、文件名、资源包身份、源文件字节数、预计安装后字节数及源文件移除能力。`commitResourceImport` 接受该令牌与可选的 `deleteOriginal`，返回实测已安装大小、源文件处理结果及是否需要重启。`cancelResourceImport` 释放读取句柄。当所选本地文件符合移至废纸篓或回收站的条件时，Linux、macOS 和 Windows 宿主会将 `canDeleteOriginal` 报告为真。可选清理在已校验安装发布并落盘同步后执行；宿主在请求移动前会校验同一常规文件仍位于所选路径，Windows 上的 Shell 回调还会校验所选文件 ID 并要求启用回收站操作标志。结果状态含义为：`trashed` 表示宿主确认已移至废纸篓或回收站，`retained` 表示清理被拒绝或失败且源文件已保留，`notRequested` 表示未请求清理，`unconfirmed` 表示无法确定处理结果。

Android 使用系统文档选择器，并在将所选文件复制到应用私有缓存前校验文件名；iOS 与 iPadOS 注册语言包文件类型并执行“文件”协调读取。两端均向前端传递相同的预览令牌与显示文件名。移动端选择器接受 `.typopack` 归档，并在链接了翻译或神经语音运行时提供 `.tar` 归档选项。当本地文档提供程序授予写入与删除权限且宿主能绑定原始文件身份时，符合条件的 Android 文档返回 `canDeleteOriginal: true` 和 `originalRemoval: "delete"`；安装完成后，宿主重新校验文件身份，并在提供程序确认永久删除后报告 `deleted`。符合条件的 iOS 与 iPadOS 资源导入则提供移至废纸篓选项。[Android 文档选择](https://developer.android.com/training/data-storage/shared/documents-files#open-file) · [Apple 文档类型声明](https://developer.apple.com/documentation/uniformtypeidentifiers/defining-file-and-data-types-for-your-app)

Linux x86-64、Windows 和 macOS 选择器接受适用于当前运行平台与架构的本地 Typologue 推理组件 `.tar` 文件。从模型详情页打开选择器时传入 `expectedKind: "languageModel"`。模型预览在共享传输字段基础上新增 `kind: "languageModel"`、`title` 及经校验的归档 `fingerprint`；模型导入结果包含受管 `releaseId` 以及相同的实测大小、源文件结果和重启标志。`getStorageOverview` 通过 `modelRelease` 字段暴露受管推理组件，包含 `selected`、`running` 和 `restartRequired` 标志，其中重启标志会考虑显式运行时覆盖。`selectInferenceRelease`、`deactivateInferenceRelease` 和 `removeInferenceRelease` 均接受 `{releaseId, fingerprint}`；选用与停用在下次启动时生效，移除要求该版本未被选中且无进程租约。`library.canImportModels` 声明原生模型操作能力。浏览器宿主允许查看模型清单，但将变更操作限制在其支持的学习操作范围内。[推理组件格式](storage-and-backup.md#31-published-pack-and-local-installation-formats)

`getStorageOverview` 中的语言包条目携带发布版本身份、语言、已安装字节数、来源、清单指纹、当前运行与下次启动标志，以及可用操作。`selectResourceRelease` 接受 `{releaseId, fingerprint}`，校验并记录启动选择后返回 `{restartRequired}`。内置语言包的条目 ID 为 `bundled`，受管发布版本为 `installed:<pack-id>@<revision>`。`removeResourceRelease` 接受相同字段并返回 `{removed, storageReclaimed, blocked?}`；移除受阻时报告 `changed`、`selected`、`running` 或 `pinned`。`activate_imported_resource` 在桌面端按已记录的启动选择重启宿主；在移动端则针对现有配置文件打开所选语言包，就绪后替换正在运行的引擎并重载应用界面。

| 操作 | 请求字段 | 结果 |
| --- | --- | --- |
| `getStorageOverview` | 无 | 本地存储清单代次、总存储字节数、分类字节数及统计依据。 |
| `listStorageEntries` | `{generation, category?, parentId?, pageSize?, cursor?}` | `{generation, entries, refresh, nextCursor?}`。文章条目按记录组暴露字节数。 |

概览与条目行共享同一存储清单代次。`listStorageEntries` 遵循概览顺序，默认返回根级条目，传入 `parentId` 时返回其直接子项，可选 `category` 用于筛选所选行。`pageSize` 默认为 50，接受 1 至 100。携带相同作用域与代次将 `nextCursor` 作为 `cursor` 传入即可从上一条返回记录之后继续分页。代次过期时返回 `refresh: true`、当前代次和空 `entries` 数组，客户端需重新获取概览后再重新分页。两项存储操作均不影响空闲压缩触发资格。浏览器宿主暴露相同分页用于只读查看，并禁用原生发布版本操作。

已发布文件长度与导入估算值应与已安装清单大小字段保持分离。使用 `estimateAnalysisCleanup` 配合既有清理代次可预览单篇文章或整个缓存的可释放字节数。每次已提交的存储变更完成后应刷新清单。[存储统计口径](storage-and-backup.md#7-storage-inventory-and-size-accounting)

草案条目通过 `details.kind` 描述资源类型：`languageModel` 列出实测权重、推理程序与检测到的文件来源；`translation` 报告 `sharedBytes`、所属 `modelEntry` 及按源语言分组的可用 `directions`，且附加 `sizeBytes` 为 0；`recordings` 列出所属 `releaseEntry` 及其指纹、录音片段数量及各语言的试听可用性。`previewResourceRecording` 接受发布版本 ID、当前指纹和语言，返回一段经校验句子录音的 WAV 数据 URL。

语言模型归档使用 `expectedKind: "languageModel"`，发布版本 ID 形如 `model:<fingerprint>`，其预览包含 `includesExecutable` 字段：桌面端推理组件返回 `true` 并展示运行程序提示，Android、iOS 与 iPadOS 的纯模型归档返回 `false`。原生客户端依据 `library.canImportModels` 启用导入。在移动端，`activate_imported_resource` 就地应用所选模型并重载界面。

链接了翻译运行时的 Linux、macOS、Windows 及移动端构建接受 `expectedKind: "translationModel"` 的独立翻译 `.tar` 归档。从已安装翻译版本发起更新时还会附带该版本的方向 `expectedDirection`（如 `ja-en`），校验会拒绝不同的模型家族或翻译方向。预览与回执在共享模型传输字段之外返回 `kind: "translationModel"`、`direction`、`title` 和 `runnerConfigured`。回执将该发布版本标识为 `translation:<fingerprint>`，既有发布版本操作均接受该 ID 与指纹。每个翻译方向拥有独立的启动选择。在 Android、iOS 与 iPadOS 上，`activate_imported_resource` 就地重载所选翻译版本和学习界面。原生客户端依据 `library.canImportTranslationModels` 启用操作。回环宿主支持查看但禁用原生传输与发布版本变更。

对于受管多语种 OPUS-MT 模型，`config.json` 可提供固定源标签（例如 `>>cmn_Hans<<`）。内置运行时从发布版本读取该标签，因此切换参考语言时会选用对应发布版本并使用其专属标签。该标签通过配置文件参与模型指纹计算。[翻译归档格式](storage-and-backup.md#31-published-pack-and-local-installation-formats)

`getStorageOverview` 以 `translationModel` 分类、实测载荷字节数、`modelRelease` 以及 `details: {kind: "dedicatedTranslation", runtime, directions, direction, runnerConfigured}` 描述已安装的翻译版本，其中 `directions` 映射按源语言对目标语言标签分组。已配置的解包伴随目录使用 ID `dedicated-translation` 并列出运行中的解包翻译方向。两端客户端均可在资源与存储管理页查看详情。

当引擎发现可用的原生语音提供程序时，`system-speech` 条目归类为 `voicePack`，`sizeBytes` 为 0，并带有 `details: {kind: "systemSpeech", provider, languages}`，其中 `languages` 列出具备可播放本地语音的语言标签。`previewSystemVoice({language})` 使用与 `speak` 相同的有界提供程序返回该语言内置示例句的 WAV 数据 URL。宿主负责管理提供程序生命周期。

Windows 与 macOS 在首次使用时读取已安装语音列表，并在引擎生命周期内保持各语言选定的语音；操作系统安装新语音后重新打开应用即可刷新列表。系统语音合成通过短生命周期本地工作进程写入有界 PCM WAV 数据。传输格式与提供程序选择在两端前端与回环宿主上完全一致。

Android 外壳暴露相同的引擎操作。其原生宿主使用已安装且标记为离线的 Android TextToSpeech 语音，合成至私有临时文件并返回有界 WAV 数据，在应用停止或请求超时时取消合成。应用的语音详情页列出已安装引擎报告的可用语言。

iOS 与 iPadOS 宿主使用 `AVSpeechSynthesizer` 及已安装的英语、日语和韩语 Apple 语音，将音频缓冲区采集为 16 位单声道 PCM，并通过同一播放响应返回有界 WAV。宿主同时仅允许一个活跃合成任务，并在退至后台或超时时取消。[Apple 语音合成](https://developer.apple.com/documentation/avfoundation/speech-synthesis)

在链接了语音运行时的 Linux、macOS、Windows 及移动端构建上，受管神经语音版本使用导入类型 `speechModel`，在传输结果中携带 `language`，并在存储清单中作为 `voicePack` 条目提供 `details: {kind: "neuralSpeech", provider, language, runnerConfigured}`。资源选择器的更新请求附带 `expectedLanguage`。原生客户端依据 `library.canImportSpeechModels` 启用导入。在 Android、iOS 与 iPadOS 上，`activate_imported_resource` 就地重载所选语音与学习界面。链接的运行时串行化合成请求并限制发往前端的 PCM 大小。`previewNeuralVoice({releaseId, fingerprint, language})` 直接使用当前正在查看的精确已校验版本合成内置示例句，不受当前启动选择影响。学习朗读优先使用可用录音，其次使用当前学习语言运行中的神经语音版本，最后回退到系统语音。系统语音试听则继续直接面向系统提供程序。

日语神经语音试听与安装校验均使用与学习页相同的锁定读音 `わがはいわねこである。`。若神经语音生成的 WAV 格式合法但 PCM 为恒定值，则在导入校验或精确版本试听中判定失败；在学习页遇到此失败时可回退至可用系统语音。

韩语 VITS 归档可将经校验的 eSpeak NG 数据作为发布版本的一部分随包提供。导入暂存与提交使用与词典驱动语音相同的内容指纹和大小统计规则。包含 eSpeak 的移动端构建每次合成时均从精确暂存或已安装版本中加载该数据；仅包含词典运行时的构建会在暂存安装前对该前端返回 `resource_incompatible`。[语音归档格式](storage-and-backup.md#31-published-pack-and-local-installation-formats)

## 7. 远程大模型配置、订阅认证与按任务路由操作

所有远程大模型提供程序操作均位于共享的 `EngineBridge` 之后，绝不将已存储的原始密钥回传给 UI：

| 操作 | 载荷 | 结果 |
| --- | --- | --- |
| `listRemoteProviderProfiles` | `{}` | `RemoteProviderProfile[]`（脱敏密钥；包含 `credentialStatus` 与 `credentialHint`） |
| `saveRemoteProviderProfile` | `{ profile: RemoteProviderProfileInput, apiKey?: string }` | `RemoteProviderProfile`（编辑时省略 `apiKey` 将保留现有密钥；非回环 `http://` 将被拒绝并返回 `invalid_request`） |
| `deleteRemoteProviderProfile` | `{ profileId: string }` | `{ deleted: boolean, clearedRoutes: string[] }` |
| `testRemoteProviderProfile` | `{ profileId: string, model?: string }` | `{ ok: boolean, latencyMs: number, structuredOutputVerified: boolean, modelUsed: string, error?: string }` |
| `fetchRemoteProviderModels` | `{ profileId: string }` | `{ models: string[] }` |
| `startProviderSubscriptionAuth` | `{ profileId: string }` | `{ authSessionId: string, mode: "pkce_loopback" \| "device_code", authorizeUrl: string, userCode?: string, expiresAt: number }` |
| `pollProviderSubscriptionAuth` | `{ authSessionId: string }` | `{ status: "pending" \| "completed" \| "expired" \| "failed", profile?: RemoteProviderProfile, error?: string }` |
| `signOutProviderSubscription` | `{ profileId: string }` | `RemoteProviderProfile` |
| `getTaskModelRoutes` | `{}` | `TaskModelRoutingConfig`（`fallbackToLocal` 及全部 5 个场景路由） |
| `saveTaskModelRoutes` | `TaskModelRoutingConfig` | `TaskModelRoutingConfig` |
| `resolveWordSpelling` | `{ language: string, surface: string, contextSentence?: string, readingHint?: string, referenceLanguage?: string }` | `{ reading: string \| null, romaji: string \| null, pronunciation: string \| null, keys: string[], gloss: string \| null, source: "local" \| "remote" \| "cache" }` |

由 `testRemoteProviderProfile`、`sentenceTranslations`、`overviewAnalysis`、`contextualSentenceCards`、`importArticle`（当 `segmentationTokenization` 路由至远程配置时）以及 `resolveWordSpelling` 执行的每一次远程请求，都必须按照 [13. 远程大模型提供程序与结构化输出](../subsystems/remote-llm-and-routing.md) 的规定附带提供程序原生的语法约束 JSON 模式框架及已配置的 `reasoningControl` 参数。
