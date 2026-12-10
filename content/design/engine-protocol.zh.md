# 前后端通信协议

`EngineBridge` 是前端界面（Web 或 Flutter）与本地 Rust `typologue` 核心引擎之间的统一 JSON 通信协议。无论前端运行在五平台原生 Tauri v2 窗口内，还是通过桌面端本地 `127.0.0.1` 服务运行在 Chrome / Firefox 浏览器中，所有操作的名称、字段结构与错误码语义完全一致。

## 消息格式、双传输通道与错误处理

- 请求与响应结构：调用统一采用 `{ "operation": "<操作名>", "payload": { ... } }` 的 UTF-8 `camelCase` JSON 格式，使用不透明字符串 ID、BCP 47 语言标签、UTC 毫秒时间戳以及从 0 起算的左闭右开 UTF-8 字节区间。响应返回业务 `result`，或返回结构化错误 `{ "code": "<错误码>", "retryable": <布尔值>, "detail": ... }`（稳定错误码涵盖 `not_found`、`invalid_request`、`version_conflict`、`revision_changed`、`public_access_denied`、`article_access_required`、`resource_unavailable`、`busy` 与 `cancelled`）。
- 原生进程内 IPC 与桌面浏览器回环服务：
  - 在桌面与移动端原生窗口中，前端调用 `window.__TAURI__.core.invoke("engine", { request })` 直接派发至 Rust 后台工作线程池，确保磁盘读写与本地推理绝不卡顿画面帧；同时辅以宿主原生命令调用系统文件选择器、废纸篓/文件清理以及移动端实体键盘状态检测（Android `set_study_keyboard_capture`、iOS / iPadOS `has_study_hardware_keyboard`）。
  - 在桌面端浏览器模式中，`typologue-daemon --pack PATH --data-dir PATH` 通过标准输入输出读写按行分隔的 JSON（`NDJSON`，信封 `version: 1`，单行上限 `96 MiB` 以容纳 Base64 编码的 `64 MiB` `.zip` 备份包），由监听 `127.0.0.1` 的本地 Node.js HTTP/WebSocket 桥接服务（`browser-server.mjs`）转发。一次性随机启动令牌在首屏加载时立即从 URL 转移至标签页 `sessionStorage`，每次 HTTP 请求与 WebSocket 连接均强制校验回环 `Host`、`Origin` 与 `X-Typologue-Token`。

```json
{"version":1,"id":"req-1","request":{"operation":"library"}}
```

## 按功能划分的核心操作一览

### 1. 书库、公开订阅源与文章导入

| 操作名称 | 用途与核心行为 |
| --- | --- |
| `library` | 返回构建版本元信息、当前激活语言包（未导入时为 `typologue-empty`）、语音与推理运行能力、学习语向、短课列表、公版长文、未完成与已完成选段，以及本地自导文章与已移除离线副本卡片。 |
| `listFeeds`、`saveFeed`、`listFeedArticles`、`refreshFeeds` | 读取和管理公开 RSS、Atom 与维基百科精选源，每次最多并发刷新 4 个启用源，强制校验公开 HTTPS 地址并拦截私网/NAT64 地址；网络异常时保留原有缓存标题快照。 |
| `discoverPreview`、`speakDiscoverSummary` | 只读获取指定文章版本的开头原句、字词句计数、预计阅读用时及摘要试听音频，不创建练习会话。 |
| `importArticle`、`loadArticle` | 幂等导入或编辑粘贴文本、`.txt` / `.md` 文件、选定 `.epub` 章节（保留目录标题、作者与 `<ruby>` 振假名）、订阅条目或清洗后的公开网页正文，生成不可变修订版。 |
| `offlineArticleCopyStatus`、`removeOfflineArticleCopy`、`recoverOfflineArticleCopy` | 检查已保存公开网页是否无断点与笔记依赖，安全移除本地正文以释放空间，并支持按原地址随时重新下载恢复。 |

### 2. 打字练习、长文选段与错词重练

