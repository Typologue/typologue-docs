# 前后端通信协议

`EngineBridge` 是前端界面（Web 或 Flutter）与本地 Rust `typologue` 核心引擎之间的统一类型化 JSON 通信协议。无论前端运行在五平台原生 Tauri v2 窗口内，还是通过桌面端本地 `127.0.0.1` 服务运行在 Chrome / Firefox 浏览器中，所有操作的名称、`camelCase` 字段结构与错误码语义完全一致。

## 消息信封、双传输通道与错误处理

- 请求与响应格式：调用统一发送 `{ "operation": "<操作名>", "payload": { ... } }`（无参只读操作如 `library` 可省略 `payload`），使用不透明字符串 ID（客户端会话与变更 ID 为 `1..128` 位 ASCII 字符）、BCP 47 语言标签、UTC 毫秒时间戳以及从 0 起算的左闭右开 UTF-8 字节区间。响应返回业务 `result`，或返回结构化错误 `{ "code": "<错误码>", "retryable": <布尔值>, "detail": ... }`（稳定错误码涵盖 `not_found`、`invalid_request`、`version_conflict`、`revision_changed`、`public_access_denied`、`article_access_required`、`article_offline_copy_removed`、`article_copy_retained`、`resource_unavailable`、`resource_incompatible`、`unsupported_version`、`busy` 与 `cancelled`）。协议在主版本 `1` 内通过带安全默认值的可选字段保持向前兼容。
- 原生进程内 IPC 与桌面浏览器回环服务：
  - 在桌面与移动端原生窗口中，前端调用 `window.__TAURI__.core.invoke("engine", { request })` 派发至 Rust 后台工作线程池，确保 SQLite 读写与本地推理绝不阻塞画面渲染；同时配齐 6 个宿主原生命令负责系统文件对话框、移动端原地重载与外接实体键盘协同：`choose_resource_file`、`activate_imported_resource`、`choose_study_backup`、`save_study_export`、`set_study_keyboard_capture`（Android）与 `has_study_hardware_keyboard`（iOS / iPadOS）。
  - 在桌面端浏览器模式（`--browser`）中，`typologue-daemon --pack PATH --data-dir PATH` 通过标准输入输出读写按行分隔的 JSON（`NDJSON`，信封 `version: 1`，单行上限 `96 MiB` 以容纳 Base64 编码的 `64 MiB` `.zip` 备份包，桌面单次活跃推理限时 `60 s`），由监听 `127.0.0.1` 的 `browser-server.mjs` 桥接转发。一次性随机启动令牌在首屏加载时立即从 URL 移入标签页 `sessionStorage`，每次 HTTP RPC 与掩码 WebSocket 推送均强制校验回环 `Host`、`Origin` 与 `X-Typologue-Token`。浏览器模式支持完整的学习、解读、备份导出恢复与存储明细查看，仅禁用依赖宿主原生窗口的资源文件选择器与版本切换命令。

```json
{"version":1,"id":"req-1","request":{"operation":"library"}}
```

## 按功能划分的完整操作集

### 1. 书库、公开订阅源与文章导入

