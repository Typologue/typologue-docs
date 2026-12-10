# 跨平台实现路线图

首个验证里程碑采用 Linux 宽屏环境、两套可选的 Tauri 前端构建以及三条学习语种轨道。[草案范围与实现记录](../architecture/runtime-and-language-packs.md)

为避免原生 FFI 与多平台构建复杂度阻碍早期迭代，开发将分四个渐进阶段推进。每个阶段均保持两套响应式前端在桌面宽屏（`Windows`、`Linux`、`macOS`）与移动端竖屏/平板（`Android`、`iOS`）上正常运行。

---

## 阶段 1：响应式打字核心与 `EngineBridge` 骨架（MVP）

目标：在引入网络或 `LLM` 依赖之前，使用三篇示例文章与模拟词典夹具，交付英语和日语的端到端响应式打字闭环。

- [x] 初始化草案工作区，包含共享的 `Tauri v2` Rust 外壳、可选的 TypeScript 与 Flutter Web 构建，以及五大平台的界面入口。
  - Android 在 Android 11 及更高版本上为两套界面构建提供了原生宿主，可将 APK 内置入门资料包校验释放至私有存储，并将系统朗读连接至已安装的离线语音。Android 构建说明（`app/README.md`） · [Android 验证](../../verification/android.md)
  - iOS 与 iPadOS 构建可选择任一前端，内置入门资料包，并调用 Apple 已安装语音进行原生合成。Xcode 打包与真机工作流尚待验证。iOS 构建说明（`app/README.md`） · [iOS 验证](../../verification/ios.md)
