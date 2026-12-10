# 02. 核心引擎、存储架构与输入管线

Typologue 的核心竞争力在于打字练习的零延迟响应、断点的强一致性持久化、完整覆盖标准日语输入法变体的宽容罗马音引擎，以及长文按学习者个人节奏动态分段的能力。本章拆解这些核心模块在 Rust 引擎与前端预览层中的实现细节。

## 2.1 SQLite 持久化与修订版快照模型

引擎使用 `rusqlite = "0.37"`（启用 `bundled` 与 `hooks` 特性），内置统一版本的 SQLite 引擎，消除不同操作系统自带 SQLite 行为差异。核心持久化逻辑分布在 `lib.rs`、`articles.rs`、`practice/sessions.rs`、`personal.rs`、`analysis_cache.rs`、`history.rs` 与 `backup.rs`。

### 关键数据边界设计

- 不可变课文修订版（`articleId + revision`）：所有导入或编辑过的课文均以只增不覆写的修订版保存。即使用户修改已练课文的标题或正文，旧版本对应的已完成记录、收藏锚点（`sentenceIndex + unitRange`）和学习笔记仍绑定到原始修订版，保证「查看原句」永不漂移。
- 断点与会话分离：每篇课文或长文片段维护独立的 `PracticeSession` 与 `Checkpoint`（记录 `sessionId`、`sequence`、`sentence`、`unit`、`typed`、`complete` 及累计键数、错误数与耗时）。同一篇课文切换参考语言（例如日语学习者在中文与英文释义间切换）时共享同一进度断点。
- 跨包版本断点迁移：当外部语言包升级或在多版本间切换时，引擎按 `lessonId + revision` 重新绑定既有断点，保留已输入的前缀字符（例如在 `いらっしゃいませ` 输入 `ira` 后升级语言包，重启后继续键入 `ltusyaimase` 无缝衔接）。
- 完整备份与无损恢复：`backup.rs` 与 `backup/zip.rs` 将用户进度、偏好、收藏、笔记、错词记录、自导课文与修订版打包为带校验元数据（`packId`、`packRevision`、`generation`）的 ZIP 归档，恢复前提供预览确认并在单事务内原子导入。

## 2.2 乐观并发写队列与无丢键导航

高频打字结合页面切换存在典型竞态：若前一次 `savePracticeProgress` RPC 延迟返回，用户此时点击切换至「设置」或「返回」，未落盘的按键和暂停状态容易丢失。

现行实现在双端与引擎之间建立了三层防护：

1. 前端即时预览状态机（`app/web/public/typologue-input-preview.js` 与 `app/flutter/lib/input_preview.dart`）：键盘敲击发生时先在本地同步推进乐观光标、高亮已键入字符与动态提示，让屏幕响应保持在 `$< 9\text{ ms}$` 内，完全不阻塞 UI 线程等待 IPC 往返。
2. 序列化批量提交队列（`app/web/src/bridge.ts` 与 `app/src-tauri/src/practice/progress.rs`）：每个会话携带单调递增的 `expectedVersion`（`sequence`）。批量提交不仅携带当前断点，还打包本批次完成的词项列表 `completedUnits`（含用户实际键入的 `spelling`、错误次数与耗时）用于实时更新错词本与个人打字节奏。
3. 导航前排空屏障：当用户离开练习页或触发暂停时，前端桥接层先等待在途队列并把待提交按键先于 `pause` 发送至引擎，确认落盘后再切换路由，避免任何按键丢失或序列号冲突。

## 2.3 内嵌式完整日语宽容罗马音引擎

日语打字学习中，学习者常混用赫本式（Hepburn）、训令式（Kunrei-shiki）、日本式（Nihon-shiki）、`x-`/`l-` 小假名拆拼、促音双写或直接拼写 `ltu`/`xtu`，以及拨音 `ん` 在非元音/非 `y` 行前省略第二个 `n` 的习惯。若仅靠硬编码零散别名，诸如 `chi`/`ti`、`sha`/`sya`、`tsu`/`tu`、`ji`/`zi`、`nn`/`n` 等组合会出现大量缺口。

Typologue 将完整标准日语 IME 罗马音规则表作为标准载荷随日语语言包分发（`romaji/japanese-romaji.json`，5,461 字节，`kind: "romaji"`，SHA-256 `ba02bb3f30105a73526121bd3d3c3855c6bc8731d6eb7e2a3f1656c797273cc8`），同时在 `app/shared/rules/japanese-romaji.json` 保留无包冷启动默认规则，由后端引擎与双前端统一消费。

### 规则表结构与双算法协同（`app/src-tauri/src/romaji.rs`）

```mermaid
flowchart TD
  Unit["Japanese Unit (text, reading, romaji, keys)"] --> Strict{"lenient == false?"}
  Strict -- Yes --> Exact["Use pinned unit.keys only (omit romajiRules)"]
  Strict -- No --> Graph["Kana-Graph NFA Matcher (kana -> romaji tables)"]
  Graph --> Standard["Normalize Katakana -> Hiragana (keep long vowel mark)"]
  Standard --> Match{"Direct kana-graph match?"}
  Match -- Yes (99.96%) --> Hint["Dynamic next-key completion matching typed prefix"]
  Match -- No (222 exceptions) --> Recover["Reverse-Romaji Kana Recovery (from Open JTalk/editorial reading)"]
  Recover --> Hint
```