| 操作名称 | 用途与核心行为 |
| --- | --- |
| `library` | 返回协议与构建元信息、当前激活语言包（未导入时为 `typologue-empty`）、运行能力标志集（`canImportUrl`、`canImportModels`、`canImportTranslationModels`、`canImportSpeechModels`、`canManagePracticeSessions`、`canPausePracticeSessions`、`canReviewArchivedPractice`、`canPreparePassageAnalysis`、`canRebuildAnalysis`、`canChooseStudyBackup`、`canSaveStudyExport`、`canReviewAcrossArticles`、`canUsePersonalRecords`、`canCleanAnalysis`）、学习语向、短课列表（含 `nextLessonId` 与 `sourceUrls`）、当前与历史公版长文、`resumablePortions`、`completedPortions`、`removedArticleCopies`、近 7 日 `recentPractice`、`completionDates`、`studyPreferences`、`dailyStudyTargets` 以及待确认的 `restoredPreferences`。 |
| `listFeeds`、`saveFeed`、`refreshFeeds`、`listFeedArticles` | 读取和编辑公开 RSS、Atom（支持嵌套 `xml:base` 解析）与 `wikipedia_category` 资讯源；每次最多并发刷新 4 个启用 HTTPS 源并拦截内网/NAT64 地址，在断网或 HTTP `401`/`403` 时完整保留每源最多 80 条的既有标题快照。 |
| `listDiscoverDetails`、`discoverPreview`、`speakDiscoverSummary` | 只读获取开头原句（`<= 1,024` UTF-8 字节）、字词句计数、个人速率预计用时、编校摘要及摘要 WAV 试听音频，不创建练习会话亦不触发后台解读任务。 |
| `importArticle`、`loadArticle` | 幂等导入或按 `edit: {articleId, expectedRevision}` 编辑粘贴文本 `text`、`.txt`/`.md` 本地 `file`、`epub` 章节（保留导航章节标题、出版作者与 `sourceRuby`）、订阅条目 `feed` 或清洗后的公开网页 `url`，返回 `{articleId, revision, selection}`（遇到受限或条款确认页时返回 `public_access_denied` / `article_access_required`）。 |
| `offlineArticleCopyStatus`、`listRemovedArticleCopies`、`removeOfflineArticleCopy`、`recoverOfflineArticleCopy` | 检查已保存公开网页是否无会话/选段/收藏笔记依赖，安全移除本地正文（有依赖时返回 `article_copy_retained`），按原始 `importOrder` 列出已移除条目，并在重新下载时比对正文规范化哈希恢复原修订版或追加新修订版。 |

### 2. 打字会话、长文选段、偏好设置与错词重练

| 操作名称 | 用途与核心行为 |
| --- | --- |
| `previewArticleOverview` | 在点击`开始练习`前只读加载短课或已确认选段的正文、当前断点与 `overviewSpeech` 朗读可用性。 |
| `getArticleProgress`、`workPreview`、`previewStudyPortion`、`reviseStudyPortion`、`requestStudyBoundaryRecommendation`、`releaseStudyBoundaryRecommendation`、`beginWorkPortion` | 读取归并后的 `typed`/`skipped`/`automatic`/`unknown` 句子覆盖状态；计算整句对齐的确定性选段提案（内存保留最近 `128` 个提案、按 36 句滑动窗口加载并附带 `rangeToken` 进度快照校验）；请求或释放最多 6 候选的本地模型停顿推荐；锁定用户确认的 `[start, end)` 区间。 |
| `estimateStudyTime`、`setDailyStudyTarget`、`migrateDailyStudyTargets`、`getStudyPreferences`、`updateStudyPreferences`、`migrateStudyPreferences` | 免大模型即时计算 `{minMinutes, maxMinutes, personalized}` 耗时区间；保存分语种每日目标（`1..10,000` 字或词及 `preferOverTarget`）；带版本号增量更新全局设置、自定义快捷键、参考语言优先表与分语种学习配置（并发冲突返回 `version_conflict`）。 |
| `open`、`configurePractice`、`beginPractice`、`resumePractice`、`listPracticeSessions`、`listPracticeAttempts` | 打开、配置（`direct` 直输或 `japaneseIme`、`lenient`、`autoSkipPunctuation`）、命名启动、按 `sessionId` 恢复或分页列出进行中、已暂停及历史归档（`current: false`）会话；开启日语宽容直输时随 `planId` 一并下发 `romajiRules`。 |
| `savePracticeProgress`、`input`、`retrySentence`、`skipWord`、`restart` | 在比较并交换（`expectedVersion`）与幂等 `mutationId` 保护下，单事务提交句内 `1..32` 个已完成词单元（记录 `variant`、宽容拼法 `spelling`、输入法边界 `imeOffsets` 与 `mistakes`）、当前词 `tailMistakes`、专注耗时 `elapsedMs` 及状态切换 `requestedStatus`（`inProgress` 或 `paused`），返回 `{checkpoint, rejected, status, metrics}`（`restart` 或 `replace` 时在同一事务内归档旧尝试并分配新 `sessionId`）。 |
| `generateMistakeDrill`、`checkMistakeWord`、`getMistakeSource`、`getPassageContext` | 为当前学习语言或指定选段抽取最多 24 个错词（每词附最多 5 处去重原句出处），按原版本输入配置与宽容罗马音规则判分而不改动正文断点，并拉取前后 $\pm 4$–$5$ 句带精确 `[prefix, selected, suffix]` 高亮跨度与说话人姓名的原句上下文。 |

