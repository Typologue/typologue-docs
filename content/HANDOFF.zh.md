# Typologue 开发交接记录

2026-12-09 23:59 Asia/Shanghai（UTC+08:00）的稳定化目标已由 RC8 于 23:36 达成。此前各检查点分别为：RC1（18:53）、RC2（19:34）、RC3（20:34）、RC4（21:05）、RC5（21:49）、RC6（22:28）和 RC7（23:06）。后续工作于 12 月 10 日陆续交付了 RC9（00:05）、RC10（00:55）、RC11（01:44）、RC12（02:17）、RC13（13:10）与 RC14（14:40）。进度矩阵共涵盖全部 45 项顶层路线图标准，其中 23 项已勾选、22 项待完成。[构建检查点](#构建检查点) · [开发进度](DEVELOPMENT_PROGRESS.md) · [实施路线图](design/product/roadmap.md)

## 构建检查点

### RC14 之后构建产物目录重命名

2026-12-10，在文档 13 远端 LLM 与文档 14 本地语言小 Agent 落地后，统一构建输出目录已从 `app/.artifacts/` 重命名为 `app/artifacts/`（并同步更新了 `.gitignore`、全部构建/打包/验证脚本及现行文档）。下方 `RC1` 至 `RC14` 的历史检查点记录有意保留了验证当时记录的原始 `app/.artifacts/` 路径；保留的 `0.1.5-rc.14` 候选归档现存放于 `app/artifacts/candidates/0.1.5-rc.14/`。

### 候选版本 0.1.5-rc.14

干净的本地标签 `v0.1.5-rc.14` 指向提交 `4a6edf6d12cc819fcd654a9953f8af3f3240ccef`。在 `app/.artifacts/candidates/0.1.5-rc.14/` 目录下执行 `sha256sum --strict --check SHA256SUMS`，全部 6 个安装包均通过校验。该精确源码零警告通过 `npm test`（`source-suite.log`：25 项 Node 测试、完整 Rust 测试套件、Rust 格式化检查、TypeScript 类型检查与 Flutter 静态分析）。全部 6 个安装包均内嵌经验证的 starter r37 语言包（`2899761501148b6d0bb6928ce82dd103994d2f7f58fa5259d1b0d761636ced88`，共 1,074 个负载，含 `romaji/japanese-romaji.json`），并交付覆盖 Web 与 Flutter 双前端的跨前端阅读排版与视觉一致性打磨。

全部 4 个 Linux 包（`Typologue_0.1.5_amd64-web.deb`、`Typologue_0.1.5_amd64-flutter.deb`、`Typologue-browser-web-x86_64-unknown-linux-gnu.tar`、`Typologue-browser-flutter-x86_64-unknown-linux-gnu.tar`）均通过 Jammy glibc 2.35 / `GLIBC_2.34` ELF 验证与 1,074 个负载清单校验；两个浏览器归档均在真实 Chrome 158 中通过日语宽容罗马音键盘端到端测试（`iraltusyaimase` 及刷新后断点保留），并同步通过 Web 排版几何校验（说话人到罗马音间距低于 10 px、标点基线偏移为 0 px）。两个 Android ARM64 APK 均通过元数据、与 RC13 一致的 v2 签名连续性、16 KiB ZIP 与 ELF PT_LOAD 对齐、SQLite 完整性、内嵌 RC14 提交/标签以及全部 1,074 个 r37 负载校验。清理工作移除了两个私有 RC14 构建工作树及 88.4 MiB 的界面暂存与审计临时输出，且无残留后台进程。[Linux RC14 验证](verification/draft-linux/README.md#stabilization-candidate-015-rc14) · [阅读排版打磨](verification/draft-linux/README.md#reading-typography-and-cross-frontend-visual-polish) · [Android RC14 验证](verification/android.md#stabilization-candidate-015-rc14)

### 候选版本 0.1.5-rc.13

干净的本地标签 `v0.1.5-rc.13` 指向提交 `0c7754cda623fa569dc1b5308e6670f8e10285c3`。在 `app/.artifacts/candidates/0.1.5-rc.13/` 目录下执行 `sha256sum --strict --check SHA256SUMS`，全部 6 个安装包均通过校验。该精确源码零警告通过 `npm test`（`source-suite.log`：25 项 Node 测试、完整 Rust 测试套件、Rust 格式化检查、TypeScript 类型检查与 Flutter 静态分析）。全部 6 个安装包均内嵌经验证的 starter r37 语言包（`2899761501148b6d0bb6928ce82dd103994d2f7f58fa5259d1b0d761636ced88`），包含全部 1,074 个负载（含内嵌的完整日语宽容罗马音规则表 `romaji/japanese-romaji.json`，SHA-256 为 `ba02bb3f30105a73526121bd3d3c3855c6bc8731d6eb7e2a3f1656c797273cc8`），并加入扩展后的句子翻译物理单位校验（米、英尺、英寸、摄氏度、华氏度、克、千克、盎司、毫升、升）。

全部 4 个 Linux 包（`Typologue_0.1.5_amd64-web.deb`、`Typologue_0.1.5_amd64-flutter.deb`、`Typologue-browser-web-x86_64-unknown-linux-gnu.tar`、`Typologue-browser-flutter-x86_64-unknown-linux-gnu.tar`）均通过 Jammy glibc 2.35 / `GLIBC_2.34` ELF 验证与 1,074 个负载清单校验；两个浏览器归档均在真实 Chrome 158 中通过日语宽容罗马音键盘端到端测试（`iraltusyaimase` 及刷新后断点保留）。两个 Android ARM64 APK 均通过元数据、与 RC12 一致的 v2 签名连续性、16 KiB ZIP 与 ELF PT_LOAD 对齐、SQLite 完整性、内嵌 RC13 提交/标签以及全部 1,074 个 r37 负载校验。清理工作移除了两个私有 RC13 构建工作树，并额外回收了 14,487,736,320 字节（13.49 GiB）已分配空间的过期 `/tmp` 缓存与暂存输出，且无残留后台进程。[Linux RC13 验证](verification/draft-linux/README.md#stabilization-candidate-015-rc13) · [Android RC13 验证](verification/android.md#stabilization-candidate-015-rc13)

### 候选版本 0.1.5-rc.12

干净的本地标签 `v0.1.5-rc.12` 指向提交 `c5c373f53243952f51dc1fe74ec32e7c35d1d431`。在 `app/.artifacts/candidates/0.1.5-rc.12/` 目录下执行 `sha256sum --strict --check SHA256SUMS`，全部 6 个安装包均通过校验。该精确源码通过 24 项 Node 测试与 253 项 Rust 测试（跳过 25 项可选用例），以及 Rust 格式化检查、TypeScript 类型检查与 Flutter 静态分析（`source-suite.log`）。全部 6 个安装包均内嵌经验证的 starter r36 语言包（`3cd0b96f0713e9f8e5a592ff4cc5f2947372d209906f86e413589ab5a48807bf`），包含全部 1,073 个负载，含两课日语咖啡馆情景对话课程及 65 个全新 48 kHz 单声道 PCM WAV 音频。

两个 Linux Debian 安装包均通过默认 `ja-zh-CN`、`ja-en` 和 `en-zh-CN` 学习流程、含延迟保存的响应式课文概览、原生韩语 eSpeak NG 语音合成以及 VOA 第 6 课 MP3 播放验证。两个浏览器归档均在 Chrome 158 和 Firefox 161 中通过刷新与重启后的断点保留、延迟导航保存以及 Jammy glibc 2.35 EPUB 保真校验。原生与浏览器版 Flutter 构建均在宽屏、紧凑与完整个人路由下验证了早期笔记输入保留（`Keep this sentence from the pinned revision.`）。两个浏览器前端均在 430 与 1,320 像素宽度下完成了日语咖啡馆课程的连贯学习与精确 WAV 播放；RC11 -> RC12 的 Qwen3 4B 迁移重新生成了两篇咖啡馆课文概览，且未改动未标注对照组。两个 Android ARM64 APK 均通过元数据、v2 签名连续性、16 KiB ZIP 与 ELF 对齐、暂存前端资源校验、SQLite 检查以及全部 1,073 个 r36 负载校验。清理工作回收了已完成 RC11 与 RC12 私有临时目录共 21,528,354,816 字节（20.05 GiB）已分配空间，并终止了 6 个空闲 `tauri-driver` 进程。[Linux RC12 验证](verification/draft-linux/README.md#stabilization-candidate-015-rc12) · [Android RC12 验证](verification/android.md#stabilization-candidate-015-rc12)

RC12 之后的 r37 语言包修订版直接将完整的标准日语输入法宽容罗马音规则表（`romaji/japanese-romaji.json`，`kind: "romaji"`）内嵌至 starter（1,074 个负载）与 expanded（1,075 个负载）两版语言包中，并归档且通过校验于 `app/.artifacts/pack-archives/r37/`。Rust 引擎、错词本以及 Web 和 Flutter 双前端均依据该随包内嵌规则表判定日语宽容直接输入，支持平文式（Hepburn）、训令式（Kunrei-shiki）、日本式（Nihon-shiki）、`x-`/`l-` 小假名、促音叠写、语境单 `n` 以及组合拗音，覆盖内置课程、完整作品与导入文章，同时保留严格模式（`lenient: false`）与 r36 -> r37 部分输入断点。该能力已通过 `npm test`（25 项 Node 测试、完整 Rust 套件、`tsc`、`flutter analyze`）、基于 `starter-r37` 与 `expanded-r37` 的真实守护进程运行，以及 Web 与 Flutter 双前端的真实 Chrome 158 键盘端到端测试验证。[内嵌日语罗马音验证](verification/draft-linux/README.md#embedded-japanese-lenient-romaji-with-r37)

### 候选版本 0.1.5-rc.11

该本地标签指向干净源码 `897543feecbfe65617743f33778a247ddedcec85`。全部 6 个安装包的校验和均匹配。在 `app/.artifacts/candidates/0.1.5-rc.11/` 目录下运行 `sha256sum --strict --check SHA256SUMS` 即可验证。该精确源码通过 24 项 Node 测试与 252 项 Rust 测试（跳过 25 项可选用例），以及格式化、TypeScript 与 Flutter 静态分析。自动化源码测试套件仍使用旧版 starter 测试夹具；安装包验收单独验证了未变更的已编译 starter r35 语言包（共 1,008 个负载）。

两个 Linux Debian 应用均验证了原生学习、概览与延迟保存、独立韩语语音合成以及 VOA 第 6 课原始音频。两个精确浏览器归档均在 Chrome 与 Firefox 中通过重启与延迟保存恢复，其 Jammy 引擎也通过了 EPUB 回放。全部 4 套界面均在两种宽度下验证了已保存来源音频在点击返回时立即停止播放。Flutter 浏览器版在来源被替换后正确丢弃了真实挂起的音频响应。原生 Flutter 另行复现了新建笔记开头字符丢失的问题。两个 Android APK 均通过元数据、签名、16 KiB 对齐及全部资源校验。Android 端回收了 11,022,757,888 字节已分配空间，Linux 端回收了 5,172,882,872 字节私有工作目录与解压数据。[Linux RC11 验证](verification/draft-linux/README.md#stabilization-candidate-015-rc11) · [Android RC11 验证](verification/android.md#stabilization-candidate-015-rc11)

单独发布的 r36 starter 与 expanded 语言包新增了原创两课日语咖啡馆课程及 65 个 Open JTalk WAV 音频，同时完整保留原有 12 条短课记录、2 篇当前作品及全部历史音频。未改动的 RC11 Web 守护进程在每条日语参考语言轨道上均验证了两节新课，并保留了旧版部分断点。两个 RC11 浏览器界面均通过下一课预览、真实合成音频播放与新断点验证。[r36 语言包与学习证据](verification/draft-linux/README.md#japanese-cafe-course-with-r36)

两个 RC11 原生 Linux 应用均通过 GTK 安装并激活了已发布的 starter r36 语言包，逐一校验全部已安装负载；验证了常规预览与更新预览的取消和重新打开、两节新课 WAV 播放、回退至 r35 及移除未激活语言包，且保持先前的 `hell` 断点与学习记录不变。两个 Chrome 前端亦在双布局下完成了路线图中唯一给出的富士山日语例句，验证了假名显示、离线播放与完成指标。该来源的完整文章与 Android 真机验证仍待完成。[GTK 发布证据](verification/draft-linux/README.md#japanese-cafe-course-with-r36) · [富士山例句证据](verification/draft-linux/README.md#roadmap-fuji-sentence)

RC11 真实 Qwen 概览中出现了“饮品正在制作中”这一原文未支持的臆断。RC11 之后的短日语对话提示词生成了两份经验证的新摘要，完整保留了双方点单内容、数量与选择；未标注日语对照组缓存及全部 3 份练习断点均保持完全一致，两份新结果均无需重新推理即可直接重开。更广语域、语义质量及真机资质验收仍待推进。[日语对话模型回放](verification/phase3-qwen25-linux.md#short-japanese-dialogue-overviews)

### 候选版本 0.1.5-rc.10

干净的本地标签 `v0.1.5-rc.10` 指向提交 `b33185bdf64de10ad878bc56c8936ce96ac922dd`。源码测试套件通过 24 项 Node 测试与 251 项 Rust 测试（跳过 25 项可选用例），以及格式化、TypeScript 与 Flutter 静态分析。4 个 Linux 包与 2 个 Android 包于 00:55 通过汇总校验，其精确 starter r35 清单包含 1,008 个经验证负载。在 `app/.artifacts/candidates/0.1.5-rc.10/` 目录下运行 `sha256sum --strict --check SHA256SUMS` 即可复核。该目录同时留存了带标签的源码检查日志与双平台验证记录。

Linux Debian 应用验证了全部 3 条默认轨道、独立韩语练习与真实 VOA 第 6 课 MP3 播放。两个浏览器归档均在 Chrome 与 Firefox 中通过断点刷新、重启与延迟保存。Jammy 守护进程完整保留了 EPUB 来源与断点。在真实 Chrome 200% 缩放下，精确 Web 归档确保聚焦的语法定位器不被底部导航栏遮挡，能打开精确出现位置并在返回时恢复焦点。精确 Web 守护进程还拦截了两份星期标注错误的 RC9 缓存，并在重试纠偏后正常重开。两项早期 Flutter 原生概览探针在窗口缩放后使用了陈旧的测试驱动坐标，随后的被动响应式与仅宽屏回放均已通过。

精确 RC10 Web 守护进程还搭配 expanded r35 刷新并导入了一篇实时 BBC World 文章。离线引擎回放零错误完成了全部 15 个原文句子与 2,398 次按键；在全新网络命名空间中重启后，原文来源与断点均完整保留。该回放采用常规导入 RPC 与引擎按键计划，界面操作与本地翻译由先前的 Linux 运行另行提供证据。[离线订阅文章运行](verification/draft-linux/README.md#public-feed-articles-offline)

两个精确 RC10 浏览器前端还在 430 与 1,320 CSS 像素宽度下验证了课文概览中的正文与摘要朗读按钮。鼠标悬停可将提示框从键盘聚焦的正文按钮移至摘要按钮，按 Escape 可关闭提示框而不改变键盘焦点。全部 138 个 SVG 均正常渲染；57 个图示朗读目标均具备 48 像素点击区域、居中的本地图标及匹配的无障碍标题。原生目标音频、触控与无障碍校验仍待完成。[朗读按钮一致性证据](verification/draft-linux/README.md#overview-speaker-hover-and-keyboard-focus)

Android APK 通过了发布方记录、r35 清单、前端资源、SQLite、对齐与签名校验。ADB 未检测到已连接设备，构建宿主机亦无 KVM。私有构建重试与成功产物均已留存。Android 清理回收了 11,317,755,904 字节已分配空间，Linux 清理回收了约 4.9 GiB 临时数据。[Linux 验证](verification/draft-linux/README.md#stabilization-candidate-015-rc10) · [Android 验证](verification/android.md#stabilization-candidate-015-rc10)

### 候选版本 0.1.5-rc.9

干净的本地标签 `v0.1.5-rc.9` 指向提交 `9141d125f8b614a3e74a6cc5a1a1ac4beb69d290`。源码检查通过 24 项 Node 测试与 250 项 Rust 测试（跳过 24 项可选用例），以及 Rust 格式化、TypeScript 与 Flutter 静态分析。最新 6 包组合于 12 月 10 日中国标准时间 00:05 通过校验。在 `app/.artifacts/candidates/0.1.5-rc.9/` 目录下运行 `sha256sum --strict --check SHA256SUMS` 即可验证。全部安装包均包含同一份经验证的 starter r34 清单与 779 个负载。源码测试日志位于 `app/.artifacts/pack-archives/r34/post-weekday-source-tests.log`。

两个 Linux 安装包均通过全部 3 条默认轨道及独立韩语键盘运行、原生 VOA 音频播放与延迟保存回放。精确原生 Web 按钮在响应于按压中途挂起时，在双布局下均准确保存了一次“不熟悉”状态变更，向外拖离则取消该操作。Chrome 与 Firefox 在刷新及启动器重启后均保留练习状态，两个 Jammy 守护进程均通过 EPUB 校验。两个浏览器前端均重新打开了 RC8/r33 韩语学习档案，并在双布局下零错误键入了独立 r34 课程会话的全部 106 个按键。

精确 RC9 Web 归档拦截了 RC8 缓存的错误“星期三”参考译文，在重新生成仍返回同一错误星期时予以拒绝，并缓存了正确的“星期二”重试结果，同时保留原始断点。真实 Qwen3 4B 在 42.828 秒内用双语生成了预期的“星期二”，并在重开时无需再次推理。两个 Android ARM64 APK 均通过签名、对齐、前端资源与 SQLite 校验，暂无可用真机硬件。Android 清理回收了 10,861,002,752 字节已分配空间，Linux 清理回收了约 5.1 GiB 私有构建与验证数据。[Linux 验证](verification/draft-linux/README.md#stabilization-candidate-015-rc9) · [Android 验证](verification/android.md#stabilization-candidate-015-rc9)

### 候选版本 0.1.5-rc.8

干净的本地标签 `v0.1.5-rc.8` 指向提交 `8f31bfc080bcac0c4bfebac422259a577796b498`。精确源码通过 24 项 Node 测试与 249 项 Rust 测试（跳过 24 项可选用例），Rust 格式化、TypeScript 检查与 Flutter 静态分析均通过。6 包组合于中国标准时间 23:36 通过汇总校验。在 `app/.artifacts/candidates/0.1.5-rc.8/` 目录下运行 `sha256sum --check SHA256SUMS` 即可验证。每个安装包均携带经验证的清单与全部 779 个 starter r33 负载。精确源码测试输出留存于 `app/.artifacts/rc8-source-verification.log`。

两个 Linux 安装包均通过全部 3 条默认轨道、独立韩语练习与真实 VOA 第 5 课播放。原生 Web 重新验证了冷启动发现页地址输入、过期订阅错误以及挂起的分段聚焦流程。两个浏览器归档均在 Chrome 与 Firefox 中通过断点恢复及 Jammy EPUB 回放。归档守护进程各自验证了 12 条日语与 5 条韩语出版方关联词条用例。双前端浏览器控件均正确跟随新的 Irodori 关联关系。Web 守护进程拒绝了一例将速度误译为距离的结果，并在同一学习档案中替换了旧的 RC7 缓存结果。[RC8 Linux 验证](verification/draft-linux/README.md#stabilization-candidate-015-rc8)

RC8 原生 Web 存在一项已确认的单词回顾缺陷：延迟到达的个人记录响应可能在指针按压期间替换并移动“不熟悉”按钮，导致松开指针落在其他位置而未能写入变更。首次完整竖屏运行复现了该问题；带追踪和无插桩重复运行通过，受控分步指针测试稳定复现了该缺陷。Flutter 原生概览导航在指针测试框架中也出现过一次超时，全新完整重跑已通过。[RC8 Linux 验证](verification/draft-linux/README.md#stabilization-candidate-015-rc8)

Web Linux 归档的真实 4 线程 Qwen3 回放完成了全部 5 个用例，并精确重读了缓存结果；在 2 线程配置下，有 2 个日语用例触发了 60 秒上限。来源关联候选集覆盖了全部 8 个预期目标，其中 1 个语法目标与 3 个单词目标进入已接受叠加层。更广泛的语义与真机验收仍待开展。[语境解码器质量](verification/contextual-linux-quality.md#one-contextual-sense-per-word-occurrence)

两个 Android APK 均与 RC7 的应用元数据及 v2 签名保持一致，均通过 16 KiB 对齐、负载与 SQLite 校验。真机安装、升级与运行时验证仍待完成。Android 资质验证清除了 10,851,524,608 字节已分配空间的私有临时数据，使本轮会话已确认清理空间超过 100 GB。[RC8 Android 验证](verification/android.md#stabilization-candidate-015-rc8)

### 候选版本 0.1.5-rc.7

标签 `v0.1.5-rc.7` 指向干净源码 `e715f890217af7703b6272d6962259b9ba130be3`。源码套件通过 24 项 Node 测试与 248 项 Rust 测试（跳过 23 项可选用例），Rust 格式化、TypeScript 检查与 Flutter 静态分析均通过。源码日志位于 `app/.artifacts/rc7-source-verification.log`。最新已验证安装包集合位于 `app/.artifacts/candidates/0.1.5-rc.7/`，在该目录运行 `sha256sum --check SHA256SUMS` 于中国标准时间 23:06 校验通过全部 6 个安装包。每个安装包均携带全部 779 个经验证的 starter r33 负载，清单 SHA-256 为 `23be4f3445981a241f47871b2ca98b3a206eb26cfab784c30dbdc59c3459d57c`。

两个 Linux 安装包均通过 `ja-zh-CN`、`ja-en` 和 `en-zh-CN` 原生打字练习，以及独立 `ko-zh-CN` 键盘运行（零错误完成全部 4 句对话）。两者均正常播放与暂停内置 VOA 第 5 课录音，并保留有序延迟保存。Web 原生安装包通过 6 项冷启动或请求中发现页地址用例；其首次完整自动化测试在竖屏回顾移除交互中超时，随后的带追踪完整运行与无插桩完整重跑均通过。两个浏览器归档在 Chrome 与 Firefox 重启后均保留同一断点，通过 Jammy EPUB 回放，并验证了发现页错误排序、响应式片段选择以及每份归档各 17 条出版方关联词典用例。Web 归档还借助本地 Qwen3 4B 选中了精确的英语情态助动词释义。[RC7 Linux 验证](verification/draft-linux/README.md#stabilization-candidate-015-rc7)

两个 Android APK 均通过元数据、v2 签名连续性、16 KiB ZIP 与 ELF 对齐、前端资源与负载完整性校验。Android 安装、原地更新、当前 Flutter WebView 启动及设备交互仍待验证。RC7 资质验证清除了 10,851,246,080 字节已分配空间的 Android 临时数据与约 4.8 GiB 的 Linux 临时数据，本轮会话累计回收超过 90 GB 可再生文件。[RC7 Android 验证](verification/android.md#stabilization-candidate-015-rc7)

### 候选版本 0.1.5-rc.6

标签 `v0.1.5-rc.6` 指向干净源码 `e56226b2694ff4081ac41d1d8b00bde6d4675263`。精确源码通过 24 项 Node 测试与 246 项 Rust 测试（跳过 23 项可选测试），Rust 格式化、TypeScript 检查与 Flutter 静态分析亦全部通过。2 个 Linux 安装包、2 个浏览器归档与 2 个 Android 调试版 APK 均位于 `app/.artifacts/candidates/0.1.5-rc.6/`，汇总 `SHA256SUMS` 于中国标准时间 22:28 校验通过全部 6 个文件。所有安装包均包含 779 个经验证的 starter r33 负载，清单 SHA-256 为 `23be4f3445981a241f47871b2ca98b3a206eb26cfab784c30dbdc59c3459d57c`。RC6 源码日志位于 `app/.artifacts/rc6-source-verification.log`。

两个 Linux 安装包均通过 `ja-zh-CN`、`ja-en` 和 `en-zh-CN` 离线原生打字、真实归档 VOA 第 5 课播放、有序延迟保存以及双宽度下受控 403 与 503 URL 重试。两个浏览器归档在 Chrome 与 Firefox 刷新及启动器重启后均保留精确学习状态，并在 Ubuntu 22.04 加载器下保留 EPUB 署名与注音。Chromium 运行了当前订阅快照与 Atom 校验，以及设置更新与返回路径。原生 Web 冷启动发现页 URL 缺陷在 RC6 中仍然存在，打包后的广域 Web 导入测试套件也遇到了 WebDriver 交互错误。[RC6 Linux 验证](verification/draft-linux/README.md#stabilization-candidate-015-rc6)

两个 RC6 Android APK 均通过元数据、对齐、负载完整性以及从 RC3 到 RC5 延续至今的 v2 签名连续性校验。真机安装与运行时验收仍待完成。Android 构建清除了 10,829,443,072 字节已分配空间的私有临时数据；Linux 资质验证清理了约 2.1 GB，并临时保留其私有 Cargo 工作树以供原生回归回放。本轮会话累计已确认回收存储空间超过 78 GB。[RC6 Android 校验](verification/android.md#stabilization-candidate-015-rc6)

### 候选版本 0.1.5-rc.5

标签 `v0.1.5-rc.5` 指向干净提交 `897e237acaea4db9d30daa6c76c4cd15e9467dd5`。2 个 Linux Debian 安装包、2 个 Linux 浏览器归档与 2 个 Android ARM64 调试版 APK 均留存于 `app/.artifacts/candidates/0.1.5-rc.5/`，全部 6 份归档校验和均通过。每份安装包均内嵌含 779 个经验证负载的 starter r33 语言包，清单 SHA-256 为 `23be4f3445981a241f47871b2ca98b3a206eb26cfab784c30dbdc59c3459d57c`。

两个打包 Linux 界面均完成了 `ja-zh-CN`、`ja-en` 和 `en-zh-CN` 练习，并在离线回环网络命名空间内流畅播放内置语言包中的 VOA 第 5 课录音。原生 WebKitGTK 测试将一次成功的输入确认挂起至少 1.25 秒，随后按顺序验证排队的第二次输入与仅变更状态的暂停操作。两个浏览器归档在 Chrome 与 Firefox 中均复现了修复后的行为，并在刷新与启动器重启后保留精确的暂停断点。两次 Ubuntu 22.04 加载器运行均保留了 EPUB 修订版、作者指定读音与已保存断点。[Linux RC5 验证](verification/draft-linux/README.md#stabilization-candidate-015-rc5)

两个 ARM64 APK 均通过 v2 签名、16 KiB ZIP 与原生 ELF 对齐、前端资源、词典完整性与语言包负载校验。其应用 ID、版本号及签名证书均与 RC3 和 RC4 保持一致。真机安装、原地更新、当前 Flutter WebView 启动以及目标设备输入与播放仍待验证。[Android RC5 验证](verification/android.md#stabilization-candidate-015-rc5)

两个 RC5 Linux 安装包随后均使用真实 GTK 文件选择器导入了单独发布的 expanded r33 归档：先激活 expanded 包再重启恢复内置 starter 包，期间验证了仅 expanded 包具备的引文查词并移除了未激活安装副本。本地文章全程保持精确可访问的暂停会话，starter 课程断点保留在原语言包作用域内并在回退后精确续接。[已发布 expanded 语言包验证](verification/draft-linux/README.md#published-expanded-r33-from-the-rc5-installers)

两个 RC5 Linux 安装包还通过 GTK 导入了真实的日语到英语 OPUS-MT 归档，并通过重启完成激活。学习页面以专用模型标签展示了全新译文；每个前端仅调用已安装模型一次，并在重启后直接复用该结果。停用模型并重启后进入不可用状态，同时原文保持可见；受保护移除及最终卸载全程保留了精确的暂停练习记录。[受管模型验证](verification/draft-linux/README.md#managed-opus-mt-in-the-rc5-installers)

精确 RC6 优化版 Linux 守护进程随后在两个 r33 版本上跨全部 6 条轨道完成了 9,192 次实测热查询。热查询最大耗时分别为 1.854 ms 与 1.970 ms，6 次冷启动首查均低于 2.731 ms。更广范围的桌面与真机速度门槛仍待验收。[广域 r33 发布基准测试](verification/phase2-dictionary-linux.md#wider-rc6-and-r33-indexed-lookup)

RC5 包含设置页标题修正、悬停朗读提示关闭、书面距离单位保护、作用域内语境修复与有序导航保存。标签之后的当前源码新增了 Flutter URL 重试焦点恢复与响应式设置数据分组。本轮会话已回收超过 65 GB 自有可再生构建与测试文件，Linux 与 Android RC5 构建工作树在留存安装包与验证记录后均已清除。

### 候选版本 0.1.5-rc.4

标签 `v0.1.5-rc.4` 指向干净提交 `fbf2a34a5a0a8a8c3362a1a7f17b2c084ec2b1a0`。本地目录 `app/.artifacts/candidates/0.1.5-rc.4/` 存放 2 个 Debian 安装包、2 个浏览器 TAR 归档、2 个 Android APK 以及经校验的汇总 `SHA256SUMS`。每份归档均携带 starter r33，全部 779 个负载均与源码清单匹配。

两个 Linux 安装包均使用内置语言包离线冷启动，完成了 3 条轨道，在课程第 4 课与第 5 课间保持独立断点，并播放了精确的第 5 课录音。两个浏览器归档在 Chrome 与 Firefox 刷新及启动器重启后均保留精确的部分断点。真实 Ubuntu 22.04 加载器运行了两个守护进程归档，包含 EPUB 来源与断点回归验证。[Linux RC4 证据](verification/draft-linux/README.md#stabilization-candidate-015-rc4)

两个 Android ARM64 调试版 APK 均通过 v2 签名、16 KiB 对齐、前端资源与负载校验，其应用 ID、版本号与签名证书均与 RC3 一致。宿主机无已连接设备亦无 KVM，运行时与原地升级仍需真机验证。[Android RC4 证据](verification/android.md#stabilization-candidate-015-rc4)

当前分支在此源码检查点之后补充了更精准的韩语与日语检索逻辑。请继续保留全部候选归档、报告及经检验的语言包发布件。本轮会话跨多轮候选周期累计清除了超过 50 GB 自有构建缓存、游离测试工作树与可再生配置目录。

### 候选版本 0.1.5-rc.3

本地标签 `v0.1.5-rc.3` 指向干净源码 `c324f18152d0ad6ec5fdf392516693dd5d8bcc57`。全部 6 个安装包哈希均通过 `app/.artifacts/candidates/0.1.5-rc.3/SHA256SUMS` 汇总校验。两个 Linux Debian 安装包、两个浏览器归档与两个 Android APK 均携带精确的 r31 版本 starter 语言包（含 661 个经验证负载）。

两个 Linux 安装包均通过 3 条默认日语与英语轨道的原生练习、EPUB 导入，以及从中断状态读取中恢复的资源安装验证；Flutter 端正常接受真实的 EPUB 与 TXT 文件选择。两个安装包在常规启动且不设环境变量覆盖时均可找到内置语言包。两个 Linux 浏览器归档均在 Chrome 与 Firefox 中通过断点刷新与启动器重启；内置浏览器守护进程亦在 Ubuntu 22.04 加载器下通过 EPUB 保真校验。[Linux 发布校验](verification/draft-linux/README.md#stabilization-candidate-015-rc3)

两个 Android ARM64 调试包均通过版本、签名、ZIP 与原生对齐、界面字节与语言包哈希校验。两者使用同一份已安装调试证书，原地更新需匹配该证书。验证环境无连接设备亦无硬件加速。[Android 发布校验](verification/android.md#stabilization-candidate-015-rc3)

后续草稿引入了韩语与日语词汇检索修复，并在独立发布的 r32 语言包中对英语屈折词形建立了选择性索引。精确 RC3 安装包仍可用于回归与跨宿主机验收。语境模型后续测试虽暴露了全部 4 个待审词汇目标，但 0.5B 模型返回了空叠加层。[草稿语言质量](verification/contextual-linux-quality.md)

### 候选版本 0.1.5-rc.2

本地标签 `v0.1.5-rc.2` 指向干净源码 `bec5bf1e115522a1ad94f9ce31316bea281f94f7`，打包了 EPUB 选择器与编辑保真修复、语境朗读、收藏页加载修复以及三级 Escape 行为。全部 6 个安装包均携带同一份经验证的 starter r31 语言包与 661 个清单负载。安装包、精确 SHA-256 值及验证日志均留存于 `app/.artifacts/candidates/0.1.5-rc.2/`，汇总校验 `sha256sum --check SHA256SUMS` 全部 6 项通过。

两个解压后的 Linux 安装包均通过原生学习、专注模式查词、个人记录以及基于 GTK 选择器的 ZIP/CSV 备份。原生语言包冒烟测试以打包 starter 生成测试发布包，通过了选择器取消、预览、重启后激活、回退、卸载与断点保留校验。EPUB 导入已在 Ubuntu 22.04 WebKitGTK 环境下运行。两个浏览器归档在 Chrome 与 Firefox 竖屏与宽屏下均通过验证，涵盖标签页刷新、启动器重启与精确部分断点；在 Jammy 加载器下运行的归档守护进程也在未修改保存与仅改标题编辑时完整保留了 EPUB 源数据。[Linux 验证](verification/draft-linux/README.md#stabilization-candidate-015-rc2)

两个 Android 调试版 APK 均通过签名、精确 ARM64 负载与 16 KiB 对齐校验。RC2 采用了全新的共享调试证书，Android 原地更新要求签名证书一致。真机启动与交互仍待验证。[Android 验证](verification/android.md#stabilization-candidate-015-rc2)

### 候选版本 0.1.5-rc.1

继承基线在资源校验失败后会重新打开原生文件选择器，保留预期的模型或语言作用域，并在取消时返回先前的资源页面。双前端均已完成构建，并使用模拟原生桥接响应在 Chromium 420 与 1100 像素宽度下通过测试。该改动的原生选择器复测仍待进行。[存储与选择器恢复](verification/draft-linux/README.md#storage-and-picker-recovery)

提交 `960433f` 支持导入已发布 EPUB 3 与 EPUB 2 的导航标题及出版物作者署名。双编译前端均配合真实 Rust 守护进程与 starter r31 语言包在 Chromium 中通过 EPUB 校验。Rust 库测试套件通过 178 项测试（跳过 15 项可选测试），包括重新打开并恢复一篇日语 EPUB 修订版及其署名、原始读音、输入计划与部分断点。原生安装包验证已纳入稳定化构建流程。[EPUB 验证](verification/draft-linux/README.md#epub-chapter-metadata)

候选版本 `v0.1.5-rc.1` 指向干净源码 `3c0198cb6be28cf3f7166457a643f6e97a198f9d`。完整 `npm test` 通过 24 项 Node 测试与 232 项 Rust 测试（跳过 19 项可选 Rust 测试），Rust 格式化、TypeScript 检查与 Flutter 静态分析均通过。全部 6 个安装包均携带 starter r31 语言包，清单 SHA-256 为 `819629d758cd03b96a0a011c80f056c031eccb4a3a8f7dc1bc44de3cf0c966d1`，全部 661 个负载在每个打包前端中均通过大小与 SHA-256 校验。Linux 构建步骤（`typologue-app: README.md#build-and-run`）· Android 构建步骤（`typologue-app: README.md#android`）

| 安装包 | SHA-256 |
| --- | --- |
| `linux/Typologue_0.1.5_amd64-web.deb` | `a3721d6360c27e8e8dcd877a23ec2055ce6fda29d5f4425400461161907edb7b` |
| `linux/Typologue_0.1.5_amd64-flutter.deb` | `7646f8d75e0f1f34d648302e2fb65b82dcc9b7d5f80a26a0d32b9734f19bdf5d` |
| `linux/Typologue-browser-web-x86_64-unknown-linux-gnu.tar` | `80cae103dea06a8d7a4ac21f9ccef07118c9d13ddbb5954532d64121e0f0418b` |
| `linux/Typologue-browser-flutter-x86_64-unknown-linux-gnu.tar` | `daa94d7deefe946c90ce4d033ff5ca6232b8b0172823754e99e4427a05000b37` |
| `android/Typologue_0.1.5_aarch64-web.apk` | `4143afa220caf01be379513fa1cc12df392fbbad016c2665556a13d954f4ecd9` |
| `android/Typologue_0.1.5_aarch64-flutter.apk` | `d249203903b77b4805fdfef66221119bc9895e618f2dd6cd8e20686a4616804d` |

安装包与验证日志本地留存于 `app/.artifacts/candidates/0.1.5-rc.1/`，可在该目录下执行 `sha256sum --check SHA256SUMS` 复核。Linux 版本面向 Ubuntu 22.04 glibc 2.35 基线。两个解压后的 `.deb` 应用均在 3 条日语与英语轨道以及独立韩语对话运行中通过原生默认键盘与回顾校验；EPUB 导入已在宿主机及 proot 中的 Jammy WebKitGTK 环境下通过。两个浏览器归档均在 Chrome 与 Firefox 中通过校验，涵盖竖屏与宽屏、部分输入断点、浏览器刷新与启动器重启。r31 词典查询后续测试在打包负载期间观测到 2 次 starter 热查询超过 5 ms。[Linux 验证](verification/draft-linux/README.md#stabilization-candidate-015) · [词典耗时](verification/phase2-dictionary-linux.md#015-candidate-with-pack-revision-31)

Android 安装包采用 Android Debug v2 签名，面向 ARM64 架构、最低 API 30、目标 API 36。签名、16 KiB ZIP 与 ELF 对齐、打包前端资源及内嵌干净提交校验均通过。这些标准构建不含可选模型运行时，候选版 Android 启动与交互仍需真机实测。[Android 验证](verification/android.md#stabilization-candidate-015)

### 首个候选版本之后的进展

提交 `5df308a` 为双布局新增了已完成区间朗读按钮、为已保存单词上报可朗读书面形式，并在指针移至另一朗读按钮时更新 Web 提示框；同时修复了当引擎省略空词汇级别选项时 Flutter 收藏页的异常。两个编译后的浏览器前端均配合本地守护进程与 eSpeak NG，在 1320 与 430 像素宽度下验证了已完成区间与已保存单词朗读。完整测试命令通过 24 项 Node 测试与 236 项 Rust 测试（跳过 19 项可选 Rust 测试），专项可选语音回归单独通过。桌面端 Google Translate 参照行为于 12 月 9 日在 Chromium 中完成核验。[朗读验证](verification/draft-linux/README.md#completed-portion-and-saved-word-playback) · [参照核验](design/product/vision-and-prd.md#30-shared-icon-and-read-aloud-design-decisions)

当前草稿允许按 Escape 先关闭朗读提示框，再处理外层专注模式查词弹窗。两个编译后的浏览器前端均通过完整的专注模式与个人记录冒烟流程。Flutter 竖屏笔记操作在滚动至底部导航栏上方后测得完整目标区域；此前 37 像素的观测值仅测到控件被裁切的部分。[专注模式验证](verification/draft-linux/README.md#focus-mode-controls) · [个人记录验证](verification/draft-linux/README.md#favorites-and-study-notes)

草稿还对专用翻译与共享模型生成的句子译文（含缓存结果）校验书面数字。在 Linux 真实离线提供方测试中，专用模型将 12 月 9 日误译为 12 月 29 日，校验器拦截了该结果，随后 Qwen2.5 1.5B 回退返回了正确的日期与时间并可从缓存正常重开。受支持的等价日期、时钟与电话号码格式仍正常放行。[句子翻译验证](verification/phase3-qwen25-linux.md#written-numerals-in-generated-sentence-translations)

最新 Flutter 草稿会在本地目录到达时即时更新已打开的发现页来源选择器，且从来源管理页返回时仅在原保存位置打开一个选择器。Chromium 已在双前端验证延迟响应，随后在 Flutter 延迟刷新期间从日语切换至韩语，观测到韩语来源列表且仅呈现单个可关闭选择器。[来源选择器验证](verification/draft-linux/README.md#returning-from-feed-management)

双前端草稿均在进度查询及首次取消失败时保留当前缓存重建任务，确保取消按钮保持可用并可重试原任务。Chromium 故障注入测试验证了已提交概览与练习断点的完整保留，同时隔离了未完成内容。[缓存取消验证](verification/draft-linux/README.md#article-cache-actions)

双前端草稿现均可在状态读取失败后恢复资源导入进度轮询。编译后的 Chromium 客户端在注入传输故障后仍正确展示定量暂存阶段，随后进入取消与返回按钮禁用的不确定发布阶段，并最终呈现导入结果。RC2 原生资源冒烟测试另行覆盖了底层安装流程。[资源进度验证](verification/draft-linux/README.md#resource-import-progress)

双前端草稿现均会在定时压缩刷新失败后展示存储清单错误与重试按钮。Chromium 验证了既有清单与键盘焦点的保留，以及随后的手动重试成功。[清单恢复](verification/draft-linux/README.md#storage-and-picker-recovery)

双客户端草稿现均展示独立的文章缓存目录，包含总大小与各组成项大小。两篇真实缓存文章验证了单列与双列布局、带作用域的管理返回、取消清理，以及全局裁剪与清空后的断点保留。[全部文章缓存目录](verification/draft-linux/README.md#all-article-cache-catalog)

69 组线框图证据索引逐屏记录了响应式截图、可复现测试入口与待检项。原生 RC2 现已纳入经验证的英语与韩语设置页截图。[线框图证据索引](verification/wireframe-evidence.md) · [原生设置页验证](verification/draft-linux/README.md#native-english-and-korean-settings)

单独分发的 starter 与 expanded r32 归档留存于 `app/.artifacts/pack-archives/r32/` 并附带经校验的 `SHA256SUMS`。它们更新了英语词典，同时保持先前非词典负载逐字节一致。两个 RC3 Linux 安装包均在 GTK 中选择 starter 归档、重启激活 r32、解析预订动词并在回退至 r31 后保留原有练习断点。读取精确屈折读音需使用新版草稿引擎，冻结的 RC3 构建仍随附 r31。[英语词形验证](verification/contextual-linux-quality.md#english-inflection-follow-up-with-r32)

starter 与 expanded r33 语言包存放于 `app/.artifacts/pack-archives/r33/`，校验和全部通过。它们保留 r32 词典成果并新增连续第 5 课 VOA 课程。RC3 Linux 使用 r33 覆盖模式离线运行了双客户端，两次原生课程校验均保留了焦点、独立断点与原始录音字节。书面与口语差异的独立听审以及学习者测试仍待进行。[VOA 第 5 课](verification/draft-linux/README.md#voa-lesson-5-with-r33)

经验证的 starter 与 expanded r34 归档在既有图书馆对话后新增了原创韩语课程 *책을 빌려요*，`app/.artifacts/pack-archives/r34/` 中的本地 `SHA256SUMS` 校验通过两份归档。精确 RC8 守护进程在两个版本中均保留了 r33 已完成断点，并在全部 3 条参考语言轨道下重开新课程。两个 RC7 浏览器前端在 1320 与 430 像素下通过真实 starter 验证，零错误完成 106 次按键并保留独立进度会话。Linux 语音合成了全部 5 句对话与摘要。全新构建在每个版本中重新生成了 729 个既有合成 WAV；原有课程、作品、SQLite 数据与原始 VOA 录音均与 r33 一致。韩语课程与语言包修订（`typologue-resources: README.md#revision-34-korean-library-sequence`）· [发布与界面校验](verification/draft-linux/README.md#korean-library-course-with-r34)

两个 RC8 原生 Debian 安装包均在 GTK 中选择已发布的 starter r34，校验精确已安装清单与全部 779 个已安装资源，并在重启后展现新韩语课程；两者随后回退至内置 r33 并移除了未激活的 r34 副本，原有输入断点与下载归档在每一步中均完好无损。[原生 r34 激活](verification/draft-linux/README.md#korean-library-course-with-r34)

单独分发的 r35 starter 与 expanded 归档新增了 VOA 第 6 课，并于 12 月 10 日 00:34 通过联合校验和检查。两者均保留 5 份原始录音、早期课程数据与当前作品文本。RC9 守护进程在每个版本中均保留了 435 键的第 5 课断点，并重开了独立的 776 键第 6 课断点。两个 RC9 Linux 界面均使用真实 r35 starter 覆盖完成课程、键盘返回与真实音频播放；原始片段在点击返回时暂停且精确断点未受影响。候选版本 RC9 内置 starter r34，r35 另存于 `app/.artifacts/pack-archives/r35/`。[VOA 第 6 课验证](verification/draft-linux/README.md#voa-lesson-6-with-r35)

两个 RC9 原生安装包均在不设语言包覆盖的前提下，通过 GTK 选择并激活了真实 starter r35：校验全部 1,008 个已安装负载、重启后预览 49 句课程、回退至内置 r34，并先取消再确认移除未激活 r35 副本。原始归档以及暂停的 `hell` 断点、会话与输入计划均完整保留。复现脚本与精确证据位于 `app/.artifacts/pack-archives/r35/native-rc9/`。[原生 r35 安装](verification/draft-linux/README.md#voa-lesson-6-with-r35)

RC10 标签之后的草稿将锚定的编撰语法作为已审核模型证据提供给模型。早期真实 r35 请求仅对 4 个新编撰语法点提供了词典候选而无语法候选。受控更新仅重新生成这 4 个作用域，同时保留前一句已就绪的 RC9 缓存；重启后原有打字断点与全部 4 处编撰来源均保持精确。完整的第 6 课触发整篇推理句子数上限并保留其编撰摘要。更广泛的黄金测试集质量评测仍待开展。[编撰语法验证](verification/contextual-linux-quality.md#authored-grammar-in-voa-lesson-6)

真实 Qwen3 后续运行选中了全部 4 个语法点，且重开精确缓存时未触发额外调用。其注释对语法的描述仍偏宽泛，临时提示词对比也得到相近结果；原文与原始回复均已保留，以供后续审阅解释质量。

草稿现会提示模型在处理短韩语对话时跨说话人保留意图与回应。在新借书测试样例中，生成的韩语概览保留了借书人、借书证与截止日期，而初始英语参考译文将星期二误转为星期三。受控升级为新对话提示词分配了独立缓存标识，同时保留了早期未标注韩语文章缓存与练习断点。后续草稿加入星期校验保护，受控运行拦截了缓存中的星期三并接受保留同一韩语摘要的星期二重试结果。真实 Qwen3 在真实 starter r34 上返回了英语星期二并在重启后复用整份结果。更广泛的相对日期语义校验仍待开展。[韩语对话模型对比](verification/phase3-qwen25-linux.md#short-korean-dialogue-overviews) · [书面星期校验](verification/phase3-qwen25-linux.md#written-weekdays-in-generated-translations)

RC9 之后的草稿现将经词典佐证的“询问”义项置于日语 `道を聞く` 首位。starter 与 expanded r34 均验证了两条参考语言轨道、3 组正样例与 3 组对照组、未变更来源锚点及重启恢复；先前的“锁”样例亦在两个 r33 版本上通过。在冻结模型用例中，真实 Qwen3 仍遗漏了预期的单词与否定注释，但修正后的基础卡片依然可用且模型结果重开无需再次调用。[日语问路义项证据](verification/contextual-linux-quality.md#published-japanese-directions-sense)

两个精确 RC9 原生安装包均通过 360 × 740 分辨率下的标准学习模式语法校验。最终冒烟驱动先捕获当前打字提示、重新展开语法列表核验其内部锚点、先露出原文控件再点击并在返回后恢复锚点。早期测量误用了被边缘裁切的 Flutter 语义标题，可能将点击派发到被遮挡的控件上。原始失败记录与多次修正后运行记录均留存于证据中。[最小窗口验证](verification/draft-linux/README.md#scrollable-grammar-in-standard-study)

在真实 200% Chrome 标签页缩放下，RC9 Web 聚焦的语法操作曾与底部导航栏重叠 12.48 CSS 像素。重新构建的 Web 界面在窄屏标准学习模式下为文档焦点滚动预留了既有底部导航栏高度，同一键盘操作现已完全可见，按 Enter 可打开固定原文片段，按 Back 可恢复定位器与部分练习状态。精确 RC9 Flutter 通过键盘滚动与 Tab 触达离屏检视器控件并保持同一部分断点；默认直接按 Tab 重试为文档记录的练习快捷键。原生设备缩放、操作系统字体放大与无障碍服务仍待验证。[浏览器缩放验证](verification/draft-linux/README.md#standard-study-at-200-percent-browser-zoom)

精确 RC10 原生 Flutter 概览失败已定位为冒烟驱动在窗口缩放后仍使用旧的紧凑布局按钮坐标。仅在原生端增加等待 Flutter 几何更新的同步逻辑后，全部 4 次直接重跑均通过真实宽屏控件指针事件验证。Chrome 复现了双布局、Firefox 复现了宽屏，均保持既有浏览器行为。[缩放追踪](verification/draft-linux/README.md#native-flutter-overview-after-resize)

RC9 之后的草稿会拦截涉及上周、本周或下周的显式矛盾，即便星期本身保持一致。同一档案中两份受控旧译文均被拦截，正确重试结果在重启后保留原断点。待补充的语义检查包括省略周次限定词、不含具名星期的相对日期，以及生成原文概览中的事实支撑度。[显式周次验证](verification/phase3-qwen25-linux.md#explicit-weeks-in-generated-translations)

真实 4 线程 Qwen3 r34 后续测试在 3 份冻结用例中均保留了显式具名周次，且重开各结果时均未重新推理。针对性 Rust 校验已覆盖模型使用的英语 `this week Wednesday` 措辞。首个探索脚本在验证就绪缓存行为时重试了失败行，修正后的检查脚本直接读取就绪行并保留初始原始输出。[真实模型校验](verification/phase3-qwen25-linux.md#explicit-weeks-in-generated-translations)

## 已知缺陷与当前限制

针对 RC8 Web 回顾页按压竞态问题，RC9 在更新个人记录证据时不再替换“不熟悉”按钮，并在布局移动期间持续捕获其活动指针。精确 RC9 窄屏与宽屏原生回放均为原词条写入了单次 `unfamiliar=false`，而主动拖出按压范围则取消写入。原生个人页与单词详情页校验已在候选前诊断中通过。[“不熟悉”控件回放](verification/draft-linux/README.md#unfamiliar-word-control-during-personal-evidence-loading) · [精确 RC9 校验](verification/draft-linux/README.md#stabilization-candidate-015-rc9)

新增的已发布日语请求表达对比可在两个 r33 版本中同时解析两处原文出现位置。双编译 Chromium 客户端均在宽屏列表视图与竖屏图谱视图中实现了双向跳转；Flutter 竖屏运行从随意请求返回引文详情，并通过 Tab 与 Enter 打开反向关联。原生宿主平台覆盖仍待补充。[已发布请求表达对比](verification/draft-linux/README.md#published-japanese-action-request-contrast)

RC7 之后的解码器在生成阶段即排除同一单词出现位置上的互斥义项；RC6 曾允许两者同时通过解码并在校验阶段整包拒绝响应。新解码器同时保留兼容的重叠卡片。5 份真实 Qwen3 结果在修复后原样重开；预期 8 处叠加层中仅 4 处成功发布，因此阶段 3 语义验收仍未关闭。[解码器与质量回放](verification/contextual-linux-quality.md#one-contextual-sense-per-word-occurrence)

RC7 可能接受将诸如 `25 km/h` 的速度改译为相同数值距离的受控译文。RC7 之后的句子校验保护在生成与读取缓存时均保持两类单位互不混淆；共享学习档案验证了精确缓存替换与断点保留。真实 Qwen2.5 0.5B 的 `35 mph` 用例在两版构建中仍未通过，更广语种与单位覆盖仍待完善。[速度单位验证](verification/phase3-qwen25-linux.md#written-speeds-in-sentence-translations)

| 问题 | 证据与复现 | 剩余工作 |
| --- | --- | --- |
| 返回后已保存来源朗读仍在继续 | 两个精确 RC10 Chrome 前端在 2.13 秒片段仍在播放时即离开了已保存来源。Flutter 端还可能在来源已被课文概览替换后，因挂起请求返回而创建新的播放器。 | 双前端草稿均在 430 与 1,320 像素宽度下通过真实媒体返回回放，Flutter 端正确丢弃了挂起响应。需在原生桌面壳与真机上复测。[朗读生命周期验证](verification/draft-linux/README.md#saved-source-playback-lifecycle) |
| Flutter 个人页冒烟几何偏移 | 精确 RC10 浏览器在返回前后绘制的紧凑来源视图一致，但旧语义矩形存在最高 134 像素偏移。在宽屏收藏页中，当滚动容器触底时已保存笔记及其编辑按钮已完全位于视口内，却落于旧测试 80 像素内边距之外。 | 更新后的冒烟测试改用紧凑视图实际渲染视口与宽屏真实边界；精确原生与浏览器宽屏笔记回放均已通过。剩余响应式浏览器笔记保存焦点超时问题尚待独立复现。[几何证据](verification/draft-linux/README.md#flutter-personal-return-geometry) |
| Flutter 首次新建笔记可能丢失开头字符 | 精确 RC10 Chrome 与 RC11 原生运行均复现了该丢失：受信任按键已抵达关联笔记输入框，但 Flutter 编辑激活过程将其重置，后续字母则在同一锚点下正常持久化。 | 已在 RC12（`v0.1.5-rc.12`）修复。打包后的原生 Debian 与浏览器 Flutter 构建均通过宽屏、紧凑与完整个人页首次笔记输入校验（`Keep this sentence from the pinned revision.`）。真机输入法验证仍待完成。[早期笔记输入验证](verification/draft-linux/README.md#early-flutter-note-input) · [RC12 笔记证据](verification/draft-linux/README.md#stabilization-candidate-015-rc12) |
| 与早期安装包的兼容性 | RC1 在未修改直接保存带署名 EPUB 时可能创建空断点修订版，仅修改标题时也会丢失作者编撰数据，且缺少部分语境朗读与收藏页修复。 | RC2 已包含上述修复。恢复包含文件衍生修订版的新保存备份时请使用 RC2 及以上版本，并在下方宿主校验中核验真机安装包行为。[修订版验证](verification/draft-linux/README.md#file-edit-source-fidelity) · [朗读验证](verification/draft-linux/README.md#completed-portion-and-saved-word-playback) |
| 延迟保存响应期间的应用内导航 | 若一次真实成功的保存响应挂起超过 1 秒且此时点击设置，两个 RC4 客户端均会丢失排队的按键与暂停操作。 | RC5 会等待队列完成，在暂停前发送待处理按键并保留精确会话与输入光标。两个 Linux 安装包及其浏览器归档在 Chrome 与 Firefox 中均通过延迟响应测试。需在其余原生宿主机上使用实体输入复测。[有序保存验证](verification/draft-linux/README.md#late-typing-acknowledgment-during-navigation) |
| 生成句子译文中的书面数量 | RC3 已包含日期、电话与数字保护，但 RC4 仍可能接受 0.5B 模型将原文 `2.5` 英里误译为 `2.5` 千米的结果。RC4 之后的草稿拦截该结果、接受忠实的专用模型输出并重新校验双方缓存。RC12 之后的草稿将校验扩展至米、英尺、英寸、摄氏度、华氏度、质量（克、千克、盎司）与体积（毫升、升），已通过 RC12 -> 草稿缓存迁移、离线 Qwen2.5 0.5B 及 OPUS-MT 回放验证。 | 在目标真机上复测对等负载，并审阅以文字拼写的数量表达。[距离单位验证](verification/phase3-qwen25-linux.md#distance-units-in-the-post-rc4-draft) · [物理单位验证](verification/phase3-qwen25-linux.md#physical-length-and-temperature-units-in-sentence-translations) |
| Flutter 发现页目录到达时机 | 在 RC2 中，若在本地目录响应到达前打开发现页来源选择器，弹窗期间抵达的来源需重新打开才可见，且从来源管理返回时可能触发陈旧弹窗。 | 已在草稿中修复，并在编译后的浏览器前端中通过挂起响应验证；RC3 已合入该修复。需在切换学习语言期间验证原生选择器行为。[来源选择器验证](verification/draft-linux/README.md#returning-from-feed-management) |
| 缓存重建进度丢失 | 中断的进度查询可能使 RC2 Web 任务在点击返回后仍在后台运行；Flutter 端虽请求取消，但取消失败后不再保留可重试的任务句柄。 | 双前端草稿均在必要时保留任务并支持按需重试取消。两个 RC3 Linux 安装包均通过原生取消重试流程。[缓存取消验证](verification/draft-linux/README.md#article-cache-actions) |
| 资源导入进度丢失 | 在 RC2 中，单次中断的状态读取可能使暂存百分比与取消状态在发布阶段滞留界面，而引擎在发布阶段会拒绝取消。 | 双客户端草稿现均恢复轮询直至当前导入落定。两个 RC3 Linux 安装包均通过原生语言包恢复校验。需在其余宿主机上使用受管模型复测。[资源进度验证](verification/draft-linux/README.md#resource-import-progress) |
| 自动存储清单刷新失败 | 在 RC2 中，定时清单读取可能在压缩期间失败，而界面继续展示旧清单且不提供重试控件。 | 两个 RC3 Linux 安装包均通过中断清单读取校验，保留旧清单并成功完成重试。[清单恢复](verification/draft-linux/README.md#storage-and-picker-recovery) |
| 独立文章缓存目录 | RC2 仅展示简要文章行，且只在单篇文章详情中暴露各组成项大小。 | 两个 RC3 Linux 安装包均已内置并在双布局下验证独立缓存目录。[目录校验](verification/draft-linux/README.md#all-article-cache-catalog) |
| 语言设置视觉一致性 | RC2 Web 在线框图要求开关的位置显示了方形复选框，且双客户端在英语 IPA 上方使用了泛化标题。 | RC3 已加入本地化分组与开关。RC4 之后的草稿将“打字统计”置于共享标题旁，并在双布局下恢复键盘焦点与初始滚动位置；冷启动 Flutter Chromium 运行已验证按 Tab 可将离屏操作滚入视口。RC5 之后的设置布局还将数据操作与共享打字设置分离，并在 36 次往返中稳定恢复焦点。草稿在日语与英语宽屏下直接展开全部 3 项共享课文解读开关，且跨学习档案与重启持久化均已验证。竖屏每日目标与参考语言入口现成对排布，返回两入口及学习语言选择器的键盘导航均已通过。真机无障碍校验仍待完成。[当前设置页](verification/draft-linux/README.md#language-sections-and-switches-in-the-draft) · [原生设置页截图](verification/draft-linux/README.md#native-english-and-korean-settings) |
| 打字期间 Web 悬停提示框行为 | RC4 在朗读提示框可见但独立打字输入框持有 DOM 焦点时，按 Escape 会直接关闭查词弹窗。 | 草稿改为优先关闭提示框。真实指针与键盘输入在 Linux 浏览器双尺寸下均已通过，且完整保留焦点与部分练习进度。需在原生 WebView 中复测。[专注模式验证](verification/draft-linux/README.md#focus-mode-controls) |
| URL 提取失败后的 Flutter 焦点 | 在原生 RC4 中，指针触发的抓取返回 403 或 503 后，按 Enter 可能没有可用的重试动作。 | RC5 之后的草稿会将焦点恢复至“获取文章”按钮。双编译浏览器客户端配合真实引擎在双宽度下均完成重试并恢复焦点来源。完整 Flutter 竖屏套件中先前的合成发现搜索超时仍待处理。需在目标 WebView 上复测。[URL 重试证据](verification/draft-linux/README.md#pointer-fetch-failure-and-keyboard-retry) |
| Flutter Linux 原生文章文件选择 | 在 RC2 Flutter Debian 安装包中，于真实 GTK 对话框选择有效 EPUB 或 TXT 后，GTK 关闭但导入表单仍为空白；Web 端则接受同一 EPUB 并在取消时保留已选章节。 | 已在草稿中修复。真实原生 Flutter GTK 成功选择 EPUB 与 TXT，并在双布局下于取消时保留已填表单；打包后的 Flutter RC3 安装包亦通过相同原生校验。Android 与 iOS 原生文件选择仍待验证。[草稿修复](verification/draft-linux/README.md#flutter-article-file-selection-after-rc2) · [原生对话框](verification/draft-linux/README.md#native-article-and-export-dialogs-in-rc2) |
| Android Flutter 启动 | Android 11 自带 WebView 83 会显示本地化的 CanvasKit 升级提示。软件模拟器上更新后的 WebView 提供方在 Flutter Typologue 与独立 WebView Shell 中均触发原生断言或渲染器丢失；Android 16 模拟器亦报告渲染器陷阱。 | 将当前 Flutter APK 安装至具备正常新版 WebView 的受支持真机，记录提供方版本、冷启动学习页及竖屏键盘交互；若再次启动失败，需与系统 WebView Shell 对比排查。[Android 竖屏运行时](verification/android.md#portrait-runtime) |
| Android 本地推理延迟 | 在 Android 11 软件模拟器上，短句 INT8 OPUS-MT 翻译成功而长句超时；恢复后的本地模型翻译与课文概览触及 60 秒上限；韩语整模型语音探针耗时 210 秒且无音频输出，尽管音素化器与离线文件选择器预览正常工作。 | 在 ARM64 真机上复测完整安装、激活、句子与单词朗读、较长句子翻译以及解读恢复，记录相同负载下的首结果延迟、超时行为与内存占用。[Android 翻译](verification/android.md#dedicated-sentence-translation) · [Android 韩语 eSpeak](verification/android.md#korean-espeak-frontend) · [Android 本地模型](verification/android.md#local-language-models) |
| 发现页刷新被缓存读取反超 | 若旧缓存响应晚于刷新返回，两个 RC5 客户端均可能还原过时的订阅列表；Flutter 端还可能在缺席条目重新出现后重新打开旧预览。 | 双客户端草稿均对已刷新快照加保护，并在选中条目离开快照时关闭预览。Chromium 配合真实守护进程验证了延迟旧响应、空来源轮换与条目重现。[刷新时序](verification/draft-linux/README.md#refreshing-while-an-older-cache-read-is-pending) |
| 发现页展示已被取代缓存读取的错误 | 若较早的缓存调用在刷新展示新文章后才返回错误，两个 RC6 前端均可能弹出操作失败提示。 | RC6 之后的双前端均清除了该过期失败场景。Chromium 验证了新列表与来源选择保持可见，而当前缓存调用的错误仍会正常上报。需在打包原生客户端复测。[过期失败校验](verification/draft-linux/README.md#failure-from-a-superseded-discover-cache-read) |
| 切换学习语言后出现 Web 订阅错误 | RC7 Web 在切换至英语发现页后，仍可能报告先前日语来源列表或刷新投递的失败；精确安装包在双原生宽度下均复现了该问题。 | RC7 之后的草稿在展示错误前校验当前发现页请求与状态。Chromium 及提交 `f4e8558` 的原生 WebKitGTK 包在 430 与 1320 像素下均通过两项操作；当前语言失败仍正常提示且保留既有标题。需在其余原生 WebView 宿主机复测。[语言切换验证](verification/draft-linux/README.md#feed-errors-after-a-discover-language-change) |
| 独立语境诊断 | 5 份冻结 RC6 用例在提示词中产出了 3/3 语法目标与 3/5 单词目标；基线遗漏了日语“锁”义项与韩语 `찾을` 谓词，真实 4B 模型为英语 `May` 同时选中两个互斥义项，最终仅 1 处预期语法结果发布且无预期单词选择发布。 | 草稿真实重跑在两个 r33 版本中均选中了韩语将来预期义项，并在英语许可例句中选中助动词；日语“锁”义项已排在精确出现位置与真实提示词首位。Qwen3 保留了过去时解释但放弃单词选择；starter 在 4 线程重跑前两次触及默认 60 秒上限。更广语义验证、独立学习者评审与真机实测仍待进行。[精确诊断](verification/contextual-linux-quality.md#independent-five-case-rc6-diagnostic) · [韩语检索](verification/contextual-linux-quality.md#korean-prospective-predicates) · [英语助动词](verification/contextual-linux-quality.md#attested-english-permission-auxiliary) · [日语“锁”义项检索](verification/contextual-linux-quality.md#published-japanese-lock-sense) |
| 语境注释中的英语否定助动词 | 在冻结例句 `The pump did not work.` 中，RC6 为 `did` 生成了实义动词 `do` 的解释，并遗漏了水泵的 `work` 义项；starter r33 仅有普通 `do:1` 词条而该位置无带标签助动词词条。 | RC7 之后的草稿优先呈现 `do not` 之后有出版方佐证的谓词，仅在具备对应来源标签时才提供助动词本身，同时保留基础单词列表。真实 Qwen3 选中了 `work:2` 并可原样重开。更广句法与语义评估仍待开展。[否定助动词验证](verification/contextual-linux-quality.md#english-do-not-and-source-attested-auxiliaries) |
| 发现页冷启动输入可能替换 URL 前缀 | 在精确 RC6 Web Linux 安装包中，首次来源加载可能打乱已聚焦发现搜索框的文本选区；挂起真实缓存响应在重渲染时选中了 `https:`，导致后续真实按键产生截断 URL。 | 提交 `851a6b3` 修正后的 Web 安装包在原生 WebKitGTK 中通过折叠与反向选区测试，继续输入仅发送一次精确地址；双宽度均通过冷启动即时输入及 403/503 重试。需在其他目标 WebView 复测。[冷启动搜索框证据](verification/draft-linux/README.md#cold-discover-url-entry-in-the-rc6-web-package) |
| 相对 Atom URL 与不可用备选链接 | 当订阅源提供 `xml:base` 时，RC5 可能按错误目录解析相对 Atom 条目，且首个不可用的备选链接会遮蔽后续有效链接。 | 草稿正确应用有效订阅地址与 XML Base 作用域，并选取首个公开文章 URL。受控 Chromium 验证了来源轮换后的修正导入与离线重开。需在其他传输层与目标宿主机复核。[Atom 验证](verification/draft-linux/README.md#atom-alternate-links-and-scoped-xml-base) |
| Atom 发布日期 | 当更新字段排在前面时，RC5 可能将 Atom 更新日期误显示为发布日期。 | 草稿优先采用有效发布日期字段，仅在缺失时回退至更新日期。受控 Chromium 验证了展示日期、新导入来源元数据与离线重开。[Atom 日期证据](verification/draft-linux/README.md#atom-publication-dates) |
| Web 参考语言与片段图标 | RC5 在参考语言排序、移除及片段边界调整按钮上使用了字体字形。 | 草稿改用带明确标签键盘操作的本地 Material Icons。Chromium 在 3 种宽度下验证了功能与 44 像素目标尺寸。需在原生 WebView 复测。[参考语言与片段控件](verification/draft-linux/README.md#reference-and-portion-action-icons) |
| Web 参考语言继承控件 | RC5 将参考语言继承控件绘制为复选框，按 Space 重渲染页面后会丢失键盘焦点。 | 草稿将其显示并暴露为开关；键盘切换可稳定保留焦点、同步更新自定义槽位可用性，并在 3 种宽度下跨刷新保留已保存的日语覆盖配置。原生读屏校验仍待进行。[参考语言控件](verification/draft-linux/README.md#reference-and-portion-action-icons) |
| 片段语言模式布局 | 在本草稿之前，Web 与 Flutter 在双宽度下均将模式按钮或标签置于作品标题下方，且 Flutter 参考语言选择器的标签与聚焦按钮分离。 | 双草稿均采用成对模式样式与宽屏标题对齐。Chromium 最低至 320 像素宽度验证了两种模式、具名选择器、真实键盘操作及独立参考视图。需在原生目标宿主机复测。[片段语言控件](verification/draft-linux/README.md#portion-language-controls) |
| 片段重规划后的 Web 焦点 | RC7 Web 将规划偏好渲染为复选框，重规划成功后会替换控件并在双原生布局下丢失键盘焦点。 | RC7 之后的 Web 开关无论切换为何值均保留焦点，除非学习者主动聚焦其他控件。Chromium 与提交 `f4e8558` 的原生 WebKitGTK 释放真实挂起预览响应，并在双宽度下验证了原始区间与焦点保留。需在其余原生 WebView 宿主机复测。[片段规划控件](verification/draft-linux/README.md#keyboard-focus-during-portion-replanning) |
| 模型凭证恢复在释放后仍报忙碌 | RC5 之后首次完整套件运行在注册表事务结束后仍返回 `busy`，保留的重复文件描述符在 Linux 上稳定复现了该故障。 | 草稿在注册表事务结束时显式解锁。专项回归验证了事务期间返回有效忙碌响应以及事务结束后精确恢复凭证。需在打包宿主界面中复测受管模型恢复。[模型凭证恢复](verification/draft-linux/README.md#model-receipt-lock-recovery) |
| NHK Easy 实时订阅访问 | 随附注册表默认禁用 NHK Easy；记录中的旧版 JSON 请求返回 HTTP 401，且部分 NHK 文章条目存在出版方条款拦截页。Linux 已离线验证完整 BBC 文章及独立的 NHK 主站 RSS 刷新。 | 启用前需取得经授权的公开 NHK Easy 路径，并验证抓取、已保存文章重开与刷新被拒后的内容保留；将精确的阶段 1 富士山片段真机校验保留为独立验收用例。[订阅行为](design/architecture/runtime-and-language-packs.md#imported-articles-and-public-sources) · [路线图](design/product/roadmap.md#phase-1-responsive-typing-core--enginebridge-skeleton-mvp) |
| 语境单词候选召回 | r31 两版语言包均遗漏了韩语 사고 싶지 않았다 中的受支持购买动词、日语 電話を切った 中的挂电话义项，以及英语 booked a room 中的预订动词；4 条诊断句产出 4/4 预期语法结构与 1/4 预期词汇义项。 | 草稿通过索引语法解析韩语动词并恢复日语挂电话义项（同时保留精确链接）；独立打包的 r32 词典为英语预订义项建立索引并保留名词与形容词区分，两版 r32 现均在基础引擎中暴露全部 4 个词汇目标，且两个 RC3 Linux 安装包已通过真实 GTK 语言包安装与 r32 激活。需在目标真机重跑并完成更广独立黄金集评测。随后的 Qwen3 4B r32 重跑完成并选中了日语与英语目标义项；扩大后的 6 用例运行仍遗漏部分单词候选并产出若干错误注释。下一草稿在同一提示词预算内找回 3 个日语谓词义项，使扩展集达到 6/10 预期单词候选；现已进一步解析由已发布否定、不能与禁止句型锚定的韩语谓词，并将经佐证的日语授受义项纳入有界提示词，6 用例草稿回放现保留全部 10 个预期词义与全部 8 处语法匹配（含韩语宾语与禁止动词）。扩展集仍需在真实模型与目标真机上开展词义选择与语义准确率独立评估。[扩展用例](verification/contextual-linux-quality.md#bounded-contextual-notes-and-expanded-evaluation) 两档 Qwen2.5 均保留基础卡片并返回空叠加层；Qwen3 4B 返回 6 处叠加层，经审阅其中 3 处准确完整。[语境质量证据](verification/contextual-linux-quality.md) |
| 生成解读的语义与归因 | 两档 Qwen2.5 在 Linux 夹具集中均出现语义错误；在 VOA 第 3 课后续测试中，Qwen3 亦在代词注释中混淆了说话人与听话人（引擎保留经佐证义项并省略无依据注释）。英语对话引文修复保留了更多精确原文行。句子翻译校验可拦截复现的日期、计数与英里误转千米错误，但其他单位、专名与语法主语仍可能被改动。 | 跨日语、韩语与英语重跑黄金集，分别统计候选召回率、采纳精确率、原文跨度与解释质量，覆盖长文段落、说话人轮次、文字拼写数量、单位、否定与参考语言复用，并确保请求失败时编撰练习与基础卡片始终可用。[Linux 模型评估](verification/phase3-qwen25-linux.md) · [对话结果](verification/draft-linux/README.md#bundled-english-dialogues) · [发布评估](design/subsystems/local-analysis.md#6-runtime-evaluation-and-acceptance) |
| 语境注释展示 | 旧解码器将所有注释硬截断为 40 字符；6 用例 r33 模型运行还暴露了一例英语解释在词数上限处恰好遇到空格，裁剪后沦为更短的不完整残句。 | 草稿约束精确 ID 与跨度、在裁剪前校验注释长度并抑制旧缓存注释中观测到的截断残尾，同时保留有效单词选择。早期真实运行曾为否定动词选中名词并将助动词描述为主动词；下一草稿在相邻英语否定词后采用带来源标签的动词，对等离线模型重跑正确选中了挂电话动词。需评审更广语义准确率与目标真机表现。[真实 r33 评估](verification/contextual-linux-quality.md#actual-r33-model-results-and-whitespace-at-the-note-limit) |
| 日语神经语音可懂度 | 搭配 Open JTalk 的独立 Kokoro `jf_alpha` 试听探针在日语 ReazonSpeech 中还原了全部 8 条选定读音，而 Whisper tiny 及其他音色或前端组合仍有偏差，包括《我是猫》（*I Am a Cat*）开篇。当前后端已拒绝恒定 PCM 并在试听中保留主题助词提示。 | 需独立听审留存片段，并验证兼容的可分发版本、真实学习与资源预览以及受支持硬件上的原生生命周期。[Kokoro 试听](verification/draft-linux/README.md#kokoro-japanese-audition) |

## 各宿主平台验收门槛

| 目标平台 | 已有证据 | 下一步验收运行 |
| --- | --- | --- |
| Linux x86_64 | RC10 通过原生学习、延迟保存、独立韩语练习与离线 VOA 第 6 课播放；两个浏览器变体均在 Chrome 与 Firefox 中保留暂停断点，两个 Jammy 守护进程加载均通过 EPUB。早期原生候选版覆盖了专注模式、个人记录、备份以及通过 GTK 导入 expanded 语言包与专用翻译模型。聚焦热查询在实测 Linux 宿主机上满足 5 ms 以内。 | 复核原生资源提供方更新与可恢复故障，使用发布版语言包在更多代表性宿主机上测量词典延迟，并完成模型质量与其余界面状态的资质验收。[Linux 证据](verification/draft-linux/README.md#stabilization-candidate-015-rc10) · [词典实测](verification/phase2-dictionary-linux.md) |
| Android | 在 Android 11 模拟器上完成了 Web 界面与多项原生流程验证、APK 签名与对齐，以及存在上述启动限制的 Flutter 交叉构建。 | 在具备正常 WebView 的受支持真机上运行双前端，验证外接物理键盘、日语输入法组合输入、触控重开、文件选择与备份、系统与神经语音朗读，以及推理过程中的中断处理。[Android 验证](verification/android.md) |
| iOS 与 iPadOS | 在 Linux 环境下完成了多项原生桥接与运行时的交叉构建与链接探针。 | 使用 macOS 与 Xcode 构建并签名双前端，随后在 iPhone 与 iPad 实机验证干净离线启动、Files 选择与取消、废纸篓行为、ZIP 与 CSV 迁移、键盘与组合输入、订阅刷新与离线重开，以及语音与模型生命周期。[iOS 验证](verification/ios.md) |
| Windows 与 macOS | 已通过 Wine 搭配 Linux 浏览器验证 Windows x86_64 守护进程与启动流程；已完成 Apple Silicon macOS 守护进程与桌面壳交叉构建、归档检查与启动器帮助输出。 | 在各自原生宿主机上启动原生安装包与解压后的浏览器归档，核验 Chrome 与 Firefox、含空格与 Unicode 的路径、断点刷新、原生选择器与文件移除、系统语音及资源运行时。[桌面浏览器证据](verification/draft-linux/README.md#windows-and-macos-browser-archives) · [桌面系统语音](verification/draft-linux/README.md#system-speech-resources) |

整体设计仍需补齐精确的阶段 1 片段实机运行、阶段 2 订阅抓取到离线学习的更广平台确认、阶段 3 解读与回顾黄金集在最低配置设备上的资质验收，以及阶段 4 移动端键盘与原生桌面浏览器校验。r36 内容清单涵盖 14 篇短课与 2 篇当前完整作品；精选试点仍需更广来源覆盖、独立听审与学习者评估，知识图谱亦需更广泛的已审核关联关系。试点清单（`typologue-resources: README.md#revision-35-voa-location-dialogue`）· [开发进度](DEVELOPMENT_PROGRESS.md) · [路线图](design/product/roadmap.md)

两个精确 RC7 Linux 安装包均通过原生归档回顾滚动与返回原文校验，以及竖屏标准学习模式语法锚点校验。早期语法测试曾等待应用已跳过的课文概览，修正后的夹具已接受直接进入学习页；Flutter 重跑在点击返回后相对可见页眉校验了卡片位置。[回顾页签校验](verification/draft-linux/README.md#passage-review-tab-positions) · [语法锚点回放](verification/draft-linux/README.md#scrollable-grammar-in-standard-study)

## 恢复开发与验证

在 `app/` 目录下，准备好 starter 语言包与固定版本工具链后，运行共享测试套件并构建两个 Linux 浏览器归档。

```sh
npm test
npm run build -- web --browser
npm run build -- flutter --browser
```

如需构建并验证 Linux 原生候选版，请在 `app/` 目录下运行 `bash scripts/verify_linux.sh`。原生冒烟驱动支持 `--epub`、`--authored-ruby`、`--resource-releases` 与 `--shortcuts` 参数以执行专项回归。打包请遵循各平台构建方案，并在任何依赖可选模型或语音运行时的结果中明确标注其版本与配置。验证命令（`typologue-app: README.md#verification`）· 平台构建方案（`typologue-app: README.md#build-and-run`）

每次提交均须同步更新交接记录与进度矩阵，在同一变更中记录行为改动、精确通过的校验项与未闭环证据，随后核查提交与工作区状态。保留候选归档、清单、验证记录以及仍在使用的唯一模型或语言包夹具；检查残留进程，仅清理已确认的可再生构建缓存；保持 Git 历史与构建产物位于本地。[开发进度](DEVELOPMENT_PROGRESS.md)
