# 本地存储与备份

Typologue 使用随软件内置的统一版本 `SQLite`（`study.sqlite3`）在设备本地保存全部个人学习数据，并将其与只读的外部资源目录（语言包、本地语言模型、翻译模型与神经语音包）严格分区存放。

## 四类本地数据与保留规则

| 数据分层 | 具体 SQLite 表与本地目录 | 保留与清理规则 |
| --- | --- | --- |
| 文章书库 | `imported_articles`、`imported_article_revisions`、`article_import_requests`、`feed_source_preferences`，以及每源最多保留 `80` 条的可丢弃 `feed_previews` | 默认长期保留直至用户主动移除。已下载的公开网页文章仅在没有任何未完成断点、选段、收藏或笔记依赖该修订版时，才允许单独移除离线正文（保留修订版标识、内容哈希与原句数 `removedSentenceCount`，供日后重新抓取并校验哈希恢复）。 |
| 个人学习记录 | 练习断点（自导文章使用独立于语言包的 `@local-articles` 命名空间）、`work_portions`、`study_activity`（近 7 个 UTC 自然日练习活跃日志）、`practice_attempts`（历史归档尝试）、`unfamiliar_words`、`pace_observations`（每语种最近 `32` 条有效句样本）、`personal_items`（配 `256` 条 `personal_mutations` 幂等去重回执）、`study_preferences`、`daily_study_targets`、`knowledge_review_preferences`、`remote_provider_profiles` 与 `task_model_routes` | 清理任何缓存时均受完整保护，导出 `.zip` 便携备份时完整打包，支持跨设备无损迁移。 |
| 派生解读缓存 | `article_analysis`（`summary`、`summary_chunk`、`summary_translation`、`sentence_translation`、`contextual_cards`、`grammar_suggestions`）、紧凑跨篇出现位置索引 `occurrence_sources` / `occurrence_items` / `occurrences`（仅存整数 ID 与区间而不重复拷贝正文与释义）、`analysis_cache_policy`、`analysis_cache_epoch`、`analysis_cache_usage`、`word_spelling_cache` 及 30 天 `web_dictionary_cache` | 按“文章修订版 + 服务商/模型配置指纹”建索引；受单篇 `8 MiB`、整库 `128 MiB` 自动容量预算以及手动`精简`、`清除`、`重新解析`共同管理。 |
| 外部离线资源 | 只读 `.typopack` 语言包（`installed-packs/<id>@<rev>/`）、GGUF 语言模型（`installed-inference/`）、`CTranslate2` 翻译模型（`installed-translation/<fingerprint>/`）与 `Sherpa-ONNX` 神经语音（`installed-speech/<fingerprint>/`） | 独立存放在用户数据库之外，不打入个人 `.zip` 备份包（备份清单 `manifest.json` 仅记录所引用的语言包 ID 与版本号，方便在新设备上对照导入）。 |

`study.sqlite3` 启动时即开启 `WAL` 并发日志模式（模式切换与写事务均配置 `3 s` 忙碌重试超时）并在每个可写连接上强制开启外键约束。每次打字进度保存均使用比较并交换（`expectedVersion` / `sequence`）与幂等回执 `latestMutation`，即使发生重复提交也绝不会累加两次按键或错词。新建学习库默认启用 SQLite **增量空间回收（incremental vacuum）**：当引擎前台操作与后台推理均空闲满 `15 s` 且空闲页达到 `4 MiB` 时，后台每次回收最多 `2 MiB` 空闲页归还文件系统，并在 `WAL` 日志达到 `8 MiB` 时自动执行检查点截断（一旦恢复打字立即让路）。

## 外部离线资源的原子安装机制

全部四类外部离线资源共用同一套防中断、可恢复的暂存与租约协议（单归档上限 `8 GiB`）：

1. 预检与空间估算：通过系统选择器选中本地 `.typopack` 或 `.tar` 文件后，引擎先实测源文件字节大小、核对清单格式与当前操作系统/芯片架构兼容性（包括桌面端推理运行器的 `ELF` / `PE32+` / `Mach-O` 可执行头，以及翻译模型 `typologue_source_tag` 是否存在于词表中），并估算安装后的占用体积。若导入的是 `typologue-language-exchange` JSONL 交换包（上限 `1,000,000` 行、`256 MiB` JSONL、单行 `16 KiB`），在 `50,000` 行且 `16 MiB` 以内直接通过内存试建 SQLite 索引实测页数，更大词表则按总计不超过 `8 MiB` 的均匀采样窗口推算体积并单独标明转换所需的峰值临时空间。
2. 私有暂存、逐文件 `SHA-256` 校验与语音波形检测：归档流式解压至私有暂存区（移动端先拷入私有缓存并立即 `unlink` 仅保留打开句柄），逐项核对字节数与 `SHA-256` 校验和（交换包在此阶段流式编译出带索引的 `dictionary.sqlite3`，`Sherpa-ONNX` 神经语音包则试合成示例短句以拦截静音或恒定振幅波形）。进入最终发布前支持随时取消；若进程意外中断，下次启动会自动清理残余暂存文件。
3. 可恢复提交日志与运行租约：文件同步落盘后，通过 `.import-pending.json` 与 `.import-receipts/<token>.json` 原子切换激活标记（`active-pack`、`active-inference`、`active-translation-<src>-<dst>` 或 `active-speech-<lang>`），重启后重复查询同一令牌会精确重放已完成回执。运行中的引擎对当前使用的资源版本持有共享租约；卸载必须获取排他租约，并自动阻止删除正在运行的版本、已选定下次启动使用的版本，或仍有未完成练习断点依赖的唯一语言包副本。
4. 安装后按需清理原下载文件：仅在安装提交落盘且再次核对原文件身份（设备号、inode、字节大小、修改/状态变更时间或移动端文档写入授权）一致后，若勾选了`导入完成后删除原始文件`，Linux、Windows、macOS 与 iOS / iPadOS（通过安全作用域协调访问）会将原文件移入系统废纸篓或回收站，Android 则在提供方授权允许时永久删除原文件，并在回执中记录 `trashed`、`deleted`、`retained`、`notRequested` 或 `unconfirmed`（日志不落盘宿主原始文件路径）；任何取消或失败的导入均保持原文件完好无损。