### 3. 离线查词、语音朗读、回顾、语言要素与个人记录

| 操作名称 | 用途与核心行为 |
| --- | --- |
| `lookup`、`lookupKanji`、`examples` | `< 5 ms` 索引化词义与词形还原检索（返回涵盖 `partOfSpeech`、`entity`、`lexical`、`publisherGrade` 与 `levelAssignments` 的多维分级）、日语词内各汉字 KANJIDIC2 笔画音训查询，以及已安装语言包中最多 4 条带贡献者署名的 Tatoeba 双语例句检索。 |
| `speak`、`speakOverview`、`speakPersonalSource`、`speakPersonalWord` | 按“随包原声录音 -> `Sherpa-ONNX` 神经语音 -> 系统离线语音”优先级（支持日语 `speechReading` 口语长音及主题助词 `wa` 读法）返回单词、句子、整段课文（或有序 `sentenceClips`）、经 `speechDigest` 校验的生成摘要以及收藏/词典词条的音频数据 URL。 |
| `reviewVocabulary`、`reviewGrammarNotes`、`setReviewUnfamiliar` | 按词典义项（或未消歧词形+读音）归并全文词汇，按 `1..24` 句批次拉取已就绪语境语法说明，并幂等更新学习者的生词标记。 |
| `listArticleElements`、`listPersonalOccurrences`、`listRelatedExpressions`、`getRelatedGrammarSuggestions`、`listLexicalRelations`、`setCrossArticleReview` | 在`本篇`或`已学课文`范围内按每页最多 40 条检索词汇与语法（支持 `wordGroup`、`expressionsOnly`、`level` 及 `appearance`/`form` 排序，返回索引 `coverage` 与 `omittedSources`）；查询最多 8 处跨篇出现位置（区分 `confirmed` 与 `candidate`）、目录语法关联、按需本地模型相近句型对比以及词典/WordNet/CMUdict 词汇关系；开关跨课文复习索引。 |
| `getPersonalItem`、`listSavedItems`、`editPersonalItem`、`discardPersonalNoteDraft`、`getPersonalSource` | 读取和编辑（`setFavorite` 支持传入 `keepForNote` 返回临时 `noteDraftId`、`saveNote`、`deleteNote`）单词（含原文出现词与无原文锚点的纯词典义项 `dictionary`）、语法和句子的持久化快照，支持在分页前按词性与等级筛选收藏单词并打开原句或快照摘录。 |

### 4. 本地与远端异步课文解读

