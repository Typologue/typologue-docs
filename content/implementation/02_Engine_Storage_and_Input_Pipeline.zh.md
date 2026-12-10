# 核心引擎、存储与输入匹配

零延迟的敲键反馈、不随文章编辑漂移的进度存储、覆盖完整日语输入法拼法习惯的宽容罗马音引擎，以及按个人节奏切分长篇名著的选段机制，构成了每次练习的核心流程。本章拆解这些模块在 Rust 引擎与双前端预览层中的具体实现。

## 内置 SQLite 存储与不可变文章修订版

引擎使用 `rusqlite = "0.37"`（开启 `bundled` 与 `hooks`），随应用静态编译统一版本的 SQLite，消除不同操作系统自带库的行为差异。持久化逻辑分布在 `lib.rs`、`articles.rs`、`practice/sessions.rs`、`personal.rs`、`analysis_cache.rs`、`history.rs` 与 `backup.rs` 中：

- 只增不改的文章修订版（`articleId + revision`）：每次导入或修改已有文章的标题、正文，系统都会追加一条全新修订版，绝不原地覆写旧文本。历史完成记录、收藏锚点（`sentenceIndex + unitRange`）和个人笔记始终绑定在创建当时的修订版上，保证“查看原句”永远指向准确的原文偏移。
- 与参考语言解耦的练习断点：每篇课文或已确认选段的 `PracticeSession` 与 `Checkpoint`（记录 `sessionId`、`sequence`、`sentence`、`unit`、`typed`、`complete`、累计键数、错误数与专注耗时 `elapsedMs`）按学习语言保存；中途在中文与英文释义间切换参考语言时，直接共享同一打字断点。
- 语言包升级无缝续接：升级或切换外部 `.typopack` 版本时，引擎按 `lessonId + revision` 重新关联既有断点并保留已输入的半途词前缀（例如在 `いらっしゃいませ` 上敲完 `ira` 后升级语言包，重启后接着敲 `ltusyaimase` 仍能顺畅完成该词）。
- 单事务 `.zip` 备份与原子恢复：`backup.rs` 与 `backup/zip.rs` 对用户数据表生成带版本校验信息的 `.zip` 快照，并在恢复确认后于单个写事务内完成原子替换。

## 前端即时预览与导航前排空写队列

高频打字叠加页面跳转容易引发竞态：若上一批 `savePracticeProgress` 请求尚未返回，用户便点击进入“设置”或“返回”，未落盘的最后几次按键与暂停状态便可能丢失。现行实现通过三层协同消除该隐患：

1. 双端同构即时输入预览（`app/web/public/typologue-input-preview.js` 与 `app/flutter/lib/input_preview.dart`）：敲键瞬间先在前端内存中同步推进光标、深色已输入字符、错按红闪与动态罗马音提示，使屏幕反馈稳定保持在 $< 9\text{ ms}$ 内，完全不等待跨进程调用往返。
2. 序列化批量提交队列（`app/web/src/bridge.ts` 与 `app/src-tauri/src/practice/progress.rs`）：每个会话维护单调递增的 `expectedVersion`（`sequence`），每次批量保存同时提交当前断点与本批完成的词位明细 `completedUnits`（含用户实际敲入的拼法、错误次数与专注毫秒数），实时更新错词队列与个人速率样本。
3. 路由切换前的排空屏障：当用户离开练习页或点击暂停时，桥接层先等待在途队列并把待提交按键排在 `pause` 之前全部刷入引擎，确认落盘后再执行页面跳转，彻底杜绝丢键与序号冲突。

## 日语假名图宽容罗马音匹配引擎

日语键盘输入中，学习者常按习惯混用平文式（Hepburn）、训令式（Kunrei-shiki）、日本式（Nihon-shiki）、`x-` / `l-` 小假名拆拼、促音辅音双写或显式 `ltu` / `xtu`，以及拨音 `ん` 在普通辅音前单敲一个 `n`。零散硬编码别名极易在 `chi`/`ti`、`sha`/`sya`、`tsu`/`tu`、`ji`/`zi` 等组合上留下盲区。为此，Typologue 将完整标准日语输入法罗马音规则表随语言包分发（`romaji/japanese-romaji.json`，未安装语言包时回退读取 `app/shared/rules/japanese-romaji.json`），由后端 `app/src-tauri/src/romaji.rs` 与双前端共同消费：

```mermaid
flowchart TD
  Unit["日语词单元"] --> Strict{"关闭宽容匹配？"}
  Strict -- "是" --> Exact["仅使用固定 keys"]
  Strict -- "否" --> Graph["假名图匹配器"]
  Graph --> Norm["片假名转平假名"]
  Norm --> Match{"假名图直接命中？"}
  Match -- "是" --> Hint["动态后续按键提示"]
  Match -- "否" --> Recover["反向罗马音恢复器"]
  Recover --> Hint
```