## 透明存储盘点、自动缓存预算与分级清理

`存储管理`以十进制单位（`B`、`KB`、`MB` 保留一位小数、`GB` 保留两位小数、精确零值显示 `0 B`，逻辑归算项标明估算标记 `estimated`）展示六大总和自洽的固定分类：`languagePack`（随包预录 `WAV` 归入语音分类统计但随原语言包一同更新卸载）、`languageModel`（共享权重仅计一次）、`translationModel`、`voicePack`（含 `0 B` 系统自带语音）、`articleCache`（对多会话共享的同一修订版自动去重，并将每篇自导文章细分为分词解析 `tokenizationAndParse`、生成解读 `generatedAnalysis` 与输入计划 `inputPlans` 三部分，单独标出受断点与笔记保护的 `protectedBytes`）以及 `otherLocalData`（文章正文、练习历史与个人笔记、SQLite 空闲页与临时开销，并在可触发后台空闲整理时标记 `compactionPending`）。

- 单篇 `8 MiB` / 整库 `128 MiB` 自动预算与 `180 天` 过期回收：派生解读记录限制为单篇（含所属选段）`8 MiB`、整库 `128 MiB`，并自动淘汰连续 `180 天` 未访问文章的详细生成缓存。超出预算时按最近最少使用（LRU）顺序分级回收：先清理临时 `grammar_suggestions` 与 `summary_chunk` 分块笔记，其次清理句译与语境叠加详情，再清理可选的跨篇出现位置索引（同时记录 `omittedSources`，使`已学课文`与`收藏`清晰提示部分来源已省略而不会在浏览时静默重算），最后才触及最终摘要——文章正文、打字进度与个人收藏笔记永不被自动淘汰。
- 手动`精简`、`清除`与`重新解析`：
  - `精简缓存`：移除 `summary_chunk` 分块中间笔记、生成句译、语境词句叠加层及相近句型建议，保留最终成型的课文摘要与跨篇出现位置链接。
  - `清除解读`：删除所选文章或整库的生成摘要、句译、语境叠加层与出现位置索引，并原子递增 `analysis_cache_epoch` 代次号，阻止清理前已在后台运行的旧任务把结果写回；`精简`与`清除`均会暂停该文章的后台自动补全，直至学习者主动点击`重新解析`或在学习/回顾页单句触发`生成本句分析`。

## 单文件 `.zip` 便携备份与错词 `.csv` 导出

- 一致性 `.zip` 快照（上限 `64 MiB`）：导出备份通过 SQLite 在线快照机制将全部可迁移用户表写入紧凑的临时 `study.sqlite3`（自动剔除可再生解读缓存、跨篇索引、`web_dictionary_cache` 及空闲数据库页），与 `manifest.json`（记录 `version: 1`、`databaseSha256`、当前激活 `pack` ID 与版本号、界面语言 `locale` 以及包含 `dailyTargets` 的共享偏好设置）一同打包为未压缩 `.zip` 归档（上限 `64 MiB`）。包内完整涵盖练习会话、进行中与已暂停断点及 `latestMutation` 回执、历史归档尝试、近 7 日 `study_activity`、长文选段覆盖度、错词频次、生词标记、个人速率样本、全部自导文章及被引用的历史/已移除正文修订版、订阅源配置、每日目标、参考语言顺序、跨课文复习开关、`personal_items` 收藏与笔记快照、自导文本上已就绪的最终摘要，以及非敏感的远端 API 配置与场景路由。
- 严格隔离敏感密钥：第三方 API 密钥与 OAuth 订阅登录的 `accessToken` / `refreshToken` 单独存放在 `remote_provider_credentials`（系统钥匙串或 `0600` 本地保护）中，**永远不会**写入 `.zip` 备份包。跨设备恢复备份后，服务商配置与五类场景路由直接就位，只需重新填入密钥或重新登录即可继续使用。
- 暂存预览与带代次隔离的原子恢复：选择 `.zip` 备份包后，系统先在私有临时目录内校验归档结构、`databaseSha256`、表版本与关联语言包信息并展示恢复预览；确认恢复后在单个 SQLite 写事务内原子替换学习表与偏好设置，同时分配全新库代次号 `generation`（前端应用后通过 `acknowledgeRestore` 确认），保证恢复前遗留的任何在途任务都无法写入新库。
- 错词本 `.csv` 报告：独立导出带表头的标准 UTF-8 `.csv` 文件，按每个已解析错词单元输出词形、读音、错误次数及原句上下文，便于打印或导入外部复习工具。