核心算法包含五部分：

- 规范化层：将片假名映射为平假名并保留长音符 `ー`（对应 `-`），同时兼容历史粒子拼写（如助词 `を` 接受 `wo` 与 `o`，助词 `は` 按语境读音匹配 `wa`）。
- 假名图搜索（Kana-Graph Matcher）：按最长音节优先与组合拆拼并行展开状态机。对于拗音（如 `しゃ`），同时接受整体拼法（`sha`、`sya`、`shya`）与「基础假名 + `x`/`l` 小假名」拆拼（`sixya`、`shilya` 等）；对于促音 `っ`，同时接受后续辅音双写（含 `cchi`、`tchi`、`ssha` 等多字母首辅音规则）和显式 `xtu`/`ltu`/`xtsu`/`ltsu`；对于拨音 `ん`，在辅音（非 `a/i/u/e/o/y/n`）前允许单 `n` 自动消歧，在元音、`y` 行与词尾要求 `nn` 或 `n'`。
- Open JTalk 反向假名恢复：对语言包全部 563,913 个日语键入单元做全量审计时，发现 563,649 个假名候选单元中有 99.96% 直接命中假名图，剩余 222 个来自 Open JTalk 或教材注音的特殊长音/汉字读法例外通过反向罗马音转假名恢复器自动补齐，达成零前缀冲突。
- 动态实时提示：当学习者键入非默认变体前缀时（例如在 `いらっしゃいませ` 上键入 `iraltusy`），Rust 引擎与前端预览器同步将下方按键提示从默认 `irasshaimase` 动态切换为与已输入前缀匹配的完整拼写 `iraltusyaimase`，并高亮下一个待敲按键 `a`，避免视觉误导。
- 严格模式与错词本一致性：在设置中关闭「宽容匹配」时，`Study` 载荷不再下发 `romajiRules`，严格退回词项固定 `keys`；在「错词练习」（`mistakes.rs`）中同样调用统一 `romaji` 规则校验用户输入，确保正课与错词复习的判定标准一致。

实机效果如下（在标准练习中键入 `iraltusy` 后，底部提示实时切换为 `iraltusyaimase` 且词面与句号零位移）：

![Web 端日语宽容匹配实时提示](../screenshots/web-study-tea-lenient-wide.png)

![Flutter 端日语宽容匹配实时提示与汉字参考](../screenshots/flutter-study-tea-lenient-wide.png)

## 2.4 长文分段引擎与个人节奏估算

长篇公版文学（如夏目漱石《吾輩は猫である》9,106 句 / 318,338 字、宫泽贤治《猫の事務所》221 句 / 6,210 字）无法一次练完。引擎在 `works.rs`、`boundary.rs` 与 `pace.rs` 中实现交互式分段规划：

- 整句边界规划：`previewStudyPortion` 根据学习者设定的每日目标量（按字数或词数）和「优先略多于目标」开关，在整句边界处切分推荐区间，并在章节标题或自然段落停顿处加权，避免将完整语义生硬截断。
- 双向可拖拽边界与无损重排：`reviseStudyPortion` 允许用户在预览界面拖动或步进微调起点与终点，实时重新统计句数、字数和预计用时；切换至「双语」模式时通过 `requestPortionPreviewTranslations` 仅为当前可见窗口内的句子按需生成或读取缓存译文。
- 个人化时长估算：`pace.rs` 结合该语言近期真实打字会话的有效速率（剔除长停顿异常值），输出区间估算（例如「约 6 至 8 分钟」）；冷启动无历史记录时回退到按语言标定的默认基线速率。

![Web 端长文片段选择与章节跳转](../screenshots/web-portion-soseki-wide.png)

![Flutter 端长文片段选择界面](../screenshots/flutter-portion-cat-wide.png)

## 2.5 课文导入与多格式解析管线

`app/src-tauri/src/articles/`（含 `text.rs`、`html.rs`、`korean.rs`、`feeds.rs`、`network.rs`、`offline.rs`）实现四类来源的统一入库管线：

- 粘贴文本与本地 TXT：统一做 ICU NFC 正规化、段落与标点分句，日语经内置 Lindera 6.2.0（IPADIC 词典）分词并生成平假名读音与罗马音片断，韩语经 `korean.rs` 拆解音节与拼写键序，英语保留原始词形与标点。
- EPUB 电子书：前端共享解析器 `app/web/public/typologue-epub.js`（312 行）在本地读取 ZIP 目录与 OPF 书脊，列出章节供用户选择后将选定章节 XHTML 交由后端 `html5ever` 清洗提取正文与作者元信息。
- 公开网页与 RSS/Atom 资讯源：`network.rs` 仅放行显式用户触发的公开 HTTP(S) 请求并拦截私网/回环地址（SSRF 防护）；`feeds/parse.rs` 正确处理 `xml:base` 相对路径、多个 `alternate` 链接回退与发布日期优先策略；抓取成功后立即生成离线副本，断网亦可随时重开练习。