| 操作名称 | 用途与核心行为 |
| --- | --- |
| `previewArticleOverview` | 只读加载短课或已确认选段的正文、当前断点与朗读可用状态，供练前概览页展示。 |
| `workPreview` / `previewStudyPortion`、`reviseStudyPortion`、`beginWorkPortion` | 结合每日学习量计算整句对齐的推荐起止范围（及可选的本地模型停顿微调），按 36 句滑动窗口按需加载原文，并锁定用户确认的 `[start, end)` 句子区间。 |
| `open`、`beginPractice`、`resumePractice`、`listPracticeSessions`、`listPracticeAttempts` | 启动、精确恢复或分页列出绑定到确切文章版本、选段与输入计划（开启日语宽容模式时一并下发 `romajiRules`）的当前、已暂停及历史归档会话。 |
| `savePracticeProgress`、`retrySentence`、`skipWord`、`restart` | 在单次比较并交换（CAS）SQLite 事务中原子写入批量打字进度、已完成词位拼法、错词增量、专注耗时与暂停状态；若版本落后则返回 `version_conflict` 提示客户端重载最新断点。 |
| `generateMistakeDrill`、`checkMistakeWord`、`getMistakeSource`、`getPassageContext` | 为当前学习语言提取最多 24 个历史错词供专项重练，按原版本输入规则校验作答而不改动正文断点，并按需拉取带说话人标签的前后原句上下文。 |

### 3. 离线查词、语音朗读与知识回顾

| 操作名称 | 用途与核心行为 |
| --- | --- |
| `lookup` / `lookupWord`、`lookupKanji` | 在 `< 5 ms` 内解析贴合当前读音与词形屈折的离线词典义项及分级标签，并按需返回日语词中各汉字的 KANJIDIC2 笔画、音训读法与字义。 |
| `speak`、`speakOverview` | 返回指定单词、句子、整段课文或摘要的音频数据，按“随包原生录音 -> `Sherpa-ONNX` 神经语音 -> 系统离线语音”优先级自动降级合成。 |
| `reviewVocabulary`、`getArticleReview`、`setReviewUnfamiliar` | 按词义归并单词、按句型归并语法并附带原句跨度与筛选标签，幂等更新学习者的生词标记。 |
| `语言要素`、`收藏`与`学习笔记`相关操作 | 在`本篇`或`已学课文`范围内检索分组词汇与语法，查询词典/WordNet/语法对照关系（及可选的本地模型相近句型建议），并持久化自包含的收藏与笔记快照。 |

### 4. 本地与远端异步课文解读

| 操作名称 | 用途与核心行为 |
| --- | --- |
| `overviewAnalysis`、`waitForOverview` | 生成或读取单句摘要（长段落自动分块归纳并校验从 0 起算的原句行号引用）及最多两种参考语言译文，支持按 `summaryDigest` 单独重试失败语种译文。 |
| `sentenceTranslations`、`contextualSentenceCards`、`preparePassageAnalysis`、`waitForAnalysis` | 异步调度并推送经数字/星期/物理单位校验的句子译文、逐词单 Token 词义选择与语境语法说明，确保当前活动句子始终享有最高调度优先级。 |
| `listRemoteProviderProfiles`、`saveRemoteProviderProfile`、`deleteRemoteProviderProfile`、`fetchRemoteProviderModels`、`testRemoteProviderProfile` | 统一管理 `openai_compatible`、`anthropic` 与 `gemini` 远端 API 配置（密钥只写不回显、仅展示末尾掩码），支持拉取远端模型列表与 32 Token 结构化连接探测。 |
| `startProviderSubscriptionAuth`、`pollProviderSubscriptionAuth`、`signOutProviderSubscription` | 执行 OAuth 2.0 本机回环 PKCE 或设备码订阅授权流程，管理隔离令牌自动刷新与退出登录。 |
| `getTaskModelRouting`、`saveTaskModelRouting`、`resolveWordSpelling` | 配置全部五类 AI 场景的本地/远端路由（含 `fallbackToLocal` 本地回退与 `localAgentWebLookup` 白名单公开辞典开关），并按需解析未收录生词的读音、音标、按键序列与词典来源。 |

### 5. 外部离线资源、存储盘点与便携备份

| 操作名称 | 用途与核心行为 |
| --- | --- |
| `listResourcePacks`、`choose_resource_file` / `inspectResourceImport`、`commitResourceImport`、`getResourceImportProgress`、`getResourceImportResult`、`cancelResourceImport` | 预检、暂存、`SHA-256` 逐项校验、激活、切换与卸载 `.typopack` 语言包、GGUF 语言模型、`CTranslate2` 翻译模型和 `Sherpa-ONNX` 神经语音包，支持中断后恢复回执及安装后清理原文件。 |
| `存储管理`与缓存清理操作 | 实测六大分类占用与单篇文章缓存明细，估算可释放字节数，并在缓存代次保护下执行`精简`、`清除`或`重新解析`。 |
| `exportStudy` / `save_study_export`、`choose_study_backup` / `stageBackup`、`restoreBackup`、`acknowledgeRestore`、`cancelBackup` | 导出自动剔除 API 密钥与登录令牌的 `.zip` 便携备份包及错词 `.csv` 表格，校验备份预览，并在新代次号（`generation`）保护下原子恢复全部本地学习记录。 |