| 操作名称 | 用途与核心行为 |
| --- | --- |
| `overviewAnalysis`、`waitForOverview` | 读取或调度单次/分块单句摘要（含从 0 起算的 `evidence` 行号与文本 `digest`）及最多两种参考语言译文（支持按 `retryTranslation: {reference, digest}` 单语种重试）；`waitForOverview` 单次等待上限 `750 ms`（1 个活跃 + 4 个排队等待槽位，`64` 条通知环形缓冲）。 |
| `sentenceTranslations`、`requestPortionPreviewTranslations`、`releasePortionPreviewTranslations`、`releaseSentencePreview`、`contextualSentenceCards`、`preparePassageAnalysis`、`waitForAnalysis`、`analyze` | 调度并推送经数字/星期/物理单位校验的句子译文（双语预览每次最多请求 8 个可见行）、逐词单 Token 选义（附 `<= 40` 字用法说明）与 `<= 96` 字语境语法说明（`prepare: true` 可在 `Slim`/`Clear` 策略下按需单句生成；`preparePassageAnalysis` 每次扫描最多 8 个单元；`waitForAnalysis` 超时上限 `3 s`）。 |
| `listRemoteProviderProfiles`、`saveRemoteProviderProfile`、`deleteRemoteProviderProfile`、`fetchRemoteProviderModels`、`testRemoteProviderProfile` | 统一管理 `openai_compatible`、`anthropic` 与 `gemini` 远端 API 配置（密钥只写不回显、仅返回掩码 `credentialHint`、拒绝非回环明文 `http://`），拉取远端模型列表，删除配置时原子重置 `clearedRoutes`，并执行 32 Token `{"ok": true}` 结构化连接探测。 |
| `startProviderSubscriptionAuth`、`pollProviderSubscriptionAuth`、`signOutProviderSubscription` | 执行 OAuth 2.0 `pkce_loopback` 本机回环或 `device_code` 设备码订阅授权流程，管理令牌自动刷新与退出登录。 |
| `getTaskModelRoutes`、`saveTaskModelRoutes`、`resolveWordSpelling`、`listLocalAgentWebSources` | 读取与保存全部五类 AI 场景的本地/远端路由配置（含 `fallbackToLocal` 本地回退与 `localAgentWebLookup` 白名单公开辞典开关），查看当前语言包签名的公开辞典白名单，并按需解析未收录生词的读音、音标、按键序列与来源徽标。 |

### 5. 外部离线资源、存储盘点、缓存清理与便携备份

| 操作名称 | 用途与核心行为 |
| --- | --- |
| `choose_resource_file`、`commitResourceImport`、`getResourceImportProgress`、`getResourceImportResult`、`cancelResourceImport` | 预检、暂存流式解压（`staging` -> `verifying` -> `publishing` -> `removingOriginal`）、发布前随时取消、持久化导入回执，并在校验发布后按需将 `.typopack` 或 `.tar` 原始文件移入废纸篓或永久删除。 |
| `selectResourceRelease`、`removeResourceRelease`、`selectInferenceRelease`、`deactivateInferenceRelease`、`removeInferenceRelease`、`activate_imported_resource`、`previewResourceRecording`、`previewNeuralVoice`、`previewSystemVoice` | 切换下次启动或移动端原地生效的资源版本，执行共享/排他运行租约保护（受阻时返回 `changed`、`selected`、`running` 或 `pinned`），并试听随包录音、神经语音或零占用的系统自带语音。 |
| `getStorageOverview`、`listStorageEntries`、`estimateAnalysisCleanup`、`trimArticleAnalysis`、`listAnalysisRebuildTargets`、`requestAnalysisRebuild`、`getAnalysisRebuild`、`cancelAnalysisRebuild` | 返回代次一致的六大分类存储快照（含 `recommendedPacks`、`protectedBytes` 与 `compactionPending` 标志），分页列出子项（每页 `1..100` 条），预览并执行带代次围栏的 `slim` / `clear` 清理，以及驱动可随时取消的单篇/选段解读重建（汇报 `prepared` / `processed` / `total` 句进度）。 |
| `exportStudy`、`save_study_export`、`choose_study_backup`、`stageBackup`、`cancelBackup`、`restoreBackup`、`acknowledgeRestore` | 通过原生保存对话框或 Base64 IPC 导出自动剔除密钥的 `.zip` 便携备份包（`<= 64 MiB`）与 `.csv` 错词报告，暂存校验备份预览，在新 `generation` 代次保护下原子恢复全部学习数据，并在前端应用偏好后通过 `acknowledgeRestore` 清理过渡标记。 |