- [x] 依据[命名决策记录](naming.md)，在应用标题与品牌标识中采用已确认的产品名称 `Typologue`。
- [x] 实现响应式外壳布局，在紧凑竖屏（$< 768\text{ px}$ 底部导航栏，`wireframes/mobile/`）与展开宽屏（$\ge 768\text{ px}$ 左侧导航栏 + 双栏工作区，`wireframes/widescreen/`）之间自动切换。两套 Linux 前端均已覆盖这两种布局。
- [ ] 在共享界面与两套线框图系列中落实产品需求文档第 3.0 节确认的图标规范：以本地内置的单色 Material Icons 替换旧版 Emoji 象形符号，并以具备语境感知的扬声器控件、本地化无障碍名称、悬停/聚焦提示以及充足触控热区替换纯文本朗读按钮。遵循产品需求文档第 3.0 节确认的视觉评审流程，在具体语境中核查可见文案，并在迁移 SVG 时重新渲染并人工目视检查。在记录视觉一致性之前，确认 Google 翻译实际渲染的扬声器位置与标签表现。
  - 两套前端均采用 48 像素扬声器控件，具备本地化无障碍名称，并在鼠标悬停与键盘聚焦时显示语境提示；学习界面的提示还会展示已配置的快捷键。[键盘聚焦截图](../../verification/draft-linux/README.md#speaker-controls)
  - 单词详情页会标明可朗读的书写形式，概览页与回顾页则会标明已确认的朗读范围。两套 Linux 前端均已在竖屏与宽屏下验证键盘聚焦、提示关闭及 48 像素触控目标。[语境扬声器验证](../../verification/draft-linux/README.md#contextual-speaker-names-and-keyboard-focus)
  - 两套浏览器前端均已通过本地语音在片段完成页朗读准确确认的范围。收藏单词查询会为每个可朗读锚点提供书写形式。桌面端 Chrome 运行再次确认了 Google 翻译的扬声器位置、无障碍名称与提示文案。[已完成片段与收藏词朗读验证](../../verification/draft-linux/README.md#completed-portion-and-saved-word-playback) · [参考核查](vision-and-prd.md#30-shared-icon-and-read-aloud-design-decisions)
  - RC4 之后的 Web 客户端即使在打字输入框保持聚焦时，也会先关闭悬停中的扬声器提示再响应 Escape 操作。两套浏览器布局均保留进行中的日语半输入练习状态。[专注模式验证](../../verification/draft-linux/README.md#focus-mode-controls)
  - 宽屏“发现”页预览可通过对应版本的原声录音或本地语音朗读所选编辑摘要。替换或隐藏预览会停止播放，试听不会影响练习断点。[发现页预览摘要朗读验证](../../verification/draft-linux/README.md#discover-preview-summary-speech)
- [x] 遵循产品需求文档第 3.1.B 节，在竖屏与宽屏布局中保留并实现专注模式。两套前端均维持单张阅读纸面，提供行内提示、无数字进度条、重打本句、纸面内查词、朗读与显式退出按钮。原生 Linux 与 Chromium 检查已验证两种宽度下的半输入与练习连续性、标准学习模式面板与译文的恢复，以及 `Alt+W` 单词音频播放。Android 11 Web 构建已验证竖屏触控操作。[Linux 与 Chromium 验证](../../verification/draft-linux/README.md#focus-mode-controls) · [Android 验证](../../verification/android.md#study-keyboard)
  - 专注模式顶栏在课文滚动期间始终保持退出按钮与无数字进度条可见。[固定专注模式顶栏](../../verification/draft-linux/README.md#pinned-focus-mode-header)
- [x] 在当前单词面板中展示有来源依据的日语汉字构成。两套前端均内置离线 KanjiVG 视觉部件分组，并在竖屏与宽屏中随当前单词同步更新。[Linux 验证](../../verification/draft-linux/README.md#standard-study-sentence-and-portrait-panels)
  - 语言包版本 26 为当前单词面板补充了 KANJIDIC2 字符资料。两套前端均紧跟当前书写词形，展示公开的笔画数、读音与英文释义。[语言包格式](../architecture/runtime-and-language-packs.md#portable-pack-format-1)
- [ ] 实现零延迟前端 `TypingEngine` 状态机：
  - 幽灵文本（`opacity: 0.32`）渲染、正确按键后实墨填充、错按红闪、当前单词胶囊高亮以及平滑光标跟踪。
  - 两套前端在本地引擎返回响应前，均先基于已锁定的输入方案重放待提交按键。共享显示状态立即推进课文进度并渲染拒收反馈；引擎则负责校验每个有界批次，并持有已持久化的进度与指标。
  - 两套前端在输入被拒收时（包括保存延迟期间）都会短暂将当前单词染红。计时器结束后恢复常规高亮，同时保留已接受的前缀与已记录的错误。[错词输入反馈验证](../../verification/draft-linux/README.md#mistyped-word-feedback)
  - 开始或继续直接练习时，学习者可立即输入空格；仅当学习者主动将焦点移至按钮上时，空格键才触发该按钮。[练习键盘验证](../../verification/draft-linux/README.md#typing-spaces-after-resume)
  - 打字与恢复会话期间，标准学习模式和专注模式均会自动保持当前单词处于视口内。[保持打字目标可见](../../verification/draft-linux/README.md#keeping-the-typing-target-in-view)
  - 两套前端在当前单词或其最后一个注音片段处放置独立光标。同行推进时光标平滑短距离移动，换行及启用减少动态效果时则直接定位至下一锚点。[光标验证](../../verification/draft-linux/README.md#passage-caret)
  - 支持日语 `romaji` 直接按键流及宽容匹配（`si`/`shi`、`ti`/`chi`、`tu`/`tsu`、`hu`/`fu`、促音 `っ`）。
  - 新导入的日语文章支持连贯输入常见外来语假名，包括将 `ファ` 输入为 `fa`、将 `ティ` 输入为 `ti` 或宽容罗马音 `thi`。此前已保存的版本保留原有按键路径。[外来语假名输入验证](../../verification/draft-linux/README.md#loanword-kana-in-new-japanese-imports)
  - 将罗马音提示渲染为连续读音文本，区分已输入、下一个待输入与剩余状态。在两种布局下验证输入 `n` 后的 `neko` 提示，包括半输入期间切换学习模式。[直输进度提示](vision-and-prd.md#311-direct-input-progress-hints)
  - 显示当前阅读计时器与句子进度。在两种布局的标准学习模式顶栏中加入可选的实时速度、准确率与错误数组件，共享显示开关与速度单位。测试开关切换、宽度切换以及进出专注模式时保持进度不断。[实时打字统计](vision-and-prd.md#313-live-typing-statistics)
  - 草案根据已锁定的匹配器与已保存的光标分别推导已完成字符数与词数，用于实时节奏与回顾统计。在相关样本产生前，两套客户端均将速度与准确率显示为暂不可用。[练习统计总额](../architecture/domain-schema.md#5-practice-progress) · [统计验证](../../verification/draft-linux/README.md#live-typing-statistics-and-review-totals)
- [ ] 实现文章版本、锁定输入方案、会话 ID 与可恢复断点。验证在中断、编辑文章及重试进度保存时仍保持正确的光标与计数。遵循[领域模式](../architecture/domain-schema.md)、[存储模式](../architecture/storage-and-backup.md)与[引擎协议](../architecture/engine-protocol.md)。
  - 两套 Linux 前端均支持编辑本地粘贴文本与导入文件。保存编辑后会生成带有独立输入方案与断点的新版本，此前练习过的旧版本仍可在“我的练习”中访问，便携备份恢复也会保留这些版本及编辑重放标识。
  - 若标题与正文未发生改动，保存操作直接返回原有版本与断点。仅修改标题时保留锁定的 EPUB 注音与输入数据；修改正文时保留源文件与署名信息，并从无变动的唯一行重新对齐注音。[版本验证](../../verification/draft-linux/README.md#file-edit-source-fidelity)
  - 重新开始练习会将当前已提交指标与错误锚点归档，并在同一事务中开启新断点，错词练习与备份仍可读取先前尝试记录。
  - 两套草案客户端按会话 ID、方案 ID 与变更 ID 保存经过校验的打字批次。最新一次保存支持幂等重放，落后的并发写入方会重新载入已保存状态。[草案练习变更](../architecture/engine-protocol.md#draft-practice-mutations) · [批次与会话恢复验证](../../verification/draft-linux/README.md#batched-practice-saves)
  - 草案会话操作支持启动命名练习、按 ID 精确恢复会话，以及按文章和状态分页浏览当前与归档会话。整篇练习与已确认片段练习共用同一套身份规则。[会话操作](../architecture/engine-protocol.md#draft-practice-mutations) · [原生生命周期验证](../../verification/draft-linux/README.md#named-sessions-and-exact-resume)
  - 离开学习页时，草案会持久化暂停中的练习，并通过“继续”精确恢复至原断点。暂停与恢复与打字共用同一有序保存队列及版本校验。两套 Linux 浏览器客户端现可在成功响应延迟期间保持会话与队列，待排队输入处理完毕并完成暂停后再执行路由跳转。[状态流转](../architecture/engine-protocol.md#draft-practice-mutations) · [原生与浏览器验证](../../verification/draft-linux/README.md#paused-practice-and-exact-continuation)
  - “继续学习”与已保存作品入口会直接恢复最近一次确认的未完成片段。完成较新的范围后，较早的未完成范围会再次显现，并保留其原始版本、会话与半输入内容。[长文验证](../../verification/draft-linux/README.md#returning-to-an-earlier-unfinished-portion)
  - 片段预览会依据当前及已归档断点区分“已浏览”与“已完整输入”的句子，覆盖重叠片段与便携恢复场景。完成摘录与只读回顾会标记本次尝试中主动跳过的单元。[覆盖规则](../subsystems/segmented-study-and-pace.md#22-interactive-article-preview)
  - 已学完作品的预览会默认定位到最早剩余的跳过句，允许学习者重新选中并练习该句。确认已完成范围会归档其旧记录并针对精确范围开启全新练习。[原生验证](../../verification/draft-linux/README.md#revisiting-a-finished-work)
  - 两套草案前端的“以往练习”按学习语言分页展示归档记录，并在只读课文回顾中打开对应的原始版本或已确认范围。[归档会话绑定](../architecture/engine-protocol.md#draft-practice-mutations) · [归档回顾验证](../../verification/draft-linux/README.md#earlier-practice-and-exact-archived-review)
- [x] 在“设置”中将通用控件与所选学习语言配置分开渲染。两套 Linux 前端均可迁移旧版偏好设置，并在切换英语音标显示时保留日语配置与半输入中的单词。[偏好设置模式](../architecture/storage-and-backup.md#51-language-specific-preferences) · [原生验证](../../verification/draft-linux/README.md#language-specific-display-and-input)
- [x] 在两套 Linux 前端中实现多层注音，支持按词跨度对齐、整词放置以及不可避免换行时的经校验注音切分。已在常规宽度与强制换行宽度下验证 `吾輩` 与 `先輩`，并在窗口缩放、专注模式切换及会话恢复期间验证直接输入 `nn` 的提示表现。[单词注音与换行](vision-and-prd.md#312-word-readings-and-line-breaks)
  - “当前句子”检视面板遵循锁定的日语注音以及彼此独立的假名与罗马音开关，保持一条参考译文并随练习推进同步更新来源。[句子面板验证](../../verification/draft-linux/README.md#standard-study-sentence-and-portrait-panels)
- [ ] 接入操作系统原生回退 `TTS`（朗读句子 `Speak Sentence` 与朗读单词 `Speak Word`）以及包含 6 项指标的文章完成概览页。
  - 两套 Linux 前端均可通过已安装的 eSpeak NG 语音合成锁定的句子或单词。语言包原声录音优先，日语则沿用所选语境对应的已保存注音。[草案本地朗读绑定](../architecture/engine-protocol.md#24-draft-local-speech-binding) · [离线句子与单词朗读验证](../../verification/draft-linux/README.md#offline-sentence-and-word-speech)
  - 新导入的日语文章在保留原有打字读音的同时，额外保留包含长音在内的词典发音供朗读使用；原文自带注音优先。[日语发音验证](../../verification/draft-linux/README.md#japanese-pronunciation-in-new-imports)
  - Windows x64 与 Apple Silicon macOS 外壳已将其系统语音提供方接入同一套锁定朗读操作并通过类型检查。[桌面端验证](../../verification/draft-linux/README.md#system-speech-resources)
  - Linux 端的文章概览与完成回顾页也可通过本地引擎朗读可用的原文段落及其当前展示的摘要。[概览与回顾朗读验证](../../verification/draft-linux/README.md#offline-passage-and-summary-speech)

验收标准：在桌面物理键盘（`3:2` / `16:9` 窗口）与 `Android` 竖屏设备（`Redroid` 或真机）上流畅打完示例 `NHK News Web Easy` 课文 `富士山が雪で白くなった`（包含 `世界では、雪がある富士山が有名です。`），并具备同步的 `Ruby` 高亮、音频朗读以及准确的会话概览指标。

---

## 阶段 2：公开 `RSS` 抓取、形态分析流水线与离线 `SQLite` 词典

目标：解锁包含查词、基础语法目录与句子翻译在内的离线阅读辅助能力。

- [ ] 在核心引擎中实现 `Rust` 版 `RSS` / `Atom` / `NHK Easy JSON` 抓取器与 `Readability` HTML 正文清洗器，用于填充“发现文章”视图（移动端单列，宽屏多列网格 + 预览抽屉）。
  - 两套 Linux 前端均已支持已缓存标题展示、标题搜索、来源筛选、自定义编辑来源，以及通过桌面传输层按需发起 HTTPS 刷新。引擎可解析三种订阅源格式并提取可读 HTML 区块。[草案抓取与公开来源](../architecture/runtime-and-language-packs.md#imported-articles-and-public-sources)
  - Android、iOS 与 iPadOS 均通过系统 TLS 刷新订阅源，并与桌面引擎共用同一套订阅预览、公开地址校验与缓存机制。[Android 验证](../../verification/android.md#public-articles-and-feed-refresh) · [iOS 与 iPadOS 验证](../../verification/ios.md#public-articles-and-feed-refresh)
  - 两套 Linux 前端在宽屏下均将选中的“发现”页预览固定展示在结果列表旁。本地预览绑定确切的源文章版本，订阅源预览则使用缓存的发布方元数据。[预览绑定](../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
  - 两套原生 Linux 前端在编辑摘要与扬声器控件就绪时，仍保持“发现”页预览的打开按钮处于聚焦状态；按 Enter 打开概览，按键盘返回键回到同一预览按钮。[键盘与预览验证](../../verification/draft-linux/README.md#discover-preview-summary-speech)
  - 两套客户端均以独立卡片展示结果及来源开头摘录，竖屏单列堆叠，宽屏最多排布三列。来源选择器选定即生效，并将内置的两部青空文库作品归于同一选项下。[发现页卡片与来源筛选验证](../../verification/draft-linux/README.md#discover-cards-and-source-filter)
  - 已就绪的“发现”页结果在竖屏与宽屏中均于句数旁显示锁定字符数与预计打字用时。[预览绑定](../architecture/engine-protocol.md#2-article-lookup-and-resource-operations) · [Linux 验证](../../verification/draft-linux/README.md#discover-passage-length-and-typing-time)
  - 一篇实时抓取的 BBC 文章完整保留了发布方元数据，从已保存版本重新打开，并在离线状态下借助扩展版 ECDICT 与 CTranslate2 打完全部 26 个句子。NHK 官方主站 RSS 订阅源也已成功填充“发现”页，包括发布方要求先确认使用条款的条目。[Linux 验证](../../verification/draft-linux/README.md#public-feed-articles-offline)
  - 刷新被拒绝的订阅源会保留原有缓存标题。当文章导入或离线下载遇到访问限制时，两套 Linux 前端均会展示原发布方链接。[网址导入](../../verification/draft-linux/README.md#article-import-editor) · [离线恢复](../../verification/draft-linux/README.md#removing-and-recovering-offline-article-copies)
  - 日语与韩语的“发现”页来源筛选均已纳入各自的维基百科精选条目源；韩语“发现”页同时包含 KBS WORLD Radio 韩语娱乐新闻源，均走常规的公开文章导入与离线版本流程。[来源验证](../../verification/draft-linux/README.md#japanese-and-korean-discover-sources)
- [ ] 支持通过纯文本粘贴、`.txt` / `.md` 文件导入以及任意网址正文提取创建自定义文章。
  - 草案支持离线粘贴文本以及导入 TXT、Markdown 与选定 EPUB 章节；移动端宿主及装有 `curl` 的桌面端也支持按需抓取公开 HTTPS 文档。
  - 导入编辑器在切换来源模式时保留草稿，并在退出时返回原“发现”页控件。两套 Linux 前端均已覆盖取消文件选择、拒绝覆盖、网址获取失败重试以及从新导入文章概览返回的完整流程。[导入编辑器验证](../../verification/draft-linux/README.md#article-import-editor)
  - “发现”页可通过原始网址或重定向后网址检索已保存的公开文章，并离线打开其锁定版本；已移除本地副本的条目仍保持可见并提供重新下载操作。[网址搜索验证](../../verification/draft-linux/README.md#reopening-saved-public-urls-in-discover)
  - “自定义导入”来源筛选统一汇集粘贴文本、本地文件、EPUB 章节与网址导入（含已移除副本的网址条目），而订阅源导入仍归属各自发布方筛选。[筛选验证](../../verification/draft-linux/README.md#filtering-custom-imports)
  - 通用 HTML 提取器可识别声明的文章正文与无障碍地标区域，排除导航与纯链接区块并保留作者正文。Linux 守护进程已验证导入公开的 `role="main"` 页面并在断网后精确重开原文章与断点。[公开 HTML 验证](../../verification/draft-linux/README.md#public-html-landmarks)
  - 当公开 HTML 页面通过 JSON-LD 声明标题与作者链接时，导入流程会保留该归属信息；离线重新打开后，“发现”页与文章概览均展示已存署名。[归属信息验证](../../verification/draft-linux/README.md#public-html-headline-and-byline)
  - 日语 HTML 与 EPUB 导入会保留原文 Ruby 注音并直接用于锁定的打字方案。这些已保存注释会随文章版本在离线重开与便携恢复中完整保留。[导入文章存储](../architecture/storage-and-backup.md#2-article-and-parse-records) · [Linux 验证](../../verification/draft-linux/README.md#authored-japanese-readings)
  - EPUB 章节选择器按书脊顺序展示出版导航标题。导入后的 EPUB 会将所选章节标题、署名作者与确切章节路径绑定至锁定的学习版本。[EPUB 验证](../../verification/draft-linux/README.md#epub-chapter-metadata)
- [x] 新增每日学习量与边界偏好、文章级覆盖进度、整句片段预览，以及基于有界本地节奏聚合的用时估算。两部内置青空文库作品与导入长文均使用同一规划流程。[分段学习设计](../subsystems/segmented-study-and-pace.md)
- [x] 在两套 Linux 前端中新增单语文章预览与两个可调边界手柄，支持键盘步进、视口边缘滚动、实时计数与恢复建议。所选范围可包含已学句子，也可保留先前空缺。[交互式预览设计](../subsystems/segmented-study-and-pace.md#22-interactive-article-preview)
  - 常规滚动会自动加载相邻原文窗口，并保持当前可见句子的位置偏移与草稿边界不变；该滚动流程同样支持双语预览。[验证记录](../../verification/draft-linux/README.md#continuous-portion-scrolling)
  - 若在点击“开始”前该作品的已保存进度发生变化，编辑器会刷新当前草稿并等待学习者重新确认。[确认协议](../architecture/engine-protocol.md#41-portion-planning-and-estimate-operations) · [验证记录](../../verification/draft-linux/README.md#refreshing-a-portion-before-confirmation)
- [ ] 集成原生日语分词器（基于 `IPADIC` / `UniDic` 的 `Lindera`）与韩语谚文字母 `jamo` 拆解器（`0xAC00` 数学算法），生成带版本号的句子、词元、读音与输入方案记录。
  - 语言包版本 10 内置锁定版本的 Lindera IPADIC 供日语导入使用。新导入文章会持久化句界、形态单元、假名以及带版本号的直接输入方案，同时保留此前已存的解析记录与练习断点。[语言包格式](../architecture/runtime-and-language-packs.md#portable-pack-format-1) · [Linux 验证](../../verification/draft-linux/README.md#imported-japanese-morphology)
  - 导入的韩语文本采用 NFC 规范化，并依据现代韩语音节与字母推导区分大小写的双拼式（Dubeolsik）按键序列。两套客户端均提供韩语学习设置，并在切换参考语言时保留半输入按键。
  - 语言包发布版 17 修复了内置青空文库作品中 Open JTalk 与作者注音重叠导致直接输入读音缺失的问题；较早练习的片段仍保留其原有词元、输入方案与断点。[完整作品与版本](../architecture/runtime-and-language-packs.md#complete-source-works-and-saved-portions)
  - 语言包发布版 28 为两部内置青空文库作品中剩余的 81 个汉字与叠字符号补充了语境读音。新练习采用作品版本 3，较早片段继续沿用原输入方案。[完整作品校对读音](../../verification/draft-linux/README.md#reviewed-readings-in-the-complete-works)
- [ ] 构建离线 `SQLite` 词典查询服务（`JMdict`、`ECDICT`、`KRDict`），实现 $\le 5\text{ ms}$ 的索引查询延迟。
  - 语言包版本 6 为韩语学习新增了 KRDict 词条与来源收录的活用形式，提供简体中文、英语和日语三语参考。入门包收录来源的初级子集，扩展包则补充其余常规词条。[韩语词典契约](../architecture/runtime-and-language-packs.md#portable-pack-format-1)
  - 版本 9 在 Linux 上对两种规模的语言包均达成 5 ms 目标，覆盖全部 3,096 次热查询以及初始化后的 6 次首次查询。经验证的查询计划使用了复合词义索引。[查询实测](../../verification/phase2-dictionary-linux.md)
  - 基于 IPADIC 的日语查词会结合词典原形与语境读音解析活用变化。学习、回顾与收藏单词详情共用由此得到的来源词义标识及原始锚点。[Linux 验证](../../verification/draft-linux/README.md#japanese-dictionary-forms-and-inflections)
  - 语言包版本 24 针对每种允许的书写形式解析对应的备选日语读音与分读音词义，所选读音也决定展示哪些公开的 JLPT 级别估计。[Linux 验证](../../verification/draft-linux/README.md#japanese-dictionary-senses-by-reading)
- [x] 构建带有来源与版次元数据的只读语法及分级数据集，通过词元规则与索引检索匹配句型构式，并提供附带原文跨度的基础单词与语法卡片。优先从日语和韩语语言包起步。
  - Linux 草案可解析 8 条原生日语和韩语目录构式，附带带版本号的来源依据、锁定锚点以及稳定的个人条目身份。[当前目录覆盖](../subsystems/local-analysis.md#31-sentence-analysis)
  - 语言包版本 11 搭载独立版本化的日语和韩语构式目录。索引词元规则新增了 4 条日语构式与 2 条韩语词尾，并在语法回顾与收藏条目中附带来源定位符。[语法负载格式](../architecture/runtime-and-language-packs.md#offline-grammar-catalog) · [Linux 验证](../../verification/draft-linux/README.md#published-japanese-and-korean-grammar)
  - 语言包版本 12 新增独立的日语与韩语课程体系，为精确词义和构式提供限定来源的分级归属。学习与详情页展示其级别标签，回顾页可在现有筛选之外按可用课程或考试映射进行筛选。[分级目录格式](../architecture/runtime-and-language-packs.md#curriculum-and-exam-levels) · [Linux 验证](../../verification/draft-linux/README.md#curriculum-and-exam-levels)
  - 语言包版本 13 新增索引化的日语和韩语表达别名。引擎对短别名走 SQLite 检索、对长别名走 FTS5 检索，核验精确锚定出现位置，并在学习、回顾与语境解析中共用同一有据构式。[语法负载格式](../architecture/runtime-and-language-packs.md#offline-grammar-catalog) · [Linux 验证](../../verification/draft-linux/README.md#indexed-grammar-expressions)
  - 语言包版本 5 补充了限定来源的日语词典元数据。两套 Linux 前端在文章回顾中支持组合筛选词性、名称类型与词汇特征。[词典依据](../subsystems/local-analysis.md#3-offline-language-packs-and-evidence)
  - 语言包版本 20 从 ECDICT 释义中补充了词义级英语词性标签，现有的单词、语言要素与收藏筛选器均可直接调用这些索引标签。[英语词典验证](../../verification/draft-linux/README.md#english-sense-classifications-and-inflections)
- [ ] 支持将手动获取的语言包导入为紧凑、带索引的本地数据库。校验版本、字节大小与校验和，显示源文件大小及预计安装占用，并验证导入成功、取消和失败时的原文件处置。生产级语言包保持独立分发。[导入存储契约](../architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats)
  - 两套前端的“离线资源”页均展示独立分发的韩语入门包及其标注的压缩包大小和限定范围的本地导入入口。发布制作说明（`resources/README.md`）
  - 各原生前端均可通过系统文件选择器导入预编译格式 1 语言包以及版本 1 词典交换包。预览页提供实测源文件大小与安装占用估算；对交换归档还会估算峰值临时空间并从 UTF-8 记录构建索引词典。私有构建阶段支持在发布前取消，回顾页可检索原始依据定位符。[桌面语言包验证](../../verification/draft-linux/README.md#language-pack-releases) · [Android 语言包验证](../../verification/android.md#language-pack-import) · [iOS 与 iPadOS 验证](../../verification/ios.md)
  - 发布管理器跟踪正在运行与已选定的语言包，支持切回内置语言包，并保护使用中或已存练习所必需的版本。移动端启用新版本时会就地重载学习引擎与应用界面。在校验安装成功后，Linux、macOS、Windows、iOS 与 iPadOS 在所选文件支持移入废纸篓或回收站时提供原文件清理选项；Android 则在文档提供方与写入授权允许时提供用户主动开启的永久删除选项。
  - 两套 Linux 前端在重启后可恢复尚未确认的语言包与受管模型导入结果，资源注册表会重放原始回执并保留原文件处置结果。
- [x] 新增彩色分类存储概览，以及草案已安装资源与文章缓存的逐项空间统计。存储管理按原始文章归组派生缓存，并在清理确认时展示预计可释放空间。[存储统计](../architecture/storage-and-backup.md#7-storage-inventory-and-size-accounting)
- [ ] 集成离线句子翻译（全五大平台采用 `CTranslate2` / `ONNX Runtime` 量化 `MarianMT` / `OPUS-MT`，并在 `Android` 上提供可选的 `Google ML Kit` 提供方）。
  - Linux 草案使用可选的 CTranslate2 伴随组件执行专用句子翻译。两套前端均已在不依赖通用大模型的前提下验证了日译英 OPUS-MT 在预览、学习与缓存复用中的表现。[专用翻译验证](../../verification/draft-linux/README.md#dedicated-sentence-translation)
  - 学习页译文区域支持针对所选参考语言重试单个失败句子的翻译，同时保持已保存的打字位置不变。[单句译文重试验证](../../verification/draft-linux/README.md#retrying-a-failed-study-translation)
  - 当专用翻译提供方先前失败时，学习页与片段预览会立即重新打开已提交的共享模型译文；若两者同时存在，则优先采用缓存的专用翻译结果。[回退缓存验证](../../verification/draft-linux/README.md#reopening-a-cached-translation-fallback)
  - macOS 与 Windows 共用相同的专用翻译、归档导入、版本管理与缓存路径。macOS 原生应用与守护进程交叉构建均已通过，Windows 守护进程亦在 Wine 下成功运行真实 OPUS-MT 模型。[桌面端翻译宿主验证](../../verification/draft-linux/README.md#desktop-translation-hosts)
  - Android 构建可链接 INT8 CTranslate2 运行时并通过系统文件选择器导入相同的模型归档。Android 11 Web 应用已验证就地启用、学习页离线 OPUS-MT 日译英以及缓存复用。[Android 翻译验证](../../verification/android.md#dedicated-sentence-translation)
  - iOS 与 iPadOS 构建可链接同一运行时，通过“文件”应用导入模型归档并就地应用所选模型。[iOS 与 iPadOS 翻译验证](../../verification/ios.md#dedicated-sentence-translation)

验收标准：在线刷新 `NHK Easy` 或 `BBC` 资讯后断开网络连接，在离线状态下完成整篇文章练习，并获得即时单词释义、`furigana` 注音与句子译文。

---

## 阶段 3：异步文章解析、复习回顾与资源包

目标：在学习过程中准备文章概览、译文以及有依据支撑的语言卡片，随后在文章与卡片复习中复用缓存结果。遵循[本地文章解析设计](../subsystems/local-analysis.md)。

Linux 0.1.3 已在两套前端上通过语言包短课验证了自动概览生成、翻译、推理期间继续打字以及缓存复用。下方涉及通用文章、提供方与复习的里程碑仍处于开放状态。[草案实现与验证](../architecture/runtime-and-language-packs.md#runtime-overview-for-short-lessons)

- [ ] 构建离线资源与模型管理器，支持宿主文件选择器、本地导入与更新、`SHA-256` 校验、逐资源存储统计，以及在安装提交后按需删除原文件。
  - 链接了相应运行时的 Linux、macOS、Windows 与移动端构建均可管理专用 CTranslate2 翻译模型归档。资源管理器在安装前校验本地文件，跟踪已选与运行中版本，并展示每个版本的实测文件清单。Linux、Windows 与 macOS 同时支持管理兼容的 llama.cpp 伴随组件。[推理组件验证](../../verification/draft-linux/README.md#managed-inference-companions) · [翻译模型版本验证](../../verification/draft-linux/README.md#managed-translation-model-releases)
  - 原生资源传输界面会展示实测暂存进度，并标注校验、发布以及用户请求的移至回收站阶段；在发布前支持随时取消传输。[资源传输协议](../architecture/engine-protocol.md#2-article-lookup-and-resource-operations) · [导入进度验证](../../verification/draft-linux/README.md#resource-import-progress)
  - 存储管理对已保存的导入文章版本仅计重一次，并将分词解析、输入方案与派生数据分开计量。两套前端均标明为学习记录保留的解析与方案字节数，清理估算仅覆盖可释放数据。[存储统计](../architecture/storage-and-backup.md#7-storage-inventory-and-size-accounting)
  - 两套 Linux 前端在“离线资源”与“存储管理”中均列出可用的系统朗读语音，详情页报告应用自有占用为 0 字节，并支持试听每种已安装语言。[系统语音资源验证](../../verification/draft-linux/README.md#system-speech-resources)
  - Windows 与 macOS 桌面构建共享系统语音条目及同一套锁定朗读请求：Windows 发现 SAPI 语音，macOS 发现已安装的系统朗读语音。这两套宿主的原生检查步骤已纳入运行时配置说明。桌面系统语音（`app/README.md`）
- [ ] 在共享 LLM 提供方背后集成首批 llama.cpp 与 Qwen2.5 规格档位，构建带优先级的有界调度器与文章版本缓存，并补充缓存命中、部分结果、恢复、失效与合并任务的测试。
  - 链接了 llama.cpp 运行时的 Android、iOS 与 iPadOS 构建均可导入两档 Qwen2.5 模型，并与桌面宿主共用同一解析队列与缓存机制。移动端提供方按需加载模型、空闲释放权重，并在应用切入后台中断时将请求延迟至恢复后继续。移动端模型配置（`app/README.md`） · [调度策略](../subsystems/local-analysis.md#4-scheduling-and-lifecycle)
  - 原生生命周期闸门同样覆盖仅含翻译能力的构建：排队任务以及被中断的前台任务和概览步骤在应用恢复后无需重新发起即可继续完成；调度器复用已提交笔记，并在暂停期间继续提供已有缓存结果。[生命周期验证](../../verification/phase3-qwen25-linux.md#mobile-analysis-pause-and-resume)
- [ ] 为短篇文章或已确认的长文片段启动概览与缺失译文准备，将解析限定在所选范围内，并在重叠片段间复用符合条件的单句结果。立即展示缓存结果，并在文章打开期间通过 EngineBridge 订阅增量更新。
  - 生成的概览会随摘要一并返回经过校验的原句引用编号；已确认片段会依据自身的锁定起点与文章版本解析这些引用。模型语法约束仅允许输出当前步骤可见的原句编号。[概览依据协议](../architecture/engine-protocol.md#3-article-analysis-protocol) · [Linux 模型验证](../../verification/phase3-qwen25-linux.md#published-overview-evidence)
  - 两套草案前端均在摘要卡片中披露所引用的原句，并在译文更新时保持锁定注音与引用顺序不变。[摘要依据原句验证](../../verification/draft-linux/README.md#summary-source-sentences)
  - 摘要与分块综合校验会完整保留相连的数字组，防止将两处引用的数字拼凑成错误的电话号码或时间。[Linux 验证](../../verification/phase3-qwen25-linux.md#numerals-in-generated-overviews)
  - 本地摘要接受小数数值，并在发布或翻译摘要前，将保留的书面数字与所引原句或经校验的分块笔记进行核对。[Linux 数字验证](../../verification/phase3-qwen25-linux.md#numerals-in-generated-overviews)
  - 生成摘要的参考译文会保留全部书面数字，包括完整电话号码与重复出现的数值；译文失败时可直接重试，无需重新生成摘要。[译文数字验证](../../verification/phase3-qwen25-linux.md#numerals-in-generated-overviews)
  - 摘要面板分别展示各参考语言的译文进度，并支持基于已保存摘要单独重试某一失败语言，重试期间已就绪内容保持可见。除非学习者主动移动焦点，否则键盘焦点会随对应语言行保持至结果返回。[概览解析协议](../architecture/engine-protocol.md#3-article-analysis-protocol) · [原生验证](../../verification/draft-linux/README.md#summary-translation-retry)
  - 两套前端在创建或重新激活练习会话前均先打开短文章概览页，点击返回时恢复来源页滚动位置，点击开始时锁定新练习或恢复已存半输入。[概览入口与返回验证](../../verification/draft-linux/README.md#article-overview-entry-and-return)
  - 已确认的长文片段采用有界的按句对齐分块笔记与综合流程。引擎可在重启后接着已校验阶段继续，穿插响应前台请求，并在精简中间缓存时保留已完成的最终概览。[长文概览调度](../subsystems/local-analysis.md#4-scheduling-and-lifecycle)
  - 超出单次概览请求容量的完整短篇课文（含前两篇 VOA 对话）最多可拆分为 4 个原文分块，引擎对该课复用同一套可恢复的笔记与综合流程。[概览预算](../subsystems/local-analysis.md#4-scheduling-and-lifecycle)
  - 英语对话校验会在短摘要、分块笔记与最终综合中对照原句主语核查简单引用陈述；某条陈述归属失败时可单独重试，无需重做先前已提交的笔记。[对话陈述验证](../../verification/draft-linux/README.md#english-dialogue-subjects)
  - 英语对话的最终综合在现有输入预算内可额外纳入分块笔记引用的原句。VOA 第 2 课验证已能从发布结果直接打开两处关于公寓位置的原话。[对话引用验证](../../verification/draft-linux/README.md#direct-citations-in-english-dialogue-synthesis)
  - 两套草案前端在学习页与双语预览中均订阅限定范围的单句解析结果。原生与本地回环绑定均支持在打字同时等待推送，并将每条结果精确匹配至当前句子与参考语言。[解析通知绑定](../architecture/engine-protocol.md#3-article-analysis-protocol) · [Linux 验证](../../verification/draft-linux/README.md#sentence-analysis-notifications)
  - 存储管理支持为选定文章或已确认片段重建概览、句子译文及符合条件的语境解析。两套草案前端会汇报已准备句数，并在学习者取消时保留此前已落盘的结果。[缓存操作验证](../../verification/draft-linux/README.md#article-cache-actions)
- [x] 在两套 Linux 草案前端中利用已配置的本地指令模型推荐符合条件的长文停顿点，先立即展示确定性草稿，再对模型建议校验后展示。[边界推荐](../subsystems/segmented-study-and-pace.md#21-local-boundary-recommendation)
- [x] 新增有序参考语言库及按学习语言最多任选两项的配置。两套 Linux 前端均支持鼠标与触控拖拽排序、保留键盘调整操作，并在重新排序后复用已缓存译文。[参考语言偏好](../architecture/storage-and-backup.md#52-reference-language-preferences) · [原生验证](../../verification/draft-linux/README.md#reference-language-priority)
- [x] 在两套 Linux 草案前端中新增双语片段预览，支持按句对齐行显示、切换参考语言以及对可见译文发起有界请求，并在预览与练习之间复用符合条件的单句缓存。[交互式预览设计](../subsystems/segmented-study-and-pace.md#22-interactive-article-preview)
  - 从预览页启用某项资源后会自动重新打开精确的文章版本、编辑中的范围与当前可见原文位置，继续为所选参考语言恢复翻译，且返回操作可回到原本已完成的片段。[资源启用后返回验证](../../verification/draft-linux/README.md#returning-to-a-bilingual-portion-after-resource-activation)
- [ ] 检索语法与词典依据，为每个句子生成多张语法卡片与语境单词卡片，经校验后持久化，并预取后续句子的结果，同时保持来源分级独立于模型归属。
  - 韩语语言包版本 31 索引了 4 条有来源支撑的辅助动词构式及精确跨度（涵盖重叠的愿望与否定表达），其基础分级归属与三语解释均可离线使用。[韩语构式规则](../subsystems/local-analysis.md#31-sentence-analysis) · [离线验证](../../verification/draft-linux/README.md#korean-auxiliary-constructions)
  - 两套 Linux 前端均基于经审核的语法与词典候选展示逐句语境叠加信息。引擎校验精确原文锚点、持久化成功结果，并将预取限定在所选范围内；客户端在生成期间照常接受打字，并在回顾页展示已缓存语法。[语境卡片绑定](../architecture/engine-protocol.md#51-draft-contextual-card-binding) · [验证记录](../../verification/draft-linux/README.md#contextual-analysis-and-lexical-relations)
  - 语法回顾与单词详情页可为所选原句准备或重试语境解析，期间保持已有目录与词典结果可见，并将生成结果复用于学习页。[回顾解析](../subsystems/local-analysis.md#5-persistence-and-review)
  - 语境单词结果可解释所选词典词义在句中的用法，学习页与单词详情页会在对应出现位置展示该说明。[语境词义说明验证](../../verification/draft-linux/README.md#contextual-word-notes)
  - 从学习页点击“查看单词”会将当前语境词义直接带入单词详情页并保存其精确词典标识；在详情页读取对应句子的解析期间，已就绪的用法说明始终保持可见。[从学习页打开语境词义验证](../../verification/draft-linux/README.md#opening-the-contextual-sense-from-study)
  - 标准学习模式与回顾页会在工作线程空闲时为锁定文章补充缺失译文与语境解析；前台请求保持高优先级，重新打开文章时复用已提交结果。[文章解析协议](../architecture/engine-protocol.md#3-article-analysis-protocol)
- [ ] 新增文章概览页、适配两种屏幕形态的可滚动语法视图，以及按原文或按筛选条件浏览单词与语法卡片的回顾功能，同时保留专注模式。遵循[线框图画廊](../wireframes/preview.html)中成对的移动端与宽屏界面设计。
  - 文章概览与文章回顾在两种布局下均复用锁定的日语注音图层及其显示设置；已完成片段与归档记录保留各自的跳过标记与精确原文。[只读日语注音验证](../../verification/draft-linux/README.md#japanese-readings-in-overview-and-review)
  - Linux 草案在两套前端中均实现了课文、单词与语法回顾，包含带锚点的原文页、生词与错词筛选以及“我的练习”中的已完成片段；日语单词回顾同时支持有来源支撑的词汇特征与名称类型筛选。[草案回顾范围](../architecture/runtime-and-language-packs.md#completion-and-review)
  - 韩语单词回顾独立于词性与词汇特征提供发布方词典分级筛选。[分级来源](../subsystems/local-analysis.md#3-offline-language-packs-and-evidence)
- [ ] 在全部五大平台集成 `Sherpa-ONNX` 离线神经 `TTS` 语音，并将共享通用模型与专用句子翻译模型进行对比评估。
  - 链接了相应运行时的 Linux、macOS、Windows、Android、iOS 与 iPadOS 构建均可导入、试听并管理按语种划分的 Sherpa-ONNX VITS 语音版本。学习页使用所选神经语音朗读锁定的句子与单词，在神经语音不可用时回退至系统朗读。桌面端配置（`app/README.md`） · 移动端配置（`app/README.md`） · [桌面神经语音宿主验证](../../verification/draft-linux/README.md#desktop-neural-voice-hosts) · [Android 验证](../../verification/android.md#managed-neural-speech) · [iOS 验证](../../verification/ios.md#managed-neural-speech)
  - 桌面端韩语语音归档可附带经校验的 eSpeak 前端；Linux 使用公开的 Mimic 3 KSS VITS 模型进行离线试听与学习朗读。[韩语语音验证](../../verification/draft-linux/README.md#korean-mimic-3-neural-voice)
  - 可选的 Android 与 iOS eSpeak 构建同样接受该韩语归档。Android 已离线验证前端及异常恢复，ARM64 iOS 外壳与原生提供方已通过交叉检查，移动端真机播放尚待验证。[Android 验证](../../verification/android.md#korean-espeak-frontend) · [iOS 验证](../../verification/ios.md#managed-neural-speech)
  - 日语神经语音的导入检查与试听使用《我是猫》（*I Am a Cat*）开头的锁定读音；共享播放路径会拒绝恒定 PCM 静音流。当前评估的日语候选模型在清晰度方面仍需改进后方可分发。[日语语音兼容性与清晰度验证](../../verification/draft-linux/README.md#japanese-neural-voice-compatibility-and-intelligibility)
  - Linux 评估在同一套日语、英语与韩语夹具上对比了专用 INT8 OPUS-MT 提供方与两档 Qwen2.5 模型，覆盖摘要翻译、资源占用与离线缓存复用；端侧设备实测尚待开展。[对照翻译评估](../../verification/phase3-qwen25-linux.md#dedicated-and-shared-sentence-translation)

验收标准：打开一篇缺少解析结果的离线文章并立即开始打字。在练习过程中观察经过校验的概览与卡片实时更新。完成文章后，无需重新生成已有结果即可复习其原文、单词与语法。重启应用后重新打开该文章，验证原有结果、原文链接与分级筛选均保持一致。落实文章解析设计中的设备实测与质量评估要求。

---

## 阶段 4：物理键盘打磨、桌面双二进制模式与便携同步

目标：面向桌面端、平板电脑及配备物理键盘的手机，打磨进阶操作的人体工学体验。

- [x] 在两套 Linux 前端中实现可自定义物理键盘快捷键（`Tab` 重打本句、`Alt+S` 朗读句子、`Alt+W` 朗读单词、`Alt+T` 切换译文、`Alt+N` 跳过当前词）以及设置页按键录制。
- [ ] 验证 `Android` / `iOS` / `iPadOS` 上的软键盘自动收起行为。
  - 两套前端在物理键盘输入时通过 Android 宿主收起软键盘，同时保持学习输入区焦点不丢失。Android 11 Web 构建已验证标准学习模式、专注模式、轻触重新唤起软键盘以及学习页外的常规文本输入；Flutter 端真机验证需要更新版本的 Android WebView。[Android 键盘验证](../../verification/android.md#study-keyboard)
  - 两套前端通过 iOS 宿主检测外接键盘，并在抑制软键盘期间保持学习输入区聚焦；共享控制器会等待正在进行的输入法组合上屏后再执行收起。iPhone 与 iPad 物理键盘及日语组合输入真机检查仍待完成。[iOS 键盘验证](../../verification/ios.md#study-keyboard)
- [ ] 新增可选的桌面守护进程构建目标（`engine + local 127.0.0.1 HTTP/WebSocket server`），在 `Linux`、`Windows` 与 `macOS` 上面向 `Chrome` / `Firefox` 提供完全一致的编译后响应式界面。
  - `--browser` 构建会将所选编译前端、入门资料包、启动器及目标平台守护进程打包为便携 TAR 归档。解压后的 Node 启动器通过鉴权本地回环会话提供应用访问。两套前端均已在 Linux 的 Chrome 与 Firefox 中通过打字、竖屏布局、概览请求与断点重载验证。构建与启动说明（`app/README.md`） · [本地回环桥接](../architecture/engine-protocol.md#23-draft-loopback-browser-binding) · [本地浏览器模式验证](../../verification/draft-linux/README.md#local-browser-mode)
- [x] 在两套 Linux 前端中实现深色、浅色与跟随系统外观设置。
- [x] 实现错词练习（`Mistake Words`）专项复习以及学习活跃记录与已完成文章日志。
  - “我的练习”基于已提交练习展示最近 7 个 UTC 日的活跃情况以及已完成文章条目的完成日期，便携备份会完整携带这些历史记录。
  - 两套前端均支持生成全语种错词训练，或针对已完成文章版本/片段的专项错词训练；即使无错重练一遍，先前错误记录仍可检索。Linux 检查已验证每次训练均可直接打开精确原句且不改动原句答案或已存断点。[错词练习协议](../architecture/engine-protocol.md#22-draft-mistake-drill-binding) · [验证记录](../../verification/draft-linux/README.md#mistake-words)
- [x] 实现单文件便携备份导出与恢复以及独立的 CSV 错词报告导出。[备份模式](../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
  - Web 与 Flutter 的“备份与恢复”页面在 Linux、Windows、macOS、Android、iOS 与 iPadOS 上均调用原生文件选择器打开 ZIP 备份及保存 ZIP 与 CSV 导出文件。恢复操作会先校验归档，经用户确认后在单个事务中应用快照。[草案备份绑定](../architecture/engine-protocol.md#21-draft-backup-binding) · [Linux 验证](../../verification/draft-linux/README.md#backup-and-restore) · [Android 验证](../../verification/android.md#native-backup-export) · [iOS 验证](../../verification/ios.md)

---

## 后续迭代：精选学习材料

早期阶段借助已知源文本验证了打字与复习工作流。内容迭代旨在解决学习者能否稳定找到契合自身水平、目标与兴趣的阅读材料这一问题。精选合集的规模、语种与分发方式仍保持开放。[学习材料质量](vision-and-prd.md#14-learning-material-quality)

- [ ] 试点策展一套小型经审校合集，涵盖单篇文章、长篇作品连续选段与完整对话。重点评估版次或录音可追溯、且复用条款满足预期访问或分发方式的来源。
  - 版本 33 记录了全部现有试点条目的版次、练习范围、主题、语体与授权条款，入门包与扩展包搭载相同的课程与作品正文。试点清单（`resources/README.md`）
  - 韩语入门库包含一篇原创敬语日常对话，配有中文、英语与日语参考文本，与日语原文作品及英语公版示例共同构成试点内容。
  - 语言包版本 18 新增两篇连续的 VOA 1 级对话，附带完整分角色文本、中文参考译文与发布方原声对话录音，“发现”页将两者归于同一课程来源下。试点评审与录音溯源（`resources/README.md`）
  - 发布版 29 在同一来源与课程序列中新增第 3 篇 VOA 课程，其电话对话围绕同一场景扩展了拨错电话致歉、地址与指路练习。试点评审与录音溯源（`resources/README.md`）
  - 发布版 30 新增第 4 篇 VOA 课程，附带发布方完整对话与原声录音，通过日常物品的轻松问答将练习从自我介绍、指路与电话交流进一步拓展。试点评审与录音溯源（`resources/README.md`）
  - 发布版 33 新增第 5 课，包含 20 个公开练习单元、对齐的简体中文参考译文与 VOA 原声对话录音。两套原生 Linux 客户端均已在两种布局和独立练习会话下验证了从第 4 课衔接至第 5 课的体验。[r33 版 VOA 第 5 课试点](../../verification/draft-linux/README.md#voa-lesson-5-with-r33)
  - 版本 34 新增一篇关于图书馆借还书的原创韩语课程，沿用相同的三语参考与现有合成语音路径，首篇课程继续保留在其原始版本下。韩语序列（`resources/README.md`）
  - 版本 35 新增第 6 篇连续 VOA 对话，其 49 个练习句子保留了原始说话人轮次、4 条地点提问与方位笔记以及原声对话录音。VOA 第 6 课（`resources/README.md`）
  - 版本 36 新增一组原创日语咖啡馆场景系列（堂食点单与外带点单），附带对齐参考译文、精确语法锚点与本地合成音频。两套 Linux 浏览器前端均已验证该两课连贯路线。日语咖啡馆系列（`resources/README.md`）
  - 学习与回顾视图均保留原文说话人轮次：当前句与高亮句会在话语旁显示说话人，Web 端课文区域可将较长轮次在阅读栏内自然折行。[对话轮次验证](../../verification/draft-linux/README.md#speaker-turns-in-study-and-review)
- [ ] 逐条核查文本准确性、语境连贯性、难度适用性与语体风格；对于依赖音频的对话内容，将原声录音与文字稿或同语种字幕逐一比对。
  - 英语试点记录了语体、课程顺序以及公开阅读文字稿与实际口语朗读之间的差异。初级英语对话（`resources/README.md`）
- [ ] 借助本地模型辅助生成所选课文的摘要、译文与有依据支撑的讲解，同时将原始学习材料本身的质量与这些生成的学习辅助内容分开评估。
  - 英语试点将本地讲解与节选摘要分别评估：0.5B 模型准确复述了两条锚定原文的笔记，而节选摘要及其中文译文的质量仍有待提升。[本地模型检查](../../verification/draft-linux/README.md#bundled-english-dialogues)
  - 第 3 课节选验证在生成概览及其中文译文中均完整保留了两个电话号码，但某条语境单词讲解误判了第二人称代词的指代对象。[第 3 课模型观察](../../verification/draft-linux/README.md#bundled-english-dialogues)
  - 第 4 课完整对话验证了分块概览生成与翻译流程。首轮运行漏掉了找笔情节，英语综合跟进版则在保留精确引用的前提下补全了事件结果与咖啡邀约。[模型评估](../../verification/draft-linux/README.md#bundled-english-dialogues)
- [ ] 测试学习者能否顺利找到合适的首篇课文以及连贯的下一篇内容，并以难度、主题与语体维度的缺口指导下一轮选材与审校。
  - 回顾页依据语言包定义的课程顺序推荐下一篇 VOA 课程，并在从下一课概览返回时保持已完成课程可继续访问。[完成与回顾](../architecture/runtime-and-language-packs.md#completion-and-review) · [Web 与 Flutter 验证](../../verification/draft-linux/README.md#continuing-to-the-next-lesson)
  - 版本 29 在“发现”页中集中展示全部三篇初级对话；两套草案前端均已验证课程顺序以及从第 2 课回顾衔接至第 3 课练习的流程。[课程验证](../../verification/draft-linux/README.md#continuing-to-the-next-lesson)
  - 版本 30 在同一课程筛选下验证了第 4 篇对话，并在两套 Linux 前端及两种布局中验证了从第 3 课回顾开启全新第 4 课练习会话的流程。[课程验证](../../verification/draft-linux/README.md#continuing-to-the-next-lesson)

## 延后阶段：知识复习、收藏与笔记

目标：在核心文章解析与复习流程就绪后，复用稳定的单词、表达与语法身份标识。[知识图谱与个人复习设计](../subsystems/knowledge-graph-and-notes.md)

- [x] 新增分组文章回顾、持久化的收藏快照与学习笔记，以及带空间估算的限定范围解析清理。[草案文章回顾与个人收藏](../architecture/runtime-and-language-packs.md#favorites-and-study-notes)
  - 共享引擎强制执行单篇与档案级缓存预算，逐步淘汰闲置细节，并汇报因预算回收的原文出现来源。[缓存保留策略](../architecture/storage-and-backup.md#6-optional-knowledge-index-and-durable-saved-items)
  - 引擎会在空闲维护期间将空闲 SQLite 页面归还给文件系统；占用空间发生变化时，两套前端会自动刷新已打开的存储清单。[存储统计](../architecture/storage-and-backup.md#7-storage-inventory-and-size-accounting) · [压缩验证](../../verification/draft-linux/README.md#article-cache-actions)
- [x] 支持浏览已学语言要素，并跨已学文章版本关联经核验的单词与语法出现位置。[草案出现位置协议](../architecture/engine-protocol.md#7-optional-knowledge-review-personal-records-and-cleanup)
  - “语言要素”支持按词性、地名与精确日语表达词义筛选单词。两种范围均支持固定表达及课程/考试级别筛选，并可直接从筛选结果打开相同的锁定原句。[分组依据](../subsystems/knowledge-graph-and-notes.md#2-grouping-and-navigation)
  - 单词分组控件依据当前已安装轨道的词典证据动态构建；两种范围保持一致的选项集，即使组合筛选无结果也不改变选项。旧版语言包沿用其内置分级与精确日语词义映射。[语言要素协议](../architecture/engine-protocol.md#7-optional-knowledge-review-personal-records-and-cleanup) · [Web 与 Flutter 验证](../../verification/draft-linux/README.md#word-groups-supported-by-the-installed-pack)
  - 单词与语法列表支持将全部匹配结果按原文顺序、日语词读音或书写形式排序，且跨页翻阅时始终保留精确原句链接。[要素排序](../architecture/engine-protocol.md#7-optional-knowledge-review-personal-records-and-cleanup)
  - “语言要素”与“收藏”会识别来源已被清除的范围，并在页面过期时从头刷新；“本篇”列表支持就地恢复所选类别。[覆盖范围协议](../architecture/engine-protocol.md#7-optional-knowledge-review-personal-records-and-cleanup)
  - “单词详情”与“语言要素”均展示实证词形、锁定打字提示以及精确词典分级；已保存的单词快照可保留该词形及其带配置标签的提示。[分组与要素详情](../subsystems/knowledge-graph-and-notes.md#2-grouping-and-navigation)
- [x] 在关联列表中展示经过策展的日语和韩语语法关系及其依据。[关系规则](../subsystems/knowledge-graph-and-notes.md#3-relationship-rules)
- [x] 使用有来源依据的词汇与构式关系扩展关系目录，保持图谱索引与模型辅助拓展为可选项。
  - 公开构式目录第 3 版借助精确的 Irodori 说明将礼貌表达 `〜てください` 与口语升调疑问 `〜てくれる？` 关联起来，两套 r33 版本均可将这两种构式解析至原始跨度。[日语请求表达对照验证](../../verification/draft-linux/README.md#published-japanese-action-request-contrast)
  - 韩语目录通过两条公开关联将普通否定与“不能”及“禁止”加以对照，回顾页可直接打开每条关联项对应的原句。[韩语关系](../subsystems/knowledge-graph-and-notes.md#3-relationship-rules)
  - 语言包版本 8 在两套单词详情视图中均展示了分词义的 JMdict 书写形式以及 KRDict 活用形式、近义词与反义词。[来源限制与关系覆盖](../subsystems/knowledge-graph-and-notes.md#3-relationship-rules)
  - 语言包版本 15 新增精确的 JMdict 词典参照词与反义词，以及发布方收录的韩语语体、缩略形、原形与拟声拟态变体关系。学习者可从“单词详情”、“语言要素”及收藏卡片顺着公开词义链接跳转。[来源规则](../subsystems/knowledge-graph-and-notes.md#3-relationship-rules)
  - 语言包版本 20 搭载带有来源字段位置的 ECDICT 活用形式及每条释义兼容的词性信息。[来源规则](../subsystems/knowledge-graph-and-notes.md#3-relationship-rules)
  - 语言包版本 25 为英语“单词详情”补充了 Princeton WordNet 3.1 释义，展开某条英文释义即可查看带有精确条目键的有据同义词、反义词与派生词。[WordNet 来源与规则](../subsystems/knowledge-graph-and-notes.md#3-relationship-rules)
  - “语言要素”可打开关联词典词义并展示该关系的来源位置；两套日语参考语言均支持经审核的 Irodori 指示词家族。[相关表达验证](../../verification/draft-linux/README.md#related-expressions)
  - 关联词典单词在尚未出现于任何原句之前即可支持收藏与条目级笔记；保存的快照可随备份迁移，并与后续出现的原文共享同一身份标识。[收藏与学习笔记验证](../../verification/draft-linux/README.md#favorites-and-study-notes)
  - 可在“文章解读”中暂停跨篇复习；两套前端会继续保持本篇、公开关系与个人记录可用，该设置跨重启与便携备份持久生效。[知识复习与存储](../subsystems/knowledge-graph-and-notes.md#4-storage-cleanup-and-regeneration)
  - 有来源支撑的语法支持在锁定文章范围内显式触发本地模型对照分析。两套前端均会将模型建议与公开关系明确区分，并可直接打开精确原句。[关系规则](../subsystems/knowledge-graph-and-notes.md#3-relationship-rules)
- [x] 在关联列表与筛选器于两种屏幕形态下均正常工作后，评估关系图谱可视化方案。
  - 两套草案前端均在列表旁提供直接公开关联的关系图视图。Linux 竖屏与宽屏检查均已验证点击单词和语法节点可跳转至既有详情并返回。[关系图评估](../../verification/draft-linux/README.md#relationship-graph)

验收标准：在两篇文章之间找到同一个经过验证的词义并分别打开对应原文。在缓存精简、清除全部解析结果、应用重启以及便携恢复后，仍完整保留收藏、笔记与当前练习进度。在需要时基于可用数据源重新生成派生结果，且不静默回填已清除的范围。