- 片假名归一化与助词兼容：统一将片假名折叠为平假名并保留长音符 `ー`（对应 `-`），兼容助词 `を` 的 `wo` / `o` 输入，并保持主题助词 `は` 接受 `ha` 按键、朗读发 `wa`。
- 假名图并行展开：对拗音（如 `しゃ`）同时接受整体拼法（`sha`、`sya`、`shya`）与“基础假名 + `x`/`l` 小假名”拆拼（`sixya`、`shilya`）；对促音 `っ` 同时接受后续辅音双写（含 `cchi`、`tchi`、`ssha` 等多字母首辅音规则）与显式 `xtu` / `ltu` / `xtsu` / `ltsu`；对拨音 `ん` 在非 `a/i/u/e/o/y/n` 辅音前允许单 `n` 自动消歧，在元音、`y` 行与词尾则要求 `nn` 或 `n'`。
- 全量词表覆盖核验：对多语种语言包全部 563,649 个假名候选单元逐一核验，其中 `99.96%` 直接由假名图匹配，其余 `222` 处源自 Open JTalk 或教材特殊长音/汉字注音的例外由反向罗马音恢复器自动补齐，前缀冲突数为 `0`。
- 动态实时提示与错词本统一判定：在 `いらっしゃいませ` 上敲入 `iraltusy` 后，后端与前端预览器同步将下方提示由默认 `irasshaimase` 动态切换为匹配的 `iraltusyaimase` 并标出待按字母 `a`，词面与标点位移为 `0.000 px`；关闭“宽容匹配”则退回单元固定按键，“错词练习”（`mistakes.rs`）同样调用同一套规则检验作答。

![Web 端日语宽容匹配实时提示](../screenshots/web-study-tea-lenient-wide.png)

![Flutter 端日语宽容匹配实时提示与汉字参考](../screenshots/flutter-study-tea-lenient-wide.png)

## 长文分段规划与个人节奏估算

针对《吾輩は猫である》（9,106 句 / 318,338 字）、《猫の事務所》（221 句 / 6,210 字）等长篇作品，`works.rs`、`boundary.rs` 与 `pace.rs` 协同完成分段与耗时预测：

- 自然句界停顿评分：`previewStudyPortion` 根据每日目标字词数与“优先略多于目标”偏好，在整句边界处切分推荐范围，并对章节起止与自然段落边界赋予更高权重，避免把连贯段落拦腰截断。
- 双向拖动手柄与按窗口双语预览：`reviseStudyPortion` 随起止手柄拖动实时重算句数、字数与预计耗时；开启双语预览时，`requestPortionPreviewTranslations` 仅为当前滚动可见窗口内的句子按需请求或读取缓存译文。
- 稳健的个人速率拟合：`pace.rs` 为每门学习语言保留最近最多 32 句有效前台完成样本（连续空闲满 $2\text{ 分钟}$ 自动停表，并剔除高跳过异常样本）；样本满 3 句前与宽松的语种默认基线平滑融合，输出如“约 6 至 8 分钟”的取整区间。

![Web 端长文片段选择与章节跳转](../screenshots/web-portion-soseki-wide.png)

![Flutter 端长文片段选择界面](../screenshots/flutter-portion-cat-wide.png)

## 多格式文章导入与解析管线

`app/src-tauri/src/articles/`（含 `text.rs`、`html.rs`、`korean.rs`、`feeds.rs`、`network.rs`、`offline.rs`）将四类外部文本统一解析为标准修订版：

- 粘贴文本与本地 TXT / Markdown：统一执行 NFC 归一化与段落/句界切分；日语调用内置 `Lindera 6.2.0`（`IPADIC`）分词并生成平假名与罗马音片段，韩语由 `korean.rs` 拆解双拼字母键序，三语均完整保留带小数点的数字不被误切为句号。
- EPUB 电子书：前端解析器 `app/web/public/typologue-epub.js` 在本地读取上限 `32 MiB` 的 EPUB 目录与书脊，按阅读顺序列出 EPUB 3 / NCX 章节标题，将选定章节 XHTML（上限 `512 KiB`）送交后端 `html5ever` 清洗提取正文、作者署名及原书 `<ruby>` 振假名。
- 公开网页与 RSS / Atom 资讯源：`network.rs` 严格放行用户主动请求的公开 `HTTPS` 地址并拦截回环、内网及 NAT64 内嵌私网地址；`html.rs` 识别 `<article>`、`role="main"`、`articleBody` 与 JSON-LD 标题作者信息，抓取后立即落盘为断网可读的离线版本。
