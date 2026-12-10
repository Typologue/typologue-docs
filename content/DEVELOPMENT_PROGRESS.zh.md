# Typologue 开发进度

更新于 2026-12-10 14:42 中国标准时间（UTC+8）。稳定化候选版 `v0.1.5-rc.8` 已于 12 月 9 日 23:36 按期达成截止节点。RC9 于 00:05 完成，RC10 于 00:55 完成，RC11 于 01:44 完成，RC12 于 02:17 完成，RC13 于 13:10 完成，包含六个发行包的 `v0.1.5-rc.14`（`4a6edf6`）已于 12 月 10 日完成。RC14 搭载 r37 入门包（1,074 份已校验载荷），内置完整的日语宽容罗马音规则（`romaji/japanese-romaji.json`）、扩展后的物理单位译文校验，以及覆盖 Web 与 Flutter 双前端的全量阅读排版与布局打磨（行尾标点聚类避头尾、空注音轨道折叠、零撑高对话说话人间距、全宽均衡的练习卡片与等高发现卡片、内联设置行、无边框个人页标签栏，以及统一的 Flutter 浅色/深色输入框、按钮与开关主题）。RC14 全部六个发行包（4 个 Linux 包 + 2 个 Android ARM64 APK）均已通过汇总 `SHA256SUMS` 校验、零警告 `npm test`（`source-suite.log`）、Jammy glibc 2.35 ELF 检查、两个打包浏览器前端上的真实 Chrome 158 宽容罗马音与排版几何端到端测试，以及 Android 16 KiB 页对齐 / v2 签名 / SQLite / 1,074 份载荷静态合格检查。[截止时间节点](HANDOFF.md#candidate-015-rc8) · [RC14 检查点](HANDOFF.md#candidate-015-rc14) · [阅读排版打磨](verification/draft-linux/README.md#reading-typography-and-cross-frontend-visual-polish) · [Android RC14 验证](verification/android.md#stabilization-candidate-015-rc14)

当前草案包含以下三项词汇检索修复。RC2 分析检查在送入模型的候选集合中命中了 4/4 个预期语法结构与 1/4 个预期词汇释义，并复现了韩语“购买”、日语“挂断电话”与英语“预订”的词典检索缺口。目前草案已通过已安装的语法证据解析该韩语连接成分，并保留早期学习的原文链接；同时恢复了同读音条目下的 JMdict 发布方原始排序，并将该电话相关动词纳入模型候选预算，原有精确日语链接依然可正常打开。重新编译的 r32 入门包和扩展包在保留规范释义的同时索引了 ECDICT 拼写变形。两套草案客户端均已验证预订与不规则动词变形，原有四个词汇目标现已在基础引擎中全部可用。[语境质量检查](verification/contextual-linux-quality.md)

RC5 源码 `npm test` 通过了 24 项 Node 测试与 242 项 Rust 测试，跳过 23 项可选测试；Rust 格式化检查、TypeScript 类型检查与 Flutter 静态分析均已通过。针对 r31 日语和韩语的专项检查也已显式执行。[词汇质量证据](verification/contextual-linux-quality.md)

RC6 源码测试套件通过了 24 项 Node 测试与 246 项 Rust 测试，跳过 23 项可选测试，同时通过了 Rust 格式化检查、TypeScript 检查与 Flutter 静态分析。[RC6 验证](HANDOFF.md#candidate-015-rc6)

`v0.1.5-rc.7` 源码通过了 24 项 Node 测试与 248 项 Rust 测试，跳过 23 项可选测试，同时通过了 Rust 格式化检查、TypeScript 检查与 Flutter 静态分析。两个发行版浏览器守护进程均通过了带原文链接的日语与韩语查词；精确 Web 发行版守护进程还通过本地 Qwen3 4B 选中并缓存了英语许可情态助动词。[RC7 检查点](HANDOFF.md#candidate-015-rc7)

干净源码的 `v0.1.5-rc.8` 通过了 24 项 Node 测试与 249 项 Rust 测试，跳过 24 项可选测试，同时通过了 Rust 格式化、TypeScript 与 Flutter 静态分析。两款浏览器分别重启了两个打包前端并准确保留了练习检查点；两次 Jammy 加载器运行均完整保留了 EPUB 原文数据；精确归档的 Web 守护进程替换了 RC7 保存的一条无效速度译文。[RC8 检查点](HANDOFF.md#candidate-015-rc8)

干净源码的 `v0.1.5-rc.9` 通过了 24 项 Node 测试与 250 项 Rust 测试，跳过 24 项可选用例，同时通过了 Rust 格式化、TypeScript 与 Flutter 静态分析。两个原生 Linux 前端通过了三条默认语轨、独立韩语练习以及延迟保存排序检查。两个浏览器压缩包在 Chrome 和 Firefox 重启后均完整保留检查点，并在双布局下完成了 r34 后续课程。精确 Web 压缩包拦截了 RC8 缓存的错误“星期三”译文，并在重试后缓存了正确的“星期二”；真实 Qwen3 在两种语言中均以“星期二”完成了同一课程。Android 安装包均通过了静态检查。[RC9 检查点](HANDOFF.md#candidate-015-rc9)

干净的 `v0.1.5-rc.10` 标签通过了 24 项 Node 测试与 251 项 Rust 测试，跳过 25 项可选用例，同时通过了格式化、TypeScript 与 Flutter 静态分析。两个原生 Linux 构建均使用了精确的 r35 录音。精确浏览器 Web 构建通过了实际 Chrome 200% 缩放下的键盘焦点测试以及显式星期周次缓存升级测试。原生与浏览器 Flutter 检查均验证了当前前端。早期原生课文概览自动化测试在窗口缩放后使用了过期坐标，响应式与仅宽屏回放现已全部通过。[RC10 检查点](HANDOFF.md#candidate-015-rc10)

r33 语言包将 VOA 入门试点扩展至第 5 课，附带官方录音与对齐中文参考译文。两个 RC3 Linux 应用均离线使用 r33 从第 4 课无缝打开第 5 课并保持各自独立的练习会话。学习者评估与最终听感审校仍有待完成。[第 5 课验证](verification/draft-linux/README.md#voa-lesson-5-with-r33)

经校验的 r34 入门包与扩展包收录了韩语原创课程 *책을 빌려요*。两者均通过全部载荷哈希校验，且精确 RC8 守护进程在三条参考语轨上验证了从 r33 升级时的检查点延续性。两个 RC7 编译前端在宽屏与竖屏下完整走完了真实入门包路径，共完成 106 次按键且零错误。Linux 已安装语音合成了全部五句新台词及摘要。两个 RC8 Debian 安装包通过 GTK 安装了真实 r34 入门包、重启激活、回退至 r33 并移除了未激活的 r34 副本，同时保持同一个韩语检查点不变。韩语系列课程（`typologue-resources: README.md#revision-34-korean-library-sequence`） · [发行包与界面检查](verification/draft-linux/README.md#korean-library-course-with-r34)

两份 r35 资源压缩包均通过校验和检查以及精确 RC9 引擎的 r34 升级回放。它们新增了包含 49 个练习句子、四条锚定注释与原始 MP3 的 VOA 第 6 课。早先 435 键的第 5 课检查点与独立的 776 键第 6 课检查点在重启后均零误差保留。两个精确 RC9 Linux 前端使用真实 r35 入门包覆盖在双布局中打开了新课程，播放了原始音频片段，并在点击返回时暂停播放而不改变练习进度。源码测试套件通过了 24 项 Node 测试与 251 项 Rust 测试，跳过 25 项可选用例，同时通过格式化、TypeScript 与 Flutter 静态分析。[VOA 第 6 课验证](verification/draft-linux/README.md#voa-lesson-6-with-r35)

两个精确 RC9 Debian 应用还通过 GTK 安装了已发布的 r35 入门包。普通导入预览与更新预览均完成取消并重新打开，全部 1,008 份已安装载荷均与清单匹配，重启后顺利呈现第 6 课。两者随后均切回内置 r34 并卸载了未激活的 r35 副本；暂停中的 `hell` 检查点、输入计划、会话、SQLite 检查点字节及原始压缩包均保持精确不变。[原生 r35 安装](verification/draft-linux/README.md#voa-lesson-6-with-r35)

RC10 之后的草案会将已有人工编撰的语法注释及其精确锚定跨度提供给模型。RC9 真实的 r35 第 6 课提示词遗漏了全部四处人工编撰语法出现位置。受控草案回放仅重新生成了这四条缓存，在语法回顾中返回了全部四条锚定注释，并带着原始打字状态重新打开。完整的 49 句课文超出文档规定的 48 句整篇推理上限，但人工编撰的课文概览依然可用。[语境语法验证](verification/contextual-linux-quality.md#authored-grammar-in-voa-lesson-6)

真实 Qwen3 4B 选中并缓存了 r35 中全部四处人工编撰语法锚点，但其注释仅以概括方式描述了语法结构。临时提示词对比测试同样给出了泛化说明，下一轮语义评审仍需补充紧贴具体话语的讲解。该草案通过了 24 项 Node 测试与 252 项 Rust 测试，跳过 25 项可选用例，同时通过格式化、TypeScript 与 Flutter 静态分析。[语境语法验证](verification/contextual-linux-quality.md#authored-grammar-in-voa-lesson-6)

带有明确说话人区分的简短韩语对话现在会要求本地模型概括对话目的、回应与结果，并引用支撑话轮。在新的图书馆测试夹具中，Qwen3 4B 在韩语课文概览里保留了借书请求、借书证与星期二截止期限；最初生成的英文参考译文将星期二错改成了星期三。修订后的提示词使用对话专用缓存键，而旧的无说话人标记韩语文章缓存通过了同配置对照测试。后续修复进一步对生成译文中文字拼写的星期名称进行了校验。真实 r34 入门包上的 Qwen3 重跑在双语中均保留了星期二，并精确重新打开了结果。[韩语对话模型对比](verification/phase3-qwen25-linux.md#short-korean-dialogue-overviews) · [文字星期校验](verification/phase3-qwen25-linux.md#written-weekdays-in-generated-translations)

RC9 之后的草案为日语精确动宾搭配 `道を聞く` 优先排序发布方标注的“询问”释义。两个真实 r34 版本均匹配英文与简体中文基础卡片、稳定的打字与原文锚点，以及未发生变化的控件；此前的日语锁门测试夹具也继续通过。真实 Qwen3 首先收到了该优先释义且未做词义选择；格式异常的生成英文注释被拦截，而就绪的基础证据无需重新推理即可直接重新打开。源码测试套件通过了 24 项 Node 测试与 250 项 Rust 测试，跳过 25 项可选用例，同时通过格式化、TypeScript 与 Flutter 静态分析；新增可选回归测试在两个版本上均单独通过。[日语问路释义证据](verification/contextual-linux-quality.md#published-japanese-directions-sense)

精确 RC9 原生 Web 与 Flutter 在 360 × 740 视口下验证了语法区域。键入字符会将当前活动按键重新拉回视口，独立滚动的语法列表会保留当前条目，从原句返回后仍回到该条目；推进到下一句时语法列表会重置。烟雾测试驱动现在会在测量卡片和点击“打开原句”操作前同时滚动内外层区域。大字号与真机运行仍有待验证。[最小窗口验证](verification/draft-linux/README.md#scrollable-grammar-in-standard-study)

实际 Chrome 标签页 200% 缩放暴露出 RC9 Web 语法定位条会被固定导航栏遮挡的问题。重建后的 Web 界面在窄屏标准学习模式下为浏览器原生焦点滚动预留了导航栏高度；按 Enter 与返回可跳转至原句并恢复同一个完全可见的定位条。两套前端测试在 320 CSS 像素宽度下均保留了会话，并将 `wag` 推进至 `waga`。Flutter 则通过 PageDown 与 Tab 到达屏外控件。操作系统文本缩放与物理真机仍有待验证。[浏览器缩放验证](verification/draft-linux/README.md#standard-study-at-200-percent-browser-zoom)

原生 Flutter 课文概览烟雾测试现在会在窗口调整大小后等待渲染布局稳定再定位控件。此前失败的 RC10 测试在宽屏控件移位后仍发送了旧紧凑布局的坐标。四次精确原生重跑均点击到了当前控件，并通过了课文概览与延迟保存检查。Flutter 浏览器压缩包也在 Chrome 双布局及 Firefox 宽屏下复现通过了暂留保存检查。[缩放追踪](verification/draft-linux/README.md#native-flutter-overview-after-resize)

精确 RC10 Web 压缩包守护进程配合经校验的 r35 扩展包刷新了 36 条 BBC World 预览并导入了一篇当期新闻。在全新 Linux 网络命名空间中重新打开已保存版本后，全部 15 个句子与 2,398 个计划按键均零错误完成。第二个离线守护进程恢复了完全一致的原文摘要与已完成检查点。早先的 26 句运行另行提供了 Linux 前端、词典与本地翻译证据。[离线资讯源运行](verification/draft-linux/README.md#public-feed-articles-offline)

RC10 之后的前端在离开原句页面时会停止个人记录中的句子朗读播放。两个精确 RC10 浏览器界面此前在点击返回后仍会让音频片段继续播放。已交付的两个 RC11 原生与浏览器前端在 430 与 1,320 像素宽度下均能在播放完成前暂停真实音频片段、恢复触发源焦点，并保留练习检查点。当已发起请求的课文概览替换掉原句页面时，Flutter 还会丢弃滞留的音频响应。完整 Web 个人页回放已通过。RC11 标签通过了 24 项 Node 测试与 252 项 Rust 测试，跳过 25 项可选用例，同时通过 Rust 格式化、TypeScript 与 Flutter 静态分析。[已保存原句播放生命周期](verification/draft-linux/README.md#saved-source-playback-lifecycle)

由于 RC10 的语义矩形可能残留过时的滚动变换，Flutter 个人页烟雾测试现在改为直接比对紧凑浏览器原句视口的绘制画面。两次采集的紧凑布局往返均精确恢复了画面与键盘焦点。宽屏烟雾测试现在直接测量可见的已保存笔记及其编辑控件；原先 80 像素的内缩偏移超出了实际可滚动范围。精确 Flutter 浏览器压缩包与 Debian 安装包均通过了定向宽屏回放。一次合并的精确 RC10 浏览器运行触达了新增音频断言并复现了旧播放缺陷；草案首次合并响应式运行则在笔记页保存笔记后另行出现超时。[Flutter 个人页返回几何证据](verification/draft-linux/README.md#flutter-personal-return-geometry)

RC11 之后的 Flutter 草案解决了浏览器中已聚焦语义文本域在编辑策略挂载前收到真实输入时，新个人笔记首几个字符丢失的问题。修复逻辑仅在同一个活动输入框被回滚且控制器尚未收到输入时恢复精确的早期文本。重建后的浏览器界面在双布局与完整宽屏个人路径下均完整保留了锚定笔记；直接输入、Unicode 粘贴、日语输入法组合、选区替换、最大长度限制与编辑器重新挂载均已通过。原生安装包的合格验收仍有待完成。[笔记输入验证](verification/draft-linux/README.md#early-flutter-note-input)

RC12（`v0.1.5-rc.12`，干净提交 `c5c373f`）在全部四个 Linux 与两个 Android 目标上打包了 Flutter 笔记编辑器恢复修复、限定作用域的日语对话概览，以及内置 r36 入门包。源码门禁通过了 24 项 Node 测试与 253 项 Rust 测试，跳过 25 项可选用例，同时通过 Rust 格式化、TypeScript 检查与 Flutter 静态分析。原生 Debian 与浏览器 Flutter 包通过了宽屏、紧凑与完整个人页早期笔记输入检查，两个浏览器压缩包验证了日语咖啡馆课程衔接与 Qwen3 对话概览迁移，两个 Android ARM64 APK 均通过了静态合格检查。[RC12 检查点](HANDOFF.md#candidate-015-rc12)

独立的 Kokoro `jf_alpha` 日语试听实验使用 Open JTalk 音素化器生成了选定的八条句子与单词样本。日语专用 ReazonSpeech 识别器完整还原了全部八条朗读文本，包括《我是猫》（*I Am a Cat*）的锚定读音以及路线图富士山例句中的地名。Whisper tiny 在其中数条录音及部分对照样本上出现偏差，而替代方案 Cutlet 音素化器改变了锚定读音。应用内语音加载、物理真机与独立听感审校仍有待完成。[日语神经语音试听](verification/draft-linux/README.md#kokoro-japanese-audition)

r36 两版资源包新增了两篇原创日语咖啡馆对话，同时完整保留了此前所有音频。RC11 Web 守护进程在两条日语参考语轨下分别以 165 键和 145 键零错误完成了第一课与第二课；重载后完整保留了原有未完成进度与两个已完成检查点。两个精确 RC11 浏览器界面在 430 与 1,320 CSS 像素下顺利衔接课程序列，播放了精确的下一课 WAV 音频，并在开启新课时保留上一课的完成状态。真实 Qwen3 保留了两杯咖啡的数量以及堂食或外带选择，但在日语概览中遗漏了明确的茶饮量词，并臆测添加了“已开始制作”的无依据内容。[日语咖啡馆课程验证](verification/draft-linux/README.md#japanese-cafe-course-with-r36)

两个 RC11 Debian 应用均通过 GTK 安装了精确的 r36 入门包，重启激活并核验了全部 1,073 份已安装哈希；两者均重新打开了两篇咖啡馆课文概览并匹配了已安装的 WAV 文件。切回内置 r35 并卸载未激活的 r36 后，相同的 `hell` 检查点、输入计划、存储检查点字节、活跃记录与原始压缩包均完整保留。[原生 r36 安装与回滚](verification/draft-linux/README.md#japanese-cafe-course-with-r36)

富士山路线图标准中给出的单条日语例句在 430 与 1,320 像素宽度下均通过了两个精确 RC11 Chrome 前端验证。同一会话展示了锚定假名、输入两键后正常推进、通过 Alt+S 播放了本地 2.826 秒 WAV 音频，并零错误完成 38 次按键。完整出版方文章与 Android 竖屏回放仍有待完成。[路线图例句回放](verification/draft-linux/README.md#roadmap-fuji-sentence)

RC11 之后的草案将新的摘要提示词限定用于带明确说话人区分的简短日语对话。在同一配置下，重新生成的两篇咖啡馆课文概览及其参考译文完整保留了“堂食一杯热茶”和“外带两杯冰咖啡”，并去除了臆测的制作步骤。无说话人标记的日语对照文章保留了原有概览，三个练习检查点均保持精确；两条生成结果无需重新推理即可直接重新打开。该草案通过了 24 项 Node 测试与 253 项 Rust 测试，跳过 25 项可选用例，同时通过格式化、TypeScript 与 Flutter 静态分析。语体审校与真机延迟仍有待评估。[日语对话模型回放](verification/phase3-qwen25-linux.md#short-japanese-dialogue-overviews)

RC9 之后的译文校验现在会拒绝在保留星期名称的前提下出现矛盾的显式周次修饰。受控 RC9 结果曾将韩语“下周二”改译为“上周二”，并在一个英语句子中对调了两个日期的显式周次。草案拦截了这两条缓存、拒绝了同样的错误回复、放行了忠实译文，并带着原有部分练习检查点将其重新打开。[显式周次验证](verification/phase3-qwen25-linux.md#explicit-weeks-in-generated-translations)

真实 Qwen3 4B 在三条 r34 入门包测试夹具中也准确保留了目标周次，并在重启后复用了就绪结果。后续测试覆盖了模型实际输出的显式英文措辞，包括置于星期名称之前的周次修饰语。更早的一次运行使用了不同的 CPU 亲和性设置并记录到了超时。[真实模型检查](verification/phase3-qwen25-linux.md#explicit-weeks-in-generated-translations)

六用例诊断最初在提示词中命中了 8/8 个语法候选与 3/10 个词汇释义。通过提高日语谓语优先级、将授受结构关联至带来源的释义以及修正韩语否定形检索，同一输入上的词汇候选召回率提升至 8/10；随后的韩语宾格助词与谓语预算修复将该回放进一步提升至全部 10 个词汇释义与全部 8 个语法匹配。草案现为语法注释分配了独立解码上限，并在保留已校验词义选择的同时抑制被截断或无依据的混排文字注释。在这台 Linux 主机上，一项面向 r33 的专项索引检索测试全部 1,800 次请求均保持在 5 ms 以内。[语境输出跟进](verification/contextual-linux-quality.md#bounded-contextual-notes-and-expanded-evaluation) · [r33 索引检索](verification/phase2-dictionary-linux.md#focused-r33-indexed-lookup)

日语候选分布修复与韩语否定形检索属于后续草案变更。两版 r32 均通过韩语否定、不能与禁止检索，且原文锚点与按键计划保持不变。另一项草案修复还可解析带有合法宾格助词的词典收录韩语名词，并保留精确原文单元。

路线图共有 23 项已勾选和 22 项待完成的顶层标准：阶段 1 尚有 4 项、阶段 2 尚有 6 项、阶段 3 尚有 6 项、阶段 4 尚有 2 项、精选语料试点尚有 4 项。下表逐行列出了每项标准的已有证据与待完成工作。[源路线图](design/product/roadmap.md)

带来源的关系目录标准已勾选完成。现有 JMdict、KRDict、ECDICT 与 WordNet 词汇关联现已与日语及韩语语法结构目录结合。新增的 Irodori 请求句对照在两个 r33 版本中均能打开精确出现位置，并附带引用的语体区别。两个编译版 Chromium 前端在宽屏列表与竖屏关系图中均完成了双向检索。跨篇索引与模型扩展保留为可选项。[已发布请求对照](verification/draft-linux/README.md#published-japanese-action-request-contrast) · [已发布词典链接](verification/draft-linux/README.md#published-dictionary-sense-links)

独立的文章缓存目录现在会显示总占用、每篇文章的缓存组成及作用域限定的管理操作。Chromium 在 430 与 1,320 像素宽度下配合真实守护进程、两篇已缓存文章与确定性模型夹具验证了两套客户端；全局精简与清除均完整保留了两个锚定检查点。[全部文章缓存目录](verification/draft-linux/README.md#all-article-cache-catalog)

RC4 之后的双前端现在将打字统计置于通用打字标题旁。Chrome 为每套前端验证了六种配置与布局组合，每一项均正确恢复了键盘焦点与滚动位置。冷启动的 Flutter Chromium 会话还在 430 × 820 视口下通过 Tab 将初始位于屏外的操作项滚入视口。设备级无障碍验收仍有待完成。[设置标题证据](verification/draft-linux/README.md#typing-statistics-beside-the-general-typing-heading)

RC4 之后草案生成的句子译文在生成阶段与读取缓存阶段均会保留文字拼写的英里与千米数量。实际离线 Qwen2.5 0.5B 重跑拦截了此前曾被放行的单位篡改输出；专用译文与练习检查点在重启后精确保持不变。其余单位与多语种语义准确率仍有待验证。[距离单位验证](verification/phase3-qwen25-linux.md#distance-units-in-the-post-rc4-draft)

RC7 之后的草案区分了文字拼写的英里/小时或千米/小时速度单位与距离单位。精确 RC7 守护进程曾放行一条将 `25 km/h` 错译为 `25 km` 的受控回复；新草案拦截了该结果并在同一配置中替换了旧缓存，修正后的结果与练习检查点在重新打开后保持不变。此前全部四条就绪的真实 Qwen2.5 译文均完整保留了原文。[速度单位验证](verification/phase3-qwen25-linux.md#written-speeds-in-sentence-translations)

RC12 之后的草案将句子译文单位校验扩展至米、英尺、英寸、摄氏度、华氏度、质量（克、千克、盎司）与体积（毫升、升）。受控 RC12 至草案回放零新调用复用了有效的 `2 meters` 缓存，同时拦截并修复了 `3 feet`（`3尺`）、`2 feet / 3 inches`（`2尺`/`3寸`）与 `70 degrees Fahrenheit`（`70度摄氏度`）。离线 Qwen2.5 0.5B 拦截了全部三条单位损坏输出，同时保持五条有效长度/对照用例和五条质量/体积用例（`3盎司`、`2千克`、`500毫升`、`250克`、`2 liters`）处于就绪状态；OPUS-MT 在全部保留阿拉伯数字的夹具上以零误拦截通过。[物理单位验证](verification/phase3-qwen25-linux.md#physical-length-and-temperature-units-in-sentence-translations)

RC4 之后的 Web 客户端在鼠标悬停于朗读按钮提示且键盘焦点仍位于打字区域时，会正确捕获首次 Escape 按键。Chromium 复现了 RC4 中查词浮层丢失的问题，并在同一引擎与检查点下于双宽度验证了修复序列。[专注模式验证](verification/draft-linux/README.md#focus-mode-controls)

r33 上的实际离线 4B 运行在六条额外例句中触达了全部 18 个目标候选，七条展示叠层中有五条精确匹配金标准来源与跨度。因在字符上限处截断而变短的模型注释现会被拦截，同时底层释义保持可用。新增的带来源标记过滤器在英语 `did not` 紧后位置保留了两个动词释义；真实 4B 重跑选中了预期的电话释义，并在重新打开后完整保留。扩展语义评估仍有待完成。[实际 r33 评估](verification/contextual-linux-quality.md#actual-r33-model-results-and-whitespace-at-the-note-limit) · [英语谓语重跑](verification/contextual-linux-quality.md#attested-english-verb-senses-after-do-not)

一项独立的五用例 RC6 诊断在运行离线 Qwen3 4B 前先冻结了预期答案。其提示词触达了全部三个语法目标与 3/5 个预期词汇释义，提供的全部 34 个跨度均完全精确；最终发布了 1 个预期语法结果与 0 个预期词汇选择。草案现已在两个 r33 版本中支持解析匹配的能力与不能结构里的韩语动词（包括将 `찾을` 解析为 KRDict `57320:1`）。精确输入与语法锚点保持稳定，且排序变化后的证据使用独立的缓存标识。真实 Qwen3 4B 在两个 r33 版本中均选中了修正后的释义，并在单次调用后直接重新打开各项结果。[五用例诊断](verification/contextual-linux-quality.md#independent-five-case-rc6-diagnostic) · [韩语将来定语谓词检索](verification/contextual-linux-quality.md#korean-prospective-predicates)

句首的 `May I …?` 现在会在保留两个普通词典释义的同时，将发布方 ECDICT 助动词释义提供给模型。真实 Qwen3 4B 在冻结输入中选中了 `may:2` 并解释了许可请求含义；精确原始计划与缓存结果在重新打开后均完好无损。[英语情态动词验证](verification/contextual-linux-quality.md#attested-english-permission-auxiliary)

当词典未收录助动词词条时，RC7 之后的草案会将实义动词 `do` 的释义从已验证的否定助动词位置排除。真实 r33 Qwen3 重跑在冻结的水泵例句中选中了 `work:2`，同时保留了基础 `do` 查词并精确重新打开了结果。[否定助动词验证](verification/contextual-linux-quality.md#english-do-not-and-source-attested-auxiliaries)

草案解码器现在限定每个词出现位置仅输出一个释义，同时保留彼此兼容的重叠语法与单词卡片。五条冻结的 Qwen3 4B 用例全部完成并在重新打开后保持不变；跨五条用例的全部八个预期目标均触达模型，最终发布了 1/3 个预期语法注释与 3/5 个预期词汇选择。独立的 llama.cpp 语法约束检查拒绝了全部 60 对有序互斥词对与全部 34 个重复 ID。[解码器与质量回放](verification/contextual-linux-quality.md#one-contextual-sense-per-word-occurrence)

精确 RC8 Web 压缩包复现了五用例结构测试与四线程 Qwen3 回放，全部五条就绪结果均无需重新推理即可重新打开。两线程 RC8 运行在两条日语用例上触达了配置的 60 秒时限，但仍完整保留了基础卡片；已接受的四线程结果依然命中 1/3 个标注语法目标与 3/5 个标注词汇目标。[精确 RC8 回放](verification/draft-linux/README.md#stabilization-candidate-015-rc8)

日语查词现为锚定的 `鍵をかける` 出现位置优先展示发布方关联的“锁上”释义。两个 r33 版本均返回其 JMdict 与 Tomoshi 释义，同时保留其他基础词条，且不改变无关用法的原有排序；锚定读音与按键在重启后依然精确。真实 Qwen3 在两个版本中均首先看到了正确的首个词汇候选，并发布了有依据的过去时讲解，但在两次完成运行中均未做出词汇选择。[日语锁门检索](verification/contextual-linux-quality.md#published-japanese-lock-sense)

两个 RC4 客户端在收到延迟成功的响应后都可能丢失排队输入与暂停状态；RC5 改为等待现有队列排空。在首个提交响应被延迟 1.25 秒后，两个原生 Linux 应用及 Chrome、Firefox 中的两个浏览器压缩包均保持了相同的暂停会话与 `waga` 光标。原生 Windows、macOS 与移动端检查仍有待完成。[延迟确认回归](verification/draft-linux/README.md#late-typing-acknowledgment-during-navigation)

Flutter 在指针或键盘触发网址导入失败后（包括资讯项自动打开场景），现会将焦点定位到获取课文按钮。两个编译客户端在双宽度下均通过了受控 403 与 503 重试及来源页返回检查。通用 Flutter 竖屏烟雾测试仍保留一项既有的合成搜索输入超时。[网址重试证据](verification/draft-linux/README.md#pointer-fetch-failure-and-keyboard-retry)

RC5 之后的设置主页对齐了各语言专属组与通用打字组，并将数据与内容操作清晰分离。两套前端在三种配置与两种布局下共通过 36 次键盘往返测试，焦点与滚动恢复均精确无误。宽屏课文解读开关现与专用页面更新同一份共享设置，两款浏览器在重载与切换配置后均完整保留所选值。两张竖屏入口卡片现已与配对的每日学习量及参考语言布局一致，并保留键盘调用源焦点。物理宿主机验收仍有待完成。[管理操作](verification/draft-linux/README.md#shared-typing-and-management-actions) · [设置顶层入口](verification/draft-linux/README.md#learning-language-daily-target-and-reference-entries)

Atom 解析现会根据有效订阅源地址解析作用域内的相对 URL，并在选取公开文章网址前跳过不可用的 alternate 链接。受控 Chromium 与 59 项文章测试验证了修正后的正文内容、稳定的来源标识以及订阅源轮换后的离线重新打开。草案还会按任意元素顺序采用显式 Atom 发布日期；Chromium 确认了展示日期与轮换后的离线导入溯源信息。[Atom 验证](verification/draft-linux/README.md#atom-alternate-links-and-scoped-xml-base) · [发布日期](verification/draft-linux/README.md#atom-publication-dates)

RC5 之后的两个发现页客户端在处理延迟到达的缓存读取结果时，都会保留当前订阅源快照。Chromium 在两个旧前端上复现了旧卡片回弹问题，并在重建后的两套客户端上验证了最新标题、来源筛选与空订阅源预览行为。[刷新排序](verification/draft-linux/README.md#refreshing-while-an-older-cache-read-is-pending)

RC6 之后的草案还会忽略已被成功订阅源刷新取代的失败缓存响应。两个编译版 Chromium 客户端均保留了新的日语快照、维持了所选来源，并仅针对当前读取报告独立失败。[被取代的失败响应检查](verification/draft-linux/README.md#failure-from-a-superseded-discover-cache-read)

RC7 之后的 Web 前端还将来源列表与刷新错误限定到发起请求的发现页语言。Chromium 与干净的原生 WebKitGTK 诊断包在双宽度下暂留了真实日语响应、切换至已校验英语标题并拒绝了旧响应；精确 RC7 Web 包复现了这两项旧缺陷。当前的英语查询与刷新依然正常展示自身错误。[语言切换验证](verification/draft-linux/README.md#feed-errors-after-a-discover-language-change)

RC6 之后的 Web 草案在加载过程替换已聚焦搜索输入框时，会恢复发现页搜索框的光标位置或选区。Chromium 与精确原生 WebKitGTK 诊断包在双宽度下验证了折叠光标与反向选区；原生输入单次传输了完整网址、保留了已导入来源，并通过了冷启动 403 与 503 键盘重试。[发现页冷启动检查](verification/draft-linux/README.md#cold-discover-url-entry-in-the-rc6-web-package)

RC6 之后的两个片段选择器现在于竖屏下将单语与双语归组到作品标题下方，于宽屏下置于标题右侧。在 320、430 与 1,320 像素宽度下，两个 Chromium 客户端均可通过键盘到达模式切换、打开具名参考语言选择器，并在返回原文后释放各自独立的中英文译文视图。该界面流程结合真实 r33 引擎使用了确定性翻译提供器。[片段语言控件](verification/draft-linux/README.md#portion-language-controls)

RC7 之后的 Web 片段选择器在一次进行中的重规划响应落定后，现可将键盘焦点保留在规划偏好开关上。Chromium 与原生 WebKitGTK 在双宽度下验证了 240 字符草案从九句推进到十句再回退的过程；RC7 原生复选框每次收到响应都会丢失焦点，而 RC7 之后的原生开关既恢复了焦点，又尊重响应暂留期间用户将焦点移至返回按钮的操作。[片段规划控件](verification/draft-linux/README.md#keyboard-focus-during-portion-replanning)

两个精确 RC7 Linux 安装包均通过了 36 句归档回顾标签页与原句返回检查，并在接收新注释、保存练习进度及跳转原句往返期间完整保留了标准学习模式的语法锚点。原生测试夹具现支持直接进入精读页面，并在返回后相对于页头测量 Flutter 可见卡片位置。[回顾标签页检查](verification/draft-linux/README.md#passage-review-tab-positions) · [语法锚点回放](verification/draft-linux/README.md#scrollable-grammar-in-standard-study)

RC8 之后，Web 单词详情页会就地更新个人记录证据与收藏控件。原生 WebKitGTK 在按下生词按钮期间释放了真实暂留响应；双宽度下均维持了同一控件并仅保存一次移除操作，竖屏下拖出控件范围则取消了操作。原生个人记录与词形变化元数据检查均已通过。[生词控件回放](verification/draft-linux/README.md#unfamiliar-word-control-during-personal-evidence-loading)

Web 参考语言与片段选择现在使用本地 Material Icons 承担排序、移除与边界微调操作。Chromium 在 320、430 与 1,320 像素下验证了本地化名称、44 像素触控目标与键盘操作。[参考语言与片段控件](verification/draft-linux/README.md#reference-and-portion-action-icons)

草案在事务结束时会显式释放模型注册表锁。回执恢复回归测试持有重复描述符并在旧来源上复现了虚假忙碌响应；修复后的引擎在活跃事务期间仍正确返回忙碌，并在事务关闭后立即恢复精确的待处理回执。[模型回执恢复](verification/draft-linux/README.md#model-receipt-lock-recovery)

Web 参考语言现在将全局顺序继承渲染为开关；键盘激活可保留焦点，并相应启用或禁用自定义参考语言字段。Chromium 在全部三种宽度下跨重载验证了已保存的日语配置与继承设置。此前完整的 RC5 后套件通过了 24 项 Node 测试与 246 项 Rust 测试，跳过 23 项可选用例，同时通过 Rust 格式化、TypeScript 与 Flutter 静态分析。[参考语言控件](verification/draft-linux/README.md#reference-and-portion-action-icons)

## 各平台状态

| 目标平台 | 已有证据 | 待完成验收 |
| --- | --- | --- |
| Linux x86-64 | RC10 验证了原生 `ja-zh-CN`、`ja-en`、`en-zh-CN` 以及独立的 `ko-zh-CN` 运行，涵盖延迟导航与真实 VOA 第 6 课音频播放。两个浏览器压缩包在 Chrome 和 Firefox 中恢复了检查点并通过 Jammy EPUB 测试。早期原生安装包保留了专注模式、收藏、缓存恢复以及 GTK 语言包与模型导入证据。[候选版检查](verification/draft-linux/README.md#stabilization-candidate-015-rc10) | 在候选发行包上重跑其余语音、翻译与 LLM 资源提供器状态，并在代表性硬件上实测完整的设计性能与模型质量门禁。 |
| Windows | Windows x86-64 守护进程与启动器已在 Wine 下运行；两套界面均从 Linux Chrome 与 Firefox 驱动了 Windows 守护进程。独立翻译与 Sherpa-ONNX 同样具备 Windows 引擎的 Wine 验证证据。[压缩包检查](verification/draft-linux/README.md#windows-and-macos-browser-archives) · [翻译宿主](verification/draft-linux/README.md#desktop-translation-hosts) · [语音宿主](verification/draft-linux/README.md#desktop-neural-voice-hosts) | 在真实 Windows 上使用原生 Chrome 与 Firefox 实测两个打包原生应用与浏览器压缩包；验证原生文件选择、回收站行为、语音朗读、备份、资源更新与续练恢复。 |
| macOS | Apple Silicon 浏览器压缩包已完成链接与结构检验；原生应用与引擎具备翻译与神经语音的交叉构建及链接证据。[压缩包检查](verification/draft-linux/README.md#windows-and-macos-browser-archives) · [翻译宿主](verification/draft-linux/README.md#desktop-translation-hosts) · [语音宿主](verification/draft-linux/README.md#desktop-neural-voice-hosts) | 在 macOS 上构建并启动，覆盖受支持的芯片架构与两套前端；验证原生 Chrome 与 Firefox、文件面板与废纸篓、系统与神经语音播放、备份以及离线翻译。 |
| Android | RC7 Web 与 Flutter ARM64 APK 通过了调试签名延续性、对齐与载荷校验。更早的模拟器证据覆盖了 Web 精读、EPUB、订阅源抓取、原生备份与语言包管理、短句独立翻译，以及韩语音素化器与语音导入评审。[候选产物](HANDOFF.md#candidate-015-rc7) · [Android 验证](verification/android.md#stabilization-candidate-015-rc7) | 为 Flutter 配备可用的新版 WebView，并在受支持真机上验证完整精读、文件重试、已安装系统语音、持续模型负载、真实英语与韩语神经语音播放，以及原位发行版更新。 |
| iOS 与 iPadOS | Linux 交叉检查覆盖了 ARM64 真机归档、模拟器编译、原生桥接探针与模拟 Chromium 键盘响应。[iOS 验证](verification/ios.md) | 通过 Xcode 完成打包与启动；在 iPhone 与 iPad 上实测两套前端，涵盖离线冷启动、文件与废纸篓、备份、公开 HTTPS 与纯 IPv6 访问、外接实体键盘与输入法、翻译，以及生命周期切换和内存压力下的语音与推理。 |

## 尚未验收的路线图标准

| 路线图阶段 | 验收标准 | 目前已实现并验证 | 待完成验收 |
| --- | --- | --- | --- |
| 阶段 1 | 单色图标与语境朗读控件 | 全部 138 份线框图均已渲染，所描绘的 57 个播放按钮全部采用居中本地路径、匹配标题与 48 像素触控目标。两个精确 RC10 Chrome 前端在双宽度下验证了课文概览两个朗读按钮间的焦点、指针悬停与 Escape 交互；发现页、已完成片段及已保存原词朗读均具 Linux 覆盖。桌面端 Google Translate 的位置与标签参考已于 12 月 9 日复核。[朗读控件](verification/draft-linux/README.md#speaker-controls) · [发现页摘要朗读](verification/draft-linux/README.md#discover-preview-summary-speech) · [参考复核](design/product/vision-and-prd.md#30-shared-icon-and-read-aloud-design-decisions) | 在其余原生目标上审查剩余图标状态与播放表现；通过真实触控、平台无障碍工具与系统文本缩放验证无障碍名称、触控目标和视觉溢出。 |
| 阶段 1 | 即时打字状态机 | 两套界面均依据锚定按键计划在本地即时预测输入、标示误按、推进光标并展示实时指标；日语外来词按键与减弱动态效果光标行为均配有专项检查。[打字反馈](verification/draft-linux/README.md#immediate-typing-feedback) · [正文光标](verification/draft-linux/README.md#passage-caret) · [实时指标与回顾汇总](verification/draft-linux/README.md#live-typing-statistics-and-review-totals) | 在桌面实体键盘与 Android 竖屏上完整演练路线图中的精确 NHK 样本；在目标构建上检查布局与模式切换时的部分罗马音提示、高亮注音、音频及最终指标。 |
| 阶段 1 | 版本修订、输入计划、会话与可恢复检查点 | Linux 覆盖了编辑修订、排队与重放保存、具名续练、暂停、分段、归档回顾及便携恢复。候选版后修复在无改动保存时保留原版本，并在真实编辑中保持 EPUB 原文保真度。[编辑保真度](verification/draft-linux/README.md#file-edit-source-fidelity) · [批量保存](verification/draft-linux/README.md#batched-practice-saves) · [归档回顾](verification/draft-linux/README.md#earlier-practice-and-exact-archived-review) | 两个 RC7 浏览器压缩包已配合 Jammy 加载器验证修复后的修订逻辑；需在其余原生与浏览器目标上验证中断打字、版本编辑、写入重试以及精确部分输入和计数的恢复。 |
| 阶段 1 | 操作系统原生回退语音与六项完成指标 | Linux 覆盖了离线句子与单词播放、锚定日语朗读读音、概览与回顾播放及完成统计汇总。[离线语音](verification/draft-linux/README.md#offline-sentence-and-word-speech) · [完成统计汇总](verification/draft-linux/README.md#live-typing-statistics-and-review-totals) | 在其余原生宿主机上验证已安装系统语音及回退行为，并在阶段 1 目标演练中核对音频与完成指标。 |
| 阶段 2 | 发现页中的公开订阅源与可读 HTML | 已具备 RSS、Atom 与旧版 NHK JSON 解析能力；一篇实时 BBC 文章配合扩展 ECDICT 与本地翻译离线完成了全部 26 个句子。实测旧版 NHK Easy 请求返回 HTTP 401，随包注册表已将该旧源保持禁用。发现页列表、筛选及窄宽双布局均具 Linux 检查。[离线订阅源运行](verification/draft-linux/README.md#public-feed-articles-offline) · [发现页布局](verification/draft-linux/README.md#discover-cards-and-source-filter) | 在其余目标宿主机上走完从在线刷新到离线完成的全流程；采用路线图指定的合规 BBC 路径，并在重新启用已禁用的 NHK Easy 源之前评估合规替代来源。 |
| 阶段 2 | 粘贴、文件与网址导入 | Linux 验证了导入编辑器、取消与无效内容替换、Markdown、已出版 EPUB 章节标题与署名、原文自带日语注音、公开 HTML 署名、重定向去重及离线重新打开。[导入编辑器](verification/draft-linux/README.md#article-import-editor) · [EPUB](verification/draft-linux/README.md#epub-chapter-metadata) · [公开 HTML](verification/draft-linux/README.md#public-html-headline-and-byline) | 在各剩余宿主机上实测原生文件选择器、导入与精确离线续练，覆盖重定向、出版方访问限制以及保留原文件的取消流程；按实测失败按需扩展代表性 HTML 覆盖面。 |
| 阶段 2 | 日语分词与韩语输入计划 | 日语导入使用锁定版本的 Lindera IPADIC 提供精确形态分析与受支持的外来词假名；韩语导入采用面向二套式键盘（Dubeolsik）的谚文音素拆解。[日语形态分析](verification/draft-linux/README.md#imported-japanese-morphology) · [语言输入设置](verification/draft-linux/README.md#language-specific-display-and-input) | 在目标宿主机上结合已安装语言包验证混排文本、活用变形、组合输入与部分输入；对照技术栈的 IPADIC/UniDic 设计确认分词器选型及与旧版本的兼容性。 |
| 阶段 2 | 5 ms 以内的离线索引词典检索 | 优化后的 RC6 守护进程在 Linux 上跨六条语轨测试了真实 r33 入门包与扩展包；全部 9,192 次预热调用与 6 次冷启动调用均在 5 ms 内返回已校验的出版方词典数据。[RC6 基准测试](verification/phase2-dictionary-linux.md#wider-rc6-and-r33-indexed-lookup) · [按读音核验日语释义](verification/draft-linux/README.md#japanese-dictionary-senses-by-reading) | 在其余代表性原生桌面与移动设备上单独测量索引查词耗时，与语言包启动耗时及可见打字延迟区分开来。 |
| 阶段 2 | 手动及独立分发的语言包 | 两个 RC5 Linux 安装包均通过 GTK 导入了真实 r33 扩展包，完成激活、带引用的扩展包独有译文检索、回退内置包与卸载未激活副本，同时精确保留检查点。更早的 Linux 与 Android 运行覆盖了原生与词典交换校验、取消以及原文件处置结果。[r33 扩展包生命周期](verification/draft-linux/README.md#published-expanded-r33-from-the-rc5-installers) · [Android 语言包导入](verification/android.md#language-pack-import) | 在其余原生宿主机上验证该发布压缩包及受支持的文件提供器路径，包括更新、故障恢复与可选原文件移除。 |
| 阶段 2 | 专用离线翻译 | 两个 RC5 Linux 安装包均通过 GTK 安装了真实日译英 OPUS-MT，离线翻译了未缓存句子、重启后复用结果，并保护性卸载了未激活版本同时精确保留练习光标。两个本地提供器均在生成与读缓存时校验文字拼写数字。Android 有短句实测结果，Windows 有 Wine 证据，Apple 目标有交叉检查。[RC5 托管提供器生命周期](verification/draft-linux/README.md#managed-opus-mt-in-the-rc5-installers) · [数字校验](verification/phase3-qwen25-linux.md#written-numerals-in-generated-sentence-translations) · [Android 翻译](verification/android.md#dedicated-sentence-translation) · [iOS 翻译](verification/ios.md#dedicated-sentence-translation) | 在目标设备上验证更长的真实句子、各翻译方向、语义忠实度、缓存复用与已安装版本管理；依据真机实测结果敲定便携提供器选型，并记录可选 Android ML Kit 路径的处置结论。 |
| 阶段 3 | 离线资源与模型管理器 | 两个 Linux 前端覆盖了预览、哈希校验、暂存、发布、回执、激活、空间估算与清理；Android 覆盖了选定的原生选择器与导入用例。[导入进度](verification/draft-linux/README.md#resource-import-progress) · [选择器恢复](verification/draft-linux/README.md#storage-and-picker-recovery) · [Android 语言包](verification/android.md#language-pack-import) | 使用语言包、翻译模型、语音包与推理模型压缩包实测 Windows 原生选择器与回收站、macOS 原生选择器与访达废纸篓以及 iOS 文件与废纸篓；复演最新重试路径，确保失败或取消时原文件完好保留。 |
| 阶段 3 | 本地 LLM 提供器、调度器与版本缓存 | Linux 运行了真实 llama.cpp 模型，并验证了缓存结果、任务边界、暂停与恢复；移动端桥接具备编译与定向集成证据。[模型对比](verification/phase3-qwen25-linux.md) · [移动端生命周期](verification/phase3-qwen25-linux.md#mobile-analysis-pause-and-resume) | 在最低配置 Android 与 iOS 设备及一台代表性桌面机上执行既定模型对比；测量峰值内存、首字与持续延迟、打字帧耗时、发热影响、生命周期通知，以及设备负载下的恢复与任务合并表现。 |
| 阶段 3 | 作用域课文概览、译文与实时推送更新 | Linux 覆盖了缓存优先更新、订阅推送、有界分块综合、恢复、重试、原文引用以及重叠片段复用。[句子分析通知](verification/draft-linux/README.md#sentence-analysis-notifications) · [已发布概览证据](verification/phase3-qwen25-linux.md#published-overview-evidence) | 在经审校的金标准语料集（包括日语与韩语长范围文本）上评测摘要与译文质量；量化事实依据、专名、数量、否定与遗漏，并在目标构建上回放离线完成与重启流程。 |
| 阶段 3 | 语境语法与词汇 | 两个 Linux 界面均在校验通过的原文跨度叠层旁持续保留词典与基础语法；韩语语法结构已包含重叠的愿望与否定用例。[语境结果](verification/draft-linux/README.md#contextual-analysis-and-lexical-relations) · [韩语助动词结构](verification/draft-linux/README.md#korean-auxiliary-constructions) | 在必需的经审校日语、韩语与英语例句（含重叠匹配与歧义释义）上测量候选召回率、采纳结果精确率、跨度合法性与讲解质量；在真机上确认前台优先级与缓存复用。 |
| 阶段 3 | 课文概览、可滚动语法与可筛选回顾 | Linux 覆盖了双布局、锚定回顾、来源筛选、已保存读音与专注模式。[精读语法](verification/draft-linux/README.md#scrollable-grammar-in-standard-study) · [回顾标签页](verification/draft-linux/README.md#passage-review-tab-positions) · [锚定日语读音](verification/draft-linux/README.md#japanese-readings-in-overview-and-review) | 在目标构建上复现完整离线练习与回顾验收，覆盖就绪、等待与失败状态转换，并核对相关导航、焦点及滚动行为与配对线框图完全一致。 |
| 阶段 3 | 神经语音与对照翻译对比 | Linux 与 Wine 验证了 Sherpa 版本管理与播放；韩语发行包具备 Linux PCM 与 Android 音素化器证据以及 iOS 原生链接；Kokoro `jf_alpha` 与 Open JTalk 在独立 CPU 探针中借助日语专用识别器通过了八条日语自动识别样本。Linux 对比了专用翻译器与共用 Qwen 分档模型。[日语试听](verification/draft-linux/README.md#kokoro-japanese-audition) · [移动端韩语语音证据](verification/android.md#korean-espeak-frontend) · [翻译对比](verification/phase3-qwen25-linux.md#dedicated-and-shared-sentence-translation) | 完成独立听感评审、支持应用内精读播放的兼容日语语音发行包，以及其余目标宿主机上的原生选择器与更新验证；结合真机实测与质量阈值复现对照翻译对比。 |
| 阶段 4 | 外接实体键盘与软键盘抑制 | Android 11 Web 覆盖了触控重新唤起及标准学习模式与专注模式下的硬件键盘打字；iOS 具备桥接编译与模拟 Chromium 键盘检查。[Android 键盘](verification/android.md#study-keyboard) · [iOS 键盘](verification/ios.md#study-keyboard) | 在配备可用 WebView 的 Android Flutter 以及 iPhone 与 iPad 上执行同等检查，涵盖日语输入法上屏、关闭偏好开关、未连接实体键盘、普通文本输入框与首字符保留。 |
| 阶段 4 | 便携桌面浏览器模式 | 两个 Linux 压缩包均已直接配合 Chrome 与 Firefox 运行；Windows 具备 Wine 辅助证据，Apple Silicon 具备归档结构与链接证据。[浏览器压缩包](verification/draft-linux/README.md#local-browser-mode) | 在真实 Windows 与 macOS 上启动实际压缩包，并使用各自平台的原生 Chrome 与 Firefox 验证精确界面、流式更新、进度、设备本地存储与重启恢复。 |
| 精选语料 | 具备可追溯版本与许可条款的初始语料集 | r36 两版语言包收录了相同的 14 篇短课，包括两篇原创日语咖啡馆对话、六段连续 VOA 原声录音及两篇现行完整青空文库作品；第二篇原创韩语对话包含礼貌借书交流并适配已安装合成语音。r33 试点清单（`typologue-resources: README.md#revision-33-pilot-inventory`） · 韩语系列课程（`typologue-resources: README.md#revision-34-korean-library-sequence`） · VOA 第 6 课（`typologue-resources: README.md#revision-35-voa-location-dialogue`） | 评审对日常日语、日常韩语及当代散文的更广泛覆盖，并明确每项拟新增内容的分发范围。 |
| 精选语料 | 编辑审校与听写文稿核对 | VOA 试点记录了课程顺序、语体以及文稿与录音之间的差异。对话审校（`typologue-resources: README.md#beginner-english-dialogues`） | 对全部收录条目统一实施语境、文本准确性、难度、语体与音频对齐审校。 |
| 精选语料 | 模型辅助学习讲解与独立评测 | VOA 检查严格区分人工编撰素材与模型生成输出，记录失败案例，并对比带来源讲解与摘要。[对话模型证据](verification/draft-linux/README.md#bundled-english-dialogues) · [摘要引用跟进](verification/draft-linux/README.md#direct-citations-in-english-dialogue-synthesis) | 在各试点语种上对照经独立审校的参考素材评测候选课文概览、译文与语境讲解质量。 |
| 精选语料 | 首篇选读与连贯续学体验 | 两个 Linux 前端分别演练了 VOA 序列至第 6 课、韩语图书馆序列至第 2 课以及日语咖啡馆课程至外带篇；下一课课文概览可返回上一课回顾，同时保持各新会话独立。[VOA 序列](verification/draft-linux/README.md#voa-lesson-6-with-r35) · [韩语序列](verification/draft-linux/README.md#korean-library-course-with-r34) · [日语序列](verification/draft-linux/README.md#japanese-cafe-course-with-r36) | 观察真实学习者寻找合适首篇课文并连续推进的过程，按级别、主题与语体记录缺口以指导后续语料建设。 |

## 规范与验证覆盖情况

| 现行规范 | 当前证据与验收边界 |
| --- | --- |
| 01 PRD 与响应式架构、05 命名规范 | 共享应用外壳已采用正式产品名称；精读、发现、导入、资源、设置、完成与回顾页在双宽度下已有选定截图与交互检查。线框图画廊包含 69 张竖屏与 69 张宽屏 SVG。现有证据覆盖选定流程与状态，面向每一屏的可见文案、双前端对等性、焦点、空态与失败态及原生宿主机差异完整清单仍有待完成。[PRD](design/product/vision-and-prd.md) · [命名规范](design/product/naming.md) · [配对线框图索引](design/wireframes/README.md) |
| 02 跨平台技术栈、04 路线图 | 两套编译前端共享同一个 Rust 引擎；原生适配器与回环浏览器模式的证据等级见各平台状态表。框架、运行时与设备替代方案维持其文档记录状态。[技术栈](design/architecture/tech-stack.md) · [路线图](design/product/roadmap.md) |
| 03 领域模型、07 存储与备份、08 EngineBridge 协议 | Linux 已验证锚定坐标、导入与进度回放、调度通知、学习数据恢复及便携性。需对照相同契约执行原生适配器与发行包验收，并在每个新修订版中保持来源 ID 与派生缓存行为稳定。[领域模型](design/architecture/domain-schema.md) · [存储与备份](design/architecture/storage-and-backup.md) · [引擎协议](design/architecture/engine-protocol.md) · [备份与恢复证据](verification/draft-linux/README.md#backup-and-restore) |
| 06 本地分析 | 离线模型与回退路径具备 Linux 实测证据；经审校的多语种金标准语料集、核准输出阈值与最低配置真机实测仍有待完成。[验收设计](design/subsystems/local-analysis.md#6-runtime-evaluation-and-acceptance) · [Linux 实测结果](verification/phase3-qwen25-linux.md) |
| 09 知识图谱与笔记、10 分段学习 | Linux 验证了个人记录、精确原文链接、定向清理与重建，以及支持可编辑、可续练片段的完整长篇作品。需在后续更新发行包与原生真机上延续这些检查。[知识图谱验收](design/subsystems/knowledge-graph-and-notes.md#5-deferred-implementation-and-acceptance) · [分段学习验收](design/subsystems/segmented-study-and-pace.md#5-acceptance-and-open-parameters) · [完整作品验证](verification/draft-linux/README.md#complete-source-works) |
| 11 竞品格局、12 草案应用与语言包 | 竞品文档确立了产品定位；实现文档与语言包配方说明了草案结构及素材溯源。需按精选语料标准评判发布内容，并从实际交付产物核验当前包溯源信息。[竞品格局](design/product/competitive-landscape.md) · [草案应用](design/architecture/runtime-and-language-packs.md) · 语言包配方（`typologue-resources: README.md`） |

每个工程候选版本都应记录其提交哈希、产物文件名与校验和、精确语言包修订号、测试目标与前端选择，以及各项发布检查结果。完整设计验收还须补齐上述尚未完成的平台、质量、内容与配对界面证据。构建缓存与模拟器缓存应排除在受追踪的发布证据之外，并持续保留可复现构建说明。构建入口（`typologue-app: README.md#build-and-run`）

### 配对线框图验收

证据索引列出了全部 69 组线框图及其截图、测试入口与剩余证明项。最新 RC2 审计在两套客户端中补充了 GTK 文章、ZIP 与 CSV 对话框证据，并发现一处 Flutter 原生文章选择失败。草案修复现已正确接收真实 GTK EPUB 与 TXT 选择，并在双宽度下经取消操作后仍保留所选章节。[Flutter 修复](verification/draft-linux/README.md#flutter-article-file-selection-after-rc2) · [原生对话框](verification/draft-linux/README.md#native-article-and-export-dialogs-in-rc2) 原生 RC2 英语与韩语设置页现已为两套客户端补齐双布局截图，包含音标（IPA）持久化与有序参考语言选择；草案进一步新增了日语与英语专属分区、Web 开关以及深色模式对比度测量。[当前设置页](verification/draft-linux/README.md#language-sections-and-switches-in-the-draft) · [线框图证据索引](verification/wireframe-evidence.md) · [原生设置页验证](verification/draft-linux/README.md#native-english-and-korean-settings)

画廊引用了两个布局目录下的全部 SVG 文件；每张 SVG 均配有同名 Markdown 说明文档，路由索引也完整列出了全部 69 组。该检查确认了文档完整性；各功能分组所需的行为验收列于下表。[线框图画廊](design/wireframes/preview.html) · [路由索引](design/wireframes/README.md)

| 功能流程 | 线框图对数 | 已有证据与待完成检查 |
| --- | ---: | --- |
| 精读与阅读 | 12 | Linux 覆盖了标准学习模式与专注模式流程、锚定读音以及片段预览。需在目标宿主机上检查全部等待状态、实体输入、语音朗读与宽度切换过渡。[精读控件](verification/draft-linux/README.md#focus-mode-controls) |
| 发现与导入 | 8 | Linux 覆盖了导入编辑器、网址限制与离线副本处理；Chromium 还覆盖了陆续到达的目录选项、从来源管理返回以及来自另一语言的过期响应。需检查其余原生选择器路径、无改动编辑以及精确导航与滚动恢复。[导入编辑器](verification/draft-linux/README.md#article-import-editor) · [来源选择器](verification/draft-linux/README.md#returning-from-feed-management) |
| 离线资源 | 11 | Linux 覆盖了选定资源预览、传输与失败处理；Chromium 现已覆盖进度恢复与发布阶段取消锁。需结合宿主机选择器检查每项提供器版本操作、精确所选版本及原文件处置结果。[资源传输](verification/draft-linux/README.md#resource-import-progress) |
| 设置 | 19 | Linux 覆盖了按配置区分的输入设置、参考语言选择与备份。需在双布局及原生对话框宿主机上检查所有设置页面，包括快捷键捕获、取消与返回焦点。[语言设置](verification/draft-linux/README.md#language-specific-display-and-input) · [备份](verification/draft-linux/README.md#backup-and-restore) |
| 回顾与个人记录 | 12 | Linux 覆盖了原文链接、回顾标签页、无分级指派的收藏，以及从所选原句发起的朗读播放；最新 Chromium 运行覆盖了可达的竖屏笔记操作与笔记原句往返。需在其余平台上确认缺失与到达中的分析结果、归档练习记录、关系图以及笔记返回路径。[回顾](verification/draft-linux/README.md#passage-review-tab-positions) · [个人记录](verification/draft-linux/README.md#favorites-and-study-notes) · [已保存发音](verification/draft-linux/README.md#completed-portion-and-saved-word-playback) |
| 存储与缓存 | 7 | Linux 覆盖了清理、重建、空间估算与解耦导入；两个浏览器前端验证了中断追踪后取消已知重建以及重试失败的定时清单读取。需在各已构建目标上对照存储估算检查其余原生确认与恢复状态。[缓存操作](verification/draft-linux/README.md#article-cache-actions) · [清单恢复](verification/draft-linux/README.md#storage-and-picker-recovery) |
