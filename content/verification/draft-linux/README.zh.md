# 草案 1 Linux 截图

以下截图展示了两个 Linux 前端在 Tauri WebKitGTK 中的运行效果。宽屏窗口为 1320 × 880 像素，大多数竖屏截图为 390 × 740 像素，课文概览、专注模式和专注模式查词截图为 430 × 920 像素。学习界面截图在标准学习、专注模式和专注模式查词中均保留了部分输入的罗马音。主题助词检查点显示了 `ha (wa)` 注释以及当前高亮的 `ha` 按键提示。短课生成摘要截图展示的是 0.1.3 版本下 Qwen3 4B 的实际输出，完整作品截图则基于 0.1.4 版本。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 我的练习 | [宽屏](web-library-wide.png) | [宽屏](flutter-library-wide.png) |
| 发现 | [宽屏](web-discover-wide.png) | [宽屏](flutter-discover-wide.png) |
| 课文概览 | [宽屏](web-overview-wide.png) 与 [竖屏](web-overview-portrait.png) | [宽屏](flutter-overview-wide.png) 与 [竖屏](flutter-overview-portrait.png) |
| 参考语言 | [宽屏](web-references-wide.png) | [宽屏](flutter-references-wide.png) |
| 主题助词 | [宽屏](web-particle-wide.png) | [宽屏](flutter-particle-wide.png) |
| 标准学习 | [宽屏](web-study-wide.png) 与 [竖屏](web-study-portrait.png) | [宽屏](flutter-study-wide.png) 与 [竖屏](flutter-study-portrait.png) |
| 学习时生成的摘要 | [宽屏](web-generated-summary-wide.png) | [宽屏](flutter-generated-summary-wide.png) |
| 专注模式 | [宽屏](web-focus-wide.png) 与 [竖屏](web-focus-portrait.png) | [宽屏](flutter-focus-wide.png) 与 [竖屏](flutter-focus-portrait.png) |
| 专注模式查词 | [宽屏](web-focus-lookup-wide.png) 与 [竖屏](web-focus-lookup-portrait.png) | [宽屏](flutter-focus-lookup-wide.png) 与 [竖屏](flutter-focus-lookup-portrait.png) |
| 课文练习完成 | [宽屏](web-completion-wide.png) | [宽屏](flutter-completion-wide.png) |
| 资源来源 | [宽屏](web-resources-wide.png) | [宽屏](flutter-resources-wide.png) |
| 设置 | [宽屏](web-settings-wide.png) | [宽屏](flutter-settings-wide.png) |

## 课文概览进入与返回

`--overview-entry` 原生冒烟测试在两个前端上均从“我的练习”打开了《我是猫》。即使此前滚动过练习列表，概览页标题仍从顶部打开；在 430 × 540 像素下点击返回后，原本所在条目会恢复到同一滚动位置。打开并离开概览页会保持练习会话列表为空。点击开始会创建一条会话并接受部分输入的 `wa`，从标准学习进入概览再返回后仍会保留该输入。在发现页中，返回会恢复此前选中的宽屏预览；其概览页会使同一条已保存的练习保持暂停，直到点击开始将其重新激活。Web 测试还在学习概览页面派发了 `page-hide` 事件，并验证了返回后会重新激活完全一致的会话与输入光标。

在两个原生客户端中，通过键盘进入概览会将焦点置于返回按钮，通过键盘返回则会把焦点还原到原本的“我的练习”条目或“发现”预览控件。在概览保持打开的状态下，测试在 1320 像素宽屏与 430 像素竖屏之间双向切换视口：点击返回后焦点落在对应的“发现”卡片上，点击开始仍可继续同一份部分输入答案。Web 测试还将一次“发现”刷新响应延后至概览打开后才放行，并验证了在响应重绘界面后焦点依然停留在返回按钮上。

在 430 × 540 像素下，当最后一条译文向上滚动到操作栏上方时，两个客户端都在导航栏上方维持了全宽的“开始”按钮；该按钮在滚动过程中保持高度固定，而在更宽的布局下则会放置在阅读内容下方。

引擎回归测试会读取两条原句及其语音可用性，校验未读课文的书库与会话列表均保持不变，并拒绝过期的修订版本。读取已暂停的练习会返回其精确的检查点，同时保持会话列表不变。

Chromium 通过本地回环启动器对两个编译后的前端重复了宽屏流程。当一条预览响应被延后至导航到“设置”页面之后才到达时，“设置”页面保持打开，且未为该未读课文创建会话。

### 摘要翻译重试

在 `--summary-translation-retry` 运行中，一个确定性本地模型提供方针对《我是猫》节选的摘要返回了无效的英文译文，并使首次重试失败。两个前端均保留了日语摘要和中文译文，显示英文重试操作，并在随后将恢复的英文文本与中文文本并列展示。在 390 × 540 像素下，生成中的英文行与已就绪的英文行均可滚动至全宽“开始”按钮上方，且该按钮在整个更新过程中始终固定。精简缓存后，重新打开概览可单独为英文译文触发准备流程。调用轨迹在这些操作期间仅记录了一次摘要生成与一次中文翻译。练习检查点与摘要校验值保持不变。引擎回归测试还验证了摘要被清除后对过期摘要校验值的拒绝逻辑。

键盘激活操作将焦点从英文重试按钮移动到其生成中状态行；重复失败后，焦点回到重试操作上。成功重试则在生成中状态、译文就绪以及 1320 与 390 像素之间的视口切换期间始终维持同一行上的焦点。在从已保存句子进入的概览中，测试在放行响应前将焦点从生成中状态行移至返回按钮；英文译文到达后，返回按钮依然保持焦点。

两个原生前端均在启用概览数字校验的前提下通过了该流程。独立的 Qwen3 与确定性引擎测试覆盖了合法的小数数量以及在摘要翻译开始前对异常数据的拒绝。[数字校验](../phase3-qwen25-linux.md#numerals-in-generated-overviews)

| 状态 | Web | Flutter |
| --- | --- | --- |
| 英文译文可重试 | [宽屏](web-summary-translation-failed-wide.png) 与 [竖屏](web-summary-translation-failed-portrait.png) | [宽屏](flutter-summary-translation-failed-wide.png) 与 [竖屏](flutter-summary-translation-failed-portrait.png) |
| 英文译文生成中 | [宽屏](web-summary-translation-pending-wide.png) 与 [竖屏](web-summary-translation-pending-portrait.png) | [宽屏](flutter-summary-translation-pending-wide.png) 与 [竖屏](flutter-summary-translation-pending-portrait.png) |
| 两种译文均已就绪 | [宽屏](web-summary-translation-ready-wide.png) 与 [竖屏](web-summary-translation-ready-portrait.png) | [宽屏](flutter-summary-translation-ready-wide.png) 与 [竖屏](flutter-summary-translation-ready-portrait.png) |

### 摘要原文依据

同一组原生冒烟测试在节选的生成摘要中使用键盘展开了“原文依据”。已保存的引用顺序为第二句在前、第一句在后。两个客户端均按该顺序展示了两句原文及其固定假名与罗马音。在视口变化以及关联概览接收到待到达译文时，展开区域均保持打开状态。竖屏滚动可将两句引用原文都滚动到“开始”按钮上方。学习者的练习检查点保持不变。

长篇概览引擎测试接收了一个首句位于源文章索引 1 处的选段，在该选段内解析出两个已发布的证据索引，随后在摘要及其译文提交后重启引擎。重新打开时直接从磁盘返回相同的摘要、引用与译文，未发起新的推理请求。

| 展开的原文依据 | Web | Flutter |
| --- | --- | --- |
| 课文概览 | [宽屏](web-summary-sources-wide.png) 与 [竖屏](web-summary-sources-portrait.png) | [宽屏](flutter-summary-sources-wide.png) 与 [竖屏](flutter-summary-sources-portrait.png) |

### 分块全篇概览

在 Linux Chromium 中，两个编译后的前端均通过回环守护进程打开了 VOA 第 2 课的全部 23 个句子。受控的本地运行器挂起了第一个分块，以便客户端先展示语言包摘要并保持“开始”按钮可用；随后在对应提交完成后，两个客户端均展示了汇总后的概览及其中文译文。引擎回归测试在分块挂起期间接受用户输入，核对到达每个提示词的句子序号，并从磁盘重新打开完全一致的摘要、译文与检查点。长文回归测试则验证了较大的未规划文章不会调度全篇概览，且已确认的选段仅向模型提供自身包含的句子。

| 状态 | Web | Flutter |
| --- | --- | --- |
| 准备摘要中 | [竖屏](web-whole-overview-pending-portrait.png)、[宽屏](web-whole-overview-pending-wide.png) | [竖屏](flutter-whole-overview-pending-portrait.png)、[宽屏](flutter-whole-overview-pending-wide.png) |
| 本地摘要与译文 | [竖屏](web-whole-overview-ready-portrait.png)、[宽屏](web-whole-overview-ready-wide.png) | [竖屏](flutter-whole-overview-ready-portrait.png)、[宽屏](flutter-whole-overview-ready-wide.png) |

Qwen2.5 1.5B Linux CPU 试运行提交了完整的两篇 VOA 课文。第 1 课生成了两条与原文一致的注释，但其汇总错误地将 Pete 描述为与 Anna 一起搬进了新公寓。第 2 课的一条注释误判了谁刚来到华盛顿，并截断了地名。该轮试运行结束时，第 2 课的汇总与生成的译文仍未完成验证。当时这两处错误均通过了校验。

在调整提示词与语法约束后，使用 Qwen2.5 1.5B 根据第 1 课两条已记录的注释重放汇总生成时，正确保留了仅 Anna 一人搬家的事实。针对第 2 课第一个分块的单独重放保留了完整拼写 `D.C.`，但仍将“刚来此地”归属给了 Jonathan 与 Anna 两人。这些重放验证了对应的生成阶段。引擎回归测试覆盖了完整首字母缩写、截断形式以及紧跟在首字母缩写后的第二句。

### 英语对话主语指代

在第 31 版入门语言包下，固定版本的 Qwen2.5 1.5B AVX2 伴随程序再次将“刚来到 D.C.”同时归属给了 Jonathan 与 Anna。模型引用了第 1 至第 4 行原文，而原文明确指出 Pete 所描述的对象是 Anna。新的校验机制在启动至失败耗时 4.18 秒后拒绝了该开篇注释，结果中未包含摘要，且运行器仅被调用了一次。[VOA 第 2 课原文](https://learningenglish.voanews.com/a/lets-learn-english-lesson-2-hello/3113733.html)

在基于第 31 版入门语言包的 VOA 第 2 课离线守护进程测试中，受控运行器将开篇注释对 Anna 的描述同时归属给了 Jonathan 与 Anna。引擎使该步骤失败，未存储该注释也未调度翻译。重试后接受了仅针对 Anna 的描述并提交了两条注释。随后运行器在最终汇总中将同一描述归属给了 Pete；引擎保留了已校验的两条注释，扣留了该汇总，并仅重试汇总阶段。修正后的汇总引用了最后一句发言与原始描述，其简体中文翻译是唯一发起的翻译请求。重新打开时无需调用运行器即返回了相同的结果以及从 0 开始的原句序号（`22`、`3`）。Rust 回归测试针对短篇摘要、分块注释以及基于注释的汇总验证了同样的主语归属检查。

固定版本的 Qwen3 4B AVX2 伴随程序在 6 个 CPU 线程下，开篇注释耗时 10.77 秒，结尾注释耗时 13.49 秒，最终汇总耗时 8.55 秒。引擎在 33.62 秒后返回了就绪的摘要，正确将 Jonathan 与 B4 关联、将 Anna 与 C2 关联。重新打开时无需推理即返回完全相同的摘要与引用。最终摘要中对 Anna 的引用指向了她正前往 C2 的那一句，而前文明确说明她住处的句子本能更直接地支撑这一细节；结尾注释曾误读了谁住在 C2，这超出了简单重复描述检查的范围，而最终汇总并未包含该错误。[VOA 第 2 课原文](https://learningenglish.voanews.com/a/lets-learn-english-lesson-2-hello/3113733.html)

### 英语对话汇总中的直接引用

在第 31 版入门语言包与 Qwen3 4B 下，VOA 第 2 课的开篇注释引用包含了两位说话人陈述各自公寓位置的句子。此前最终汇总步骤仅从该注释中取用第一条引用；扩展后的输入纳入了第二条引用，即第 11 行 Anna 的陈述。最初的提示词试验仍只引用结尾并推断两人在公寓见面；最终提示词保留了两个公寓编号，并引用了第 10、11 行以及结尾的第 22、23 行。第 22 行的告别并未为位置信息提供额外证据。原文上下文操作将每个已发布的序号解析到了对应的原始台词与说话人。[VOA 第 2 课原文](https://learningenglish.voanews.com/a/lets-learn-english-lesson-2-hello/3113733.html)

在第 4 课中，修订后的摘要说明 Anna 确认自己有笔并提议去喝咖啡，其两条引用恰好定位到结尾的两句发言。两次离线试验均复用了此前提交的所有原文注释，仅新的最终汇总阶段调用了模型。重新打开时返回相同的文本与引用，未产生额外调用。Rust 回归测试验证了对早期引擎注释指纹的复用、原句顺序、去重逻辑以及 768 字节上限。[VOA 第 4 课原文](https://learningenglish.voanews.com/a/lets-learn-english-lesson-4/3168920.html)

## 本地浏览器模式

Chrome 158.0.8127.107 与 Firefox 161.0.1 从独立的工作目录打开了解压后的 Linux Web 与 Flutter 压缩包。打包启动器使用了内置的第 28 版入门语言包与显式指定的配置文件目录。四次运行均在《我是猫》中输入了 `waga`，从宽屏切换至竖屏，等待概览更新，并在浏览器刷新与启动器重启后恢复了同一会话及部分输入内容。Chrome 中的竖屏视口宽度为 390 像素，Firefox 中为 500 像素。浏览器构建与启动（`typologue-app: README.md#local-browser-mode`）

优化版 Linux Web 压缩包也通过了 Chrome 工作流测试，其守护进程使用 Ubuntu 22.04 glibc 2.35 加载器与系统库打开了内置语言包。

| 浏览器 | Web | Flutter |
| --- | --- | --- |
| Chrome | [宽屏](chrome-web-wide.png) 与 [竖屏](chrome-web-portrait.png) | [宽屏](chrome-flutter-wide.png) 与 [竖屏](chrome-flutter-portrait.png) |
| Firefox | [宽屏](firefox-web-wide.png) 与 [竖屏](firefox-web-portrait.png) | [宽屏](firefox-flutter-wide.png) 与 [竖屏](firefox-flutter-portrait.png) |

### Windows 与 macOS 浏览器压缩包

Windows x86-64 交叉构建生成了包含 `typologue-daemon.exe` 的浏览器 TAR 包。在 Wine 10 下，Windows 版 Node.js 22.15.0 与 Windows 守护进程向 Linux 版 Chrome 和 Firefox 提供了两个编译后的前端页面，且启动器与配置文件路径中均包含空格和 Unicode 字符。四次浏览器运行均测试了打字输入、竖屏布局、概览等待、页面刷新与启动器重启，并保持相同的已保存检查点。该构建产出的 Web 压缩包在解压后也通过了 Chrome 工作流。Windows 原生 Chrome 与 Firefox 仍有待验证。

面向 Apple Silicon 的 Web 压缩包包含以 macOS 11.0 为部署目标链接而成的 ARM64 守护进程。解压后的可执行文件、UI 文件及入门语言包经 SHA-256 校验与构建产物一致，且从解压目录之外执行 `node launch.mjs --help` 可正常解析。在 macOS 原生 Chrome 与 Firefox 中启动守护进程并使用该压缩包仍有待宿主机验证。

### 稳定候选版 0.1.5

两个 Debian 安装包与两个浏览器压缩包均基于干净源码 `3c0198cb6be28cf3f7166457a643f6e97a198f9d`，采用 Linux x86_64 glibc 2.35 sysroot 与第 31 版入门发布包构建。可执行文件引入的最高 glibc 符号版本为 2.34。两个 Debian 安装包均在宿主机 WebKitGTK 运行时下打开，并在日语和英语学习轨上通过了原生默认打字与回顾工作流。冒烟驱动使用了新版参考语言选择器，在 Web 应用中居中定位回顾操作控件，并在布局变化后等待 Flutter 语义控件稳定。两个原生前端均通过宿主机及 Jammy WebKitGTK 导入了选定的 EPUB，且都在原生宿主机上完成了入门韩语对话的全部四行练习。

解压后的 Web 与 Flutter 浏览器压缩包从独立工作目录启动，并使用了包含空格与 Unicode 字符的配置文件路径。Chrome 158 与 Firefox 161 均展示了两种布局，在《我是猫》中输入了 `waga`，并在浏览器刷新与启动器重启后恢复了相同的部分输入。启动器与运行时报告了完全一致的候选提交哈希与内置语言包版本。[候选包与 SHA-256](../../HANDOFF.md#build-checkpoint)

### RC14 之后的构建产物目录更名

2026-12-10，构建与验证输出根目录在 `.gitignore`、`app/scripts/`、`app/native/` 及现行文档中统一从 `app/.artifacts/` 更名为 `app/artifacts/`，使打包交付物无需前导点即可直接可见。下文早先的验证章节（`RC1` 至 `RC14` 以及历史语言包记录）作为当时节点证据保持原样未作改动；保留的 `0.1.5-rc.14` 候选压缩包现位于 `app/artifacts/candidates/0.1.5-rc.14/` 下。

### 稳定候选版 0.1.5-rc.14

两个 Debian 安装包与两个浏览器压缩包均源自干净标签 `v0.1.5-rc.14`（`4a6edf6d12cc819fcd654a9953f8af3f3240ccef`），基于 Ubuntu 22.04 glibc 2.35 sysroot 与已校验的入门版 r37 清单（`2899761501148b6d0bb6928ce82dd103994d2f7f58fa5259d1b0d761636ced88`，包含全部 1,074 个载荷文件）构建，并包含 Web 与 Flutter 阅读排版及视觉对齐修复。四个 x86-64 二进制文件最高仅依赖 `GLIBC_2.34`，且均可在 Jammy glibc 2.35 加载器下干净加载。两个打包浏览器压缩包均针对其内嵌的入门版 r37 运行了真实的 Chrome 158 键盘端到端测试（`iraltusyaimase` -> 第 1 句，0 错误，重载后精确保留，干净标签 `v0.1.5-rc.14`），其中 Web 测试还额外验证了说话人到罗马音间距小于 10 px 以及标点基线偏移为 0 px。`app/.artifacts/candidates/0.1.5-rc.14/` 中的全部六个汇总候选包均通过了 `sha256sum --strict --check SHA256SUMS`。RC14 的私有构建临时文件已立即清理，UI 暂存与审计缓存清理共回收 88.4 MiB 空间且无残留进程。[RC14 检查点](../../HANDOFF.md#candidate-015-rc14) · [阅读排版打磨](#reading-typography-and-cross-frontend-visual-polish)

### 稳定候选版 0.1.5-rc.13

两个 Debian 安装包与两个浏览器压缩包均源自干净标签 `v0.1.5-rc.13`（`0c7754cda623fa569dc1b5308e6670f8e10285c3`），基于 Ubuntu 22.04 glibc 2.35 sysroot 与已校验的入门版 r37 清单（`2899761501148b6d0bb6928ce82dd103994d2f7f58fa5259d1b0d761636ced88`）构建，包含全部 1,074 个载荷文件，其中包括内嵌的 `romaji/japanese-romaji.json`（`ba02bb3f30105a73526121bd3d3c3855c6bc8731d6eb7e2a3f1656c797273cc8`）。四个 x86-64 二进制文件最高仅依赖 `GLIBC_2.34`，且均可在 Jammy glibc 2.35 加载器下干净加载。两个打包浏览器压缩包均针对其内嵌的入门版 r37 运行了真实的 Chrome 158 键盘端到端测试（`iraltusyaimase` -> 第 1 句，0 错误，重载后精确保留，干净标签 `v0.1.5-rc.13`）。`app/.artifacts/candidates/0.1.5-rc.13/` 中的全部六个汇总候选包均通过了 `sha256sum --strict --check SHA256SUMS`。RC13 的私有构建临时文件已立即清理，`/tmp` 与暂存缓存清理共跨 358 个条目回收了 14,487,736,320 已分配字节（13.49 GiB）。[RC13 检查点](../../HANDOFF.md#candidate-015-rc13) · [内嵌日语罗马音验证](#embedded-japanese-lenient-romaji-with-r37)

### 稳定候选版 0.1.5-rc.12

两个 Debian 安装包与两个浏览器压缩包均源自干净标签 `v0.1.5-rc.12`（`c5c373f53243952f51dc1fe74ec32e7c35d1d431`），并携带已校验的入门版 r36 清单（`3cd0b96f0713e9f8e5a592ff4cc5f2947372d209906f86e413589ab5a48807bf`）及全部 1,073 个载荷文件。四个 x86-64 二进制文件最高仅依赖 `GLIBC_2.34`，且均可在 Ubuntu 22.04 glibc 2.35 加载器下干净加载。原生 Debian 安装包通过了默认的 `ja-zh-CN`、`ja-en` 与 `en-zh-CN` 练习、带延迟保存的响应式概览、使用 eSpeak NG 合成的韩语输入（57,578 字节 WAV 在 Web 中推进至 0.205 s、在 Flutter 中推进至 0.221 s）以及实际的 VOA 第 6 课 MP3 播放（1,729,141 字节，分别推进至 0.311 s 与 0.334 s，并在点击返回时暂停且保持检查点不变）。Linux 软件包报告（`app/.artifacts/candidates/0.1.5-rc.12/linux/VERIFICATION.md`）

两个浏览器压缩包均通过了 Chrome 158 与 Firefox 161 在标签页重载和启动器重启后的检查点保留测试、Chrome（双宽度）与 Firefox（宽屏）中的延迟导航保存测试，以及 Jammy glibc 2.35 下的 EPUB 原文与检查点保真测试。原生与浏览器端 Flutter 安装包均通过了早期笔记输入恢复校验（`native-wide`、`native-compact`、`native-personal-wide` 以及浏览器 `cdp-burst`、`compact-cdp-burst` 和 `full-cdp-burst`），精确保留了初始字段与持久化文本 `Keep this sentence from the pinned revision.`。两个浏览器压缩包还完成了日语咖啡馆课程的接续学习、精确 WAV 播放、430 与 1,320 像素下的早期键盘返回与独立检查点验证；RC11 至 RC12 的对话概览迁移使用 Qwen3 4B 重新生成了两份咖啡馆概览，同时保持未标注控件完整无缺。私有 Linux 与笔记临时文件清理共回收 6,100,328,448 已分配字节（5.68 GiB）。Linux 证据（`app/.artifacts/candidates/0.1.5-rc.12/linux/`） · 笔记输入证据（`app/.artifacts/rc12-note-input-20261210/`） · 咖啡馆课程证据（`app/.artifacts/rc12-japanese-cafe-20261210/`）

### 稳定候选版 0.1.5-rc.11

两个 Debian 安装包与两个浏览器压缩包均标识干净标签 `897543feecbfe65617743f33778a247ddedcec85`，并校验了全部 1,008 个入门版 r35 文件。ELF 最高依赖的 glibc 符号为 `GLIBC_2.34`，二进制文件可在 Jammy glibc 2.35 下加载。原生软件包通过了默认学习、带延迟保存的响应式概览、韩语输入以及实际媒体播放。精确的韩语系统合成推进了 57,578 字节的 WAV 播放；Linux 第 6 课重放播放了精确的 1,729,141 字节 VOA MP3，在点击返回时暂停并保持同一练习检查点。Flutter 在输入一次真实的部分按键后，通过打开当前课文并使用其紧凑型概览入口验证了录音播放。Linux 软件包报告（`app/.artifacts/candidates/0.1.5-rc.11/linux/VERIFICATION.md`）

两个压缩包均通过了 Chrome 与 Firefox 在标签页与启动器重启后的检查点恢复测试。Chrome 在两种布局下验证了延迟保存，Firefox 在宽屏下验证了延迟保存。两个 Jammy 守护进程均重放了 EPUB 原文与检查点保真测试。四组原生与四组浏览器宽度组合使用了固定版本的已保存句子 WAV，观测到了实际播放并验证了返回操作会在自然播完前停止播放，每一组都恢复了原本的来源打开控件并保留了检查点。Flutter 受控的延迟音频重放在概览替换来源后创建了零个播放器。已保存来源 RC11 媒体证据（`app/.artifacts/rc11-saved-source-20261210/`）

原生 Web 的完整个人版重放通过。更广泛的原生 Flutter 课程重放在一处较早的界面切换处超时，完整的原生 Flutter 个人版检查则复现了一项已另行调查的笔记输入缺陷。精确范围内的运行结果、更广泛测试的失败轨迹以及清理后的哈希值均已保留。Linux 证据（`app/.artifacts/candidates/0.1.5-rc.11/linux/`）

### 稳定候选版 0.1.5-rc.10

`app/.artifacts/candidates/0.1.5-rc.10/linux/` 中的四个 Linux 压缩包均来自干净提交 `b33185bdf64de10ad878bc56c8936ce96ac922dd`。每个压缩包都包含已校验的入门版 r35 清单及全部 1,008 个载荷文件。四个 x86-64 二进制文件通过了 Jammy 加载器检查，最高依赖 `GLIBC_2.34`。准确的压缩包来源与校验和保存在该目录中。

两个原生 Debian 应用均通过了默认的日语和英语学习轨、独立的韩语练习以及实际的 VOA 第 6 课播放。原生概览暴露了精确的 1,729,141 字节 MP3，并在点击返回时暂停且保留同一检查点。两个浏览器压缩包在 Chrome 与 Firefox 刷新页面和重启启动器后均重新打开了已暂停的学习会话。浏览器延迟保存矩阵与两次 Jammy EPUB 运行都保留了精确有序的记录与检查点。两次初始原生 Flutter 概览探测在窗口放大后使用了此前的紧凑型按钮坐标；被动响应式重放与仅宽屏重放均命中了实际渲染的控件并通过测试。[RC10 软件包检查点](../../HANDOFF.md#candidate-015-rc10)

在精确的 Web 压缩包中，Chrome 标签页在 200% 缩放且宽度为 320 CSS 像素时，获得焦点的定位器与底部导航栏之间留有 55.52 CSS 像素的间距；按 Enter 打开了 `である`，按返回将焦点恢复到同一控件。68 px 的底部滚动内边距仅应用于窄屏标准学习界面。精确的 RC9 与 RC10 守护进程还使用相同的 r35 输入与保留的学习配置文件测试了两个相互冲突的明确星期表述：RC10 扣留了此前两项译文，拒绝了新的冲突响应，并保存了忠实于原文的重试结果。六次受控调用均已完成，重启后无新增调用且保留了相同的部分输入检查点。

#### 调整窗口尺寸后的原生 Flutter 概览

原生 RC10 探测记录到旧的紧凑型按钮中心位于 `[215,153]`。在指针按下时，宽屏概览控件大约位于 `x=202–335`、`y=808–844`，旧坐标落在了空白的 Flutter 视图上；仅调整高度的操作还产生了一条过期的“我的练习”条目。修正后的原生驱动在读取语义树前会等待 Flutter 完成渲染边界更新。四次完整重放点击了当前宽屏按钮，打开概览，恢复原本的练习状态，并通过了有序保存检查。浏览器路径沿用既有检查：Chrome 通过了两种布局，Firefox 通过了宽屏布局，并在压缩包重启后保持相同的已保存检查点。原始指针、尺寸调整与视口证据位于 `app/.artifacts/flutter-overview-resize-rc10-20261210/`。

### 稳定候选版 0.1.5-rc.9

来自干净提交 `9141d125f8b614a3e74a6cc5a1a1ac4beb69d290` 的两个 Debian 安装包与两个浏览器压缩包位于 `app/.artifacts/candidates/0.1.5-rc.9/linux/`。每个包均包含同一份已校验的入门版 r34 清单与全部 779 个载荷文件。四个二进制文件均通过了 Jammy 加载器检查，最高依赖符号版本为 `GLIBC_2.34`。该目录中的 `VERIFICATION.md` 链接了四个产物、准确证据与复现命令。

两个原生应用均通过了三条默认学习轨、独立韩语练习、原始 VOA 第 5 课音频以及延迟保存顺序检查。在原生 Web 上，在指针按下期间挂起个人条目响应时按钮仍保持挂载状态；在宽屏与竖屏下原地释放会写入一次变更，拖出按钮范围则取消操作。初始探测在布局移动后仍检测了旧指针坐标，修正后的探测记录了真实目标与已保存的变更。

Chrome 与 Firefox 在重载及启动器重启后均重新打开了各自前端的练习。两次 Jammy 守护进程运行保留了 EPUB 来源信息与学习数据。在两种布局下，两个归档前端均升级了精确的 RC8 韩语配置文件，保留了初始的 54 键检查点，并以 106 次硬件按键与零错误完成了新的 r34 课程。在受控升级测试中，精确的 Web 守护进程扣留了早先的星期三参考译文，拒绝了重新生成的星期三结果，并缓存了修正后的星期二结果。实际的 Qwen3 4B 在 42.828 秒内返回了韩语与英语的星期二译文，并在重新打开时直接返回同一结果而未触发新推理。[RC9 软件包检查点](../../HANDOFF.md#candidate-015-rc9)

### 稳定候选版 0.1.5-rc.8

来自 `8f31bfc080bcac0c4bfebac422259a577796b498` 的两个 Debian 安装包与两个浏览器压缩包位于 `app/.artifacts/candidates/0.1.5-rc.8/linux/`。精确构建来源、全部 779 个入门版 r33 载荷文件以及 Jammy 2.35 加载器检查均已通过。两个原生客户端通过了三条默认学习轨、独立四行韩语键盘运行以及真实的离线 VOA 第 5 课音频播放。两个压缩包在 Chrome 与 Firefox 重载及启动器重启后均保留了练习检查点。两次 Jammy 守护进程检查均保留了编辑后的 EPUB 与固定学习数据。

原生 Web 通过了六项“发现”地址用例以及 430 与 1320 像素下的 RC7 后续资讯流与选段焦点检查；其初始默认运行在取消生词标记时卡住。原生 WebKitGTK 通过在竖屏单词详情页的指针按下与抬起期间挂起真实个人条目响应复现了该产品缺陷：响应替换并移动了已启用的按钮，导致释放按键未产生引擎变更。开启轨迹追踪与无插桩的完整重放均已通过。Flutter 的首次可选概览冒烟测试在调整窗口尺寸后的指针切换期间超时，全新重放随后完成。两项原始失败记录均保留在候选证据中。

精确的浏览器守护进程各自验证了 12 条日语与 5 条韩语与发布方关联的查词记录，并在重新打开时重新应用。两个前端使用宽屏列表与竖屏关系图跟随了新的 Irodori 关系。Web 速率重放拒绝了省略与替换速率单位的输出，并在保持同一检查点的同时修正了一条就绪的 RC7 缓存条目。候选目录保留了详细日志、复现命令与完整性清单。[RC8 软件包检查点](../../HANDOFF.md#candidate-015-rc8)

### 稳定候选版 0.1.5-rc.7

`app/.artifacts/candidates/0.1.5-rc.7/linux/` 下的两个 Debian 安装包与两个浏览器压缩包均源自干净标签提交 `e715f890217af7703b6272d6962259b9ba130be3`，其 `SHA256SUMS` 校验了全部四个文件。每个压缩包都会报告其精确的构建提交与所用前端，并携带全部 779 个已校验的内置入门版 r33 载荷文件。最高要求的 ELF 符号版本为 `GLIBC_2.34`；Jammy 2.35 加载器成功解析了全部四个二进制文件。该目录中的 `VERIFICATION.md` 链接了每项用例的软件包、证据、复现命令与日志。

两个原生 WebKitGTK 安装包通过了三条默认学习轨 `ja-zh-CN`、`ja-en` 和 `en-zh-CN`，以及一组独立的四行 `ko-zh-CN` 对话，在竖屏完成与专门的宽屏运行中均实现零错误。两者在挂起响应后均能暂停并恢复有序输入，并播放了真实内置的 VOA 第 5 课音频。Web 安装包通过了六项“发现”地址测试，覆盖 430 与 1320 像素下的折叠光标、反向选区以及冷启动入口重试。其首次默认运行在竖屏回顾移除操作处超时，随后完整追踪运行与完整普通重放均已通过，原始失败记录已保留。

两个浏览器压缩包均通过了 Chrome 与 Firefox 在重载与启动器重启后的检查点重开测试，以及在 Jammy 加载器下使用内置守护进程执行的 EPUB 重放。Chrome 还测试了过期缓存成功与失败、仍有效的失败响应以及低至 320 像素宽度下的两种选段参考模式。每个守护进程均通过了 12 条发布方关联的日语用例与 5 条韩语前瞻用例，包括固定原文与重启检查。Web 守护进程还单独使用真实的本地 Qwen3 4B 在 27.041 秒内选定了 `ecdict:may:2`，并在重新打开时返回同一缓存答案。[RC7 软件包检查点](../../HANDOFF.md#candidate-015-rc7)

### 稳定候选版 0.1.5-rc.6

两个 Debian 安装包与两个浏览器压缩包均来自干净提交 `e56226b2694ff4081ac41d1d8b00bde6d4675263`。每个包内嵌相同的 779 个入门版 r33 载荷文件，其 ELF 最高依赖 `GLIBC_2.34`，Ubuntu 22.04 加载器可解析全部四个程序。两个 Debian 应用在仅提供回环网络的 Linux WebKitGTK 下运行，完成了 `ja-zh-CN`、`ja-en` 与 `en-zh-CN` 练习，播放了完全一致的原始 VOA 第 5 课录音，保留了延迟输入与暂停状态，并在两种宽度下通过了受控网址重试。

两个浏览器压缩包在 Chrome 158 与 Firefox 161 的两种宽度下均通过了已暂停会话重启测试；在打包守护进程使用 Ubuntu 22.04 加载器运行时，两者均保留了 EPUB 修订版本与作者标注读音。Chromium 验证了延迟缓存响应、Atom 备用链接与发布时间、离线文章重开以及共享设置变更。RC6 在首次加载“发现”页期间仍可复现原生 Web 搜索选区问题。精确的归档包、报告以及失败或通过的追踪记录均保存在 `app/.artifacts/candidates/0.1.5-rc.6/linux/`。[RC6 Web 软件包中的发现页冷启动网址输入](#cold-discover-url-entry-in-the-rc6-web-package) · [候选交接](../../HANDOFF.md#candidate-015-rc6)

### 稳定候选版 0.1.5-rc.5

两个 Linux Debian 安装包与两个浏览器 TAR 包均来自干净源码 `897e237acaea4db9d30daa6c76c4cd15e9467dd5`，其 SHA-256 校验值与完整验证保存在 `app/.artifacts/candidates/0.1.5-rc.5/linux/`。两个安装包无需任何语言包覆盖即可找到并校验内置入门版 r33。打包的 WebKitGTK 应用运行了 `ja-zh-CN`、`ja-en` 与 `en-zh-CN`，从 VOA 第 4 课跳转至第 5 课，离线播放其原始 MP3，并在返回时暂停播放且不改变练习检查点。

打包的原生应用在导航期间将一条真实的成功保存响应挂起了至少 1.25 秒，等待 `wag` 完成后在同一会话与学习计划上保存了 `waga` 以及一次独立的暂停状态。两个随附的浏览器压缩包在 Chrome 158 与 Firefox 161 的两种宽度下均通过了普通检查点重启测试。延迟保存检查在 Chrome 的两种布局与 Firefox 的宽屏下均通过，且在浏览器重载与启动器重启后保持一致的暂停状态；在 Flutter Firefox 中，驱动将内容视口高度设为 880 像素以确保摘要控件完全可见。原生与浏览器流程还验证了打字统计标题位置与键盘返回。原生设备与浏览器检查均在搭载 Xvfb 的 Linux 上执行。Ubuntu 22.04 加载器独立运行了两个压缩包守护进程，并验证了 EPUB 修订版本与检查点保真度。[候选交接](../../HANDOFF.md#candidate-015-rc5) · [保存回归](#late-typing-acknowledgment-during-navigation)

### 稳定候选版 0.1.5-rc.4

四个 RC4 Linux 软件包基于干净提交 `fbf2a34a5a0a8a8c3362a1a7f17b2c084ec2b1a0` 构建，并校验了全部 779 个内置 r33 文件。软件包依赖直至 `GLIBC_2.34` 的 glibc 符号，并可通过 Ubuntu 22.04 加载器解析依赖。

两个原生软件包在仅开启回环网络时自动加载了内嵌语言包，均运行了三条学习轨的键盘学习，在两种宽度下从第 4 课打开第 5 课并在 WebKitGTK 中播放了完全一致的源 MP3。点击返回停止了播放并保留了课程检查点。两个浏览器启动器在 Chrome 158.0.8127.107 与 Firefox 161.0.1 中经过页面重载与启动器重启后仍保留了精确的检查点。在真实的 Jammy 加载器下，两个压缩包守护进程通过了 EPUB 编辑与检查点重放测试。详细验证、截图与 SHA-256 清单保留在 `app/.artifacts/candidates/0.1.5-rc.4/linux/` 下。

### 稳定候选版 0.1.5-rc.3

全部四个 Linux x86-64 压缩包均来自干净提交 `c324f18152d0ad6ec5fdf392516693dd5d8bcc57`。每个包均依赖直至 `GLIBC_2.34` 的符号，可使用真实的 Ubuntu 22.04 加载器解析依赖，并匹配全部 661 个第 31 版入门载荷文件。汇总的本地软件包清单位于 `app/.artifacts/candidates/0.1.5-rc.3/`。

两个解压后的安装包均通过了三条学习轨的原生打字与回顾、EPUB 错误恢复与章节排序、资源选择器与重启激活、进度响应丢失后的缓存取消以及存储清单读取中断后的恢复测试。两者还使用相对于安装包的资源路径完成了原生启动。Flutter 安装包通过了针对 TXT 与 EPUB 的真实 GTK 文件选择测试：在两种宽度下点击取消均保留了已选的 EPUB 章节并返回了键盘焦点；随后的导入保存了完全一致的正文、署名行与路径。

两个解压后的浏览器压缩包在 Chrome 158.0.8127.107 与 Firefox 161.0.1 中运行，并在标签页重载与启动器重启后恢复了完全一致的部分输入会话。两个压缩包守护进程在 Ubuntu 22.04 加载器下经历了编辑操作后仍保留了 EPUB 来源元数据、作者标注的注音以及精确进度。各软件包的哈希值、运行日志与截图保存在本地软件包验证报告旁。

### 稳定候选版 0.1.5-rc.2

两个 Debian 安装包与浏览器压缩包均来自干净提交 `bec5bf1e115522a1ad94f9ce31316bea281f94f7` 与已校验的第 31 版入门包。全部四个压缩包通过了 SHA-256、清单载荷与 Ubuntu 22.04 加载器检查。两个原生前端通过了三条日语和英语学习轨的默认学习与回顾、两种宽度下的专注模式、个人版以及原生 ZIP/CSV 备份。原生 EPUB 导入在与版本匹配的 Ubuntu 22.04 WebKitGTK 引擎下通过。在无头原生验证期间，测试框架在调整尺寸后恢复了真实的 X11 窗口焦点，并在测量前等待 Flutter 的原句与返回滚动位置稳定。

两个原生 `--resource-releases` 运行使用了基于内置入门包构建的测试发布包，并通过 GTK 文件选择器手动选择了其归档文件。运行检查了取消、预览、安装、重启后激活、回退至内置发布包、卸载以及原始已保存打字检查点。原生备份运行还验证了无效输入、取消、ZIP 恢复、CSV 导出以及恢复后保持一致的偏好设置。

解压后的 Web 与 Flutter 浏览器启动器在 Chrome 158 与 Firefox 161 中通过测试。在所有用例中，两种布局、浏览器重载与启动器重启均保留了精确的部分输入打字检查点。每个归档守护进程在无改动编辑 EPUB 时也保留了来源元数据、作者注音与部分输入检查点，并在仅修改标题时保留了固定分词解析。[候选检查点](../../HANDOFF.md#candidate-015-rc2)

## 参考语言与选段操作图标

在 Chromium 158 中使用真实 r33 守护进程运行的编译版 Web 前端在 320 × 820、430 × 820 与 1320 × 880 尺寸下展示了本地 Material Icons。参考语言操作保留了本地化名称、44 像素点击目标以及正确的首尾禁用状态。键盘输入将一条参考语言上移再移回、移除并取消更改。在所有宽度下，带名称的加减操作都将《我是猫》的实际选段范围从第 1 句调整为第 1–2 句并恢复。截图与运行日志位于 `app/.artifacts/settings-material-r33-20261209/`。

相同的三种宽度均通过了本地化“使用全局顺序”开关的键盘激活测试：按空格键可在启用或停用自定义槽位的同时保持该控件的焦点。保存自定义覆盖后在引擎中生成了预期的日语参考语言列表；页面重载保留了该覆盖配置，而恢复使用全局顺序则清除了存储的特定语言参考列表。关闭与开启状态截图均保存在同一证据目录中。

## 朗读按钮控件

Chrome 键盘遍历在每个前端的两种宽度下均显示了本地化的朗读提示框。Web 截图展示了当前句快捷键，Flutter 截图则展示了概览页的课文朗读按钮。

| 前端 | 宽屏 | 竖屏 |
| --- | --- | --- |
| Web | [句子提示](web-speaker-focus-wide.png) | [句子提示](web-speaker-focus-portrait.png) |
| Flutter | [课文提示](flutter-speaker-focus-wide.png) | [课文提示](flutter-speaker-focus-portrait.png) |

### 概览朗读按钮的悬停与键盘焦点

精确的 RC10 Web 与 Flutter 浏览器压缩包在 Chrome 中使用入门版 r35 于 430 × 900 与 1,320 × 900 CSS 像素下打开了《我是猫》。课文与摘要按钮保留了各自的中文名称，尺寸均为 48 × 48。按 Tab 显示了课文提示框；真实指针移入仅显示了摘要提示框，而课文按钮仍保留键盘焦点。按 Esc 关闭了可见提示框并让焦点停留在课文按钮上。四次运行均保留了聚焦、悬停与关闭状态的截图，并测量了各按钮外部提示框的像素尺寸。本地驱动、结果与截图位于 `app/.artifacts/speaker-parity-rc10-20261210/`。

配套的 SVG 检查使用 `rsvg-convert` 栅格化了全部 69 对竖屏与宽屏线框图。全部 57 处绘制的播放控件均具有居中的本地路径、清晰的 48 × 48 目标区域以及与 `title` 一致的无障碍标签；另有四个带播放标签的 SVG 图标位于键盘快捷键行内。代表性的专注模式、发现页、语音、完成页与已保存笔记渲染图连同测量数据均已保留。物理触控、平台无障碍辅助与系统文字缩放仍有待后续验证。

### 语境朗读按钮名称与键盘焦点

`--speaker-context` 冒烟测试在 1320 与 430 像素下检查了原生 Linux Web 与 Flutter 前端。单词详情显示词典词头 `生れる`，并将可播放的书写形式命名为 `朗读生れ`。针对《我是猫》已确认选段的概览与回顾页面使用了 `朗读本段`。每个控件均暴露了完全一致的按钮名称，尺寸为 48 × 48 像素，并在获得键盘焦点时显示提示框；按 Esc 关闭提示框并保持按钮焦点。Web 检查还将一次单词详情响应挂起至按钮获得焦点后才放行，并验证了刷新后的界面仍保留该焦点与提示框。

| 前端 | 视图 | 宽屏 | 竖屏 |
| --- | --- | --- | --- |
| Web | 单词详情 | [宽屏](web-speaker-word-wide.png) | [竖屏](web-speaker-word-portrait.png) |
| Web | 选段概览 | [宽屏](web-speaker-portion-overview-wide.png) | [竖屏](web-speaker-portion-overview-portrait.png) |
| Web | 选段回顾 | [宽屏](web-speaker-portion-review-wide.png) | [竖屏](web-speaker-portion-review-portrait.png) |
| Flutter | 单词详情 | [宽屏](flutter-speaker-word-wide.png) | [竖屏](flutter-speaker-word-portrait.png) |
| Flutter | 选段概览 | [宽屏](flutter-speaker-portion-overview-wide.png) | [竖屏](flutter-speaker-portion-overview-portrait.png) |
| Flutter | 选段回顾 | [宽屏](flutter-speaker-portion-review-wide.png) | [竖屏](flutter-speaker-portion-review-portrait.png) |

### 已完成选段与收藏单词的朗读播放

两个编译后的浏览器前端在 Chromium 中通过本地守护进程与第 31 版入门语言包恢复并完成了一段两句的《我是猫》选段。在完成面板上，末尾的朗读按钮在 1320 与 430 像素宽度下通过键盘暴露了 `朗读本段` 并测得 48 × 48 CSS 像素。按 Enter 选中了精确的固定选段，并按顺序返回了第 0 句与第 1 句的 eSpeak NG WAV 音频；播放完成后，已完成检查点保持完全不变。Web 概览还在先前聚焦的课文朗读按钮保持焦点的同时，于悬停时显示了摘要朗读提示框；重新通过键盘遍历后恢复了课文朗读提示框。

| 前端 | 宽屏 | 竖屏 |
| --- | --- | --- |
| Web | [已完成选段](web-portion-speaker-wide.png) | [已完成选段](web-portion-speaker-portrait.png) |
| Flutter | [已完成选段](flutter-portion-speaker-wide.png) | [已完成选段](flutter-portion-speaker-portrait.png) |

可选开启的 Rust 守护进程测试 `native_speech_uses_exact_source_and_leaves_practice_unchanged` 还覆盖了一个旧版快照中缺少缓存词形的已收藏单词：第一个可播放锚点的书写形式为 `み`，另一处原文则使用 `海`。查询按精确的锚点 ID 为键值返回了两种形式。两个浏览器前端在两种宽度下均显示 `朗读み`，暴露 48 像素目标区域并播放同一固定 WAV。不可用的锚点不会提供任何播放词形。当引擎省略空的级别选项字段时，两个前端也均正常打开了全新的收藏列表。[Web 收藏单词](web-saved-speaker-wide.png) · [Flutter 收藏单词](flutter-saved-speaker-portrait.png)

### 发现页预览摘要朗读

`--discover-summary` 冒烟测试使用了两个原生 Linux 前端。《我是猫》与 Irodori 问候语的预览均向播放器提供了各自打包的摘要音频片段。切换结果、通过筛选隐藏当前可见结果以及切换至竖屏均会停止录音播放。未配备编辑摘要的作品仍可用于规划学习选段，且练习会话列表保持不变。[Web 宽屏](web-discover-wide.png) · [Flutter 宽屏](flutter-discover-wide.png)

在第 30 版入门语言包下，测试挂起了《我是猫》的预览响应，直至键盘焦点到达“开始练习”按钮。当摘要与朗读按钮随后出现时，两个前端均保持了该操作按钮的焦点。按 Enter 打开了课文概览，通过键盘返回则回到了同一预览操作按钮。此前的 Web 构建版本曾在该回归检查点将焦点移至朗读按钮上。两个客户端在仅可用回环接口的情况下也均通过了竖屏返回、来源筛选与播放检查。

通过回环启动器，Chromium 在静音输出下解码了每段录音并推进了媒体时钟。延迟至选中第二篇文章之后才到达的成功响应不会产生过期的音频播放。当韩国图书馆对话的语言包未提供录音时，本地 Linux 语音也合成了其编辑摘要。

### 发现页篇幅字数与预计打字时间

原生 `--discover-summary` 检查还验证了“发现”列表中《我是猫》开篇在竖屏与宽屏下的字数统计与打字时间估算，以及《猫事务所》在宽屏下的显示情况。长篇作品的估算时间以小时为单位展示。打开预览保持相同统计数值且不触动练习会话。引擎回归测试验证了编辑本地文章会更新用于计算列表字数的修订版本，且估算时间与常规学习用时计算一致。

| 前端 | 竖屏 | 宽屏 |
| --- | --- | --- |
| Web | [发现列表](web-discover-length-portrait.png) | [发现列表与预览](web-discover-wide.png) |
| Flutter | [发现列表](flutter-discover-length-portrait.png) | [发现列表与预览](flutter-discover-wide.png) |

### 发现页卡片与来源筛选

原生 `--discover-summary` 检查验证了同一宽屏行内的两条结果、卡片上固定显示的开篇内容以及重排为竖屏列表的效果。选中宽屏卡片会打开其预览，再次选中则关闭预览。在来源选择器中选择“青空文库”会显示两个内置版本并停止已被隐藏结果的摘要播放；重新打开并关闭选择器会保留当前搜索内容。引擎回归测试将卡片开篇与同一修订版本的预览进行对比，并验证了浏览操作不会触动练习会话。

| 前端 | 宽屏结果 | 来源选择器 |
| --- | --- | --- |
| Web | [卡片网格](web-discover-grid-wide.png) | [竖屏](web-discover-filter-portrait.png)、[宽屏](web-discover-filter-wide.png) |
| Flutter | [卡片网格](flutter-discover-grid-wide.png) | [竖屏](web-discover-filter-portrait.png)、[宽屏](web-discover-filter-wide.png) |

### 从资讯来源管理返回

在 Chromium 中，两个编译后的前端均从超过一屏长的列表中打开了来源编辑器。保存与取消均恢复了被编辑的行、列表滚动位置与键盘焦点。被拒绝的非 HTTPS 地址保留了两个已编辑字段的值。返回“发现”页后，选择器在之前的滚动位置重新打开，并按 ID 保持搜索词与已重命名的来源处于选中状态；停用该来源则会恢复“全部来源”并保留搜索词。

回环 `--planning` 运行挂起了本地目录响应，同时两个前端打开了来源选择器；放行响应后加入了已保存的资讯源，并将键盘焦点保留在“全部来源”上。Flutter 还在刷新挂起期间重新打开了管理器的原始选择器，并用一次 Esc 将其关闭。独立的 430 与 1320 像素运行还测试了日语 Wikipedia 条目，在放行较旧的日语响应前切换至韩语，并在当前目录中打开了韩语 KBS 条目。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 资讯来源管理 | [宽屏](web-feed-manager-wide.png)、[竖屏](web-feed-manager-portrait.png) | [宽屏](flutter-feed-manager-wide.png)、[竖屏](flutter-feed-manager-portrait.png) |
| 资讯来源编辑器 | [宽屏](web-feed-editor-wide.png)、[竖屏](web-feed-editor-portrait.png) | [宽屏](flutter-feed-editor-wide.png)、[竖屏](flutter-feed-editor-portrait.png) |
| 返回来源选择器 | [宽屏](web-feed-filter-return-wide.png)、[竖屏](web-feed-filter-return-portrait.png) | [宽屏](flutter-feed-filter-return-wide.png)、[竖屏](flutter-feed-filter-return-portrait.png) |

### 筛选自定义导入

在 Linux Chromium 的 1320 与 430 像素宽度下，两个编译后的前端均提供了一个“自定义导入”来源，并将粘贴文本、Markdown、EPUB 与网址文章归拢在一起，卡片上则保留各自的来源标签。点击取消保持了当前选中的筛选条件。一个确定性 HTTPS 夹具提供了网址文章与另一篇保留在其发布方名下的资讯流文章。移除网址文章的离线副本后，同一地址在“自定义导入”下将焦点置于“下载离线副本”；恢复操作仅拉取了一次正文。提交已保存的网址会直接打开其概览而不再次拉取，返回后仍保留搜索词与筛选条件，且练习会话保持为空。`--offline-article-copies` 检查还将一篇粘贴段落与一篇保留的网址文章归为一组，并验证了恢复失败与修订版本变更的情况。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 自定义导入选项 | [宽屏](web-custom-imports-filter-wide.png) 与 [竖屏](web-custom-imports-filter-portrait.png) | [宽屏](flutter-custom-imports-filter-wide.png) 与 [竖屏](flutter-custom-imports-filter-portrait.png) |
| 合并结果 | [宽屏](web-custom-imports-results-wide.png) 与 [竖屏](web-custom-imports-results-portrait.png) | [宽屏](flutter-custom-imports-results-wide.png) 与 [竖屏](flutter-custom-imports-results-portrait.png) |
| 已移除网址副本 | [宽屏](web-custom-imports-removed-wide.png) 与 [竖屏](web-custom-imports-removed-portrait.png) | [宽屏](flutter-custom-imports-removed-wide.png) 与 [竖屏](flutter-custom-imports-removed-portrait.png) |

### 离线句子与单词朗读

来自 `f85c12e` 的两个 Linux 0.1.4 软件包均对导入的日语段落使用了系统安装的 eSpeak NG 1.52.0 语音。原生运行向 Web Speech 提供了空的语音列表，并验证了朗读按钮以及 `Alt+S` 和 `Alt+W` 在 WebKitGTK 中的实际播放效果。当前句子、当前单词、回顾单词及其原句的波形均与固定假名一致。语言包中已有的音频片段保持逐字节优先权。离开段落会丢弃延迟响应；当另一个单词的读音尚未解析时，引擎对已知单词与下一句的朗读可用性仍保持完好。原生运行还在缺少可选语音能力字段的情况下打开了学习响应。

Chrome 与 Firefox 运行通过回环启动器在两个前端的标准学习与专注模式中播放了同一份本地音频：播放推进了媒体时钟并保持已输入的检查点不变。另一项 Flutter 检查使用了混合的逐地址可用性，并在视图切换期间挂起了真实响应：切换专注模式保留了已请求的音频片段，而从概览返回则丢弃了早先的请求。守护进程回归测试还检查了英语和韩语合成、已保存的单词与句子锚点，以及移除回退夹具中内置日语助词片段后的语境发音。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 标准学习 | [宽屏](web-local-speech-study-wide.png) | [宽屏](flutter-local-speech-study-wide.png) |
| Firefox 中的专注模式查词 | [宽屏](web-local-speech-focus-wide.png) | [宽屏](flutter-local-speech-focus-wide.png) |
| 回顾单词 | [竖屏](web-local-speech-review-word-portrait.png) | [竖屏](flutter-local-speech-review-word-portrait.png) |
| 原句 | [竖屏](web-local-speech-original-sentence-portrait.png) | [竖屏](flutter-local-speech-original-sentence-portrait.png) |

### 新导入课文中的日语读音

Linux 守护进程使用第 29 版入门语言包并在仅开启回环网络的情况下导入了 `高校へ行きます。`。学习界面保留了 `こうこう` 与 `koukou` 按键提示，为语音合成存储了 `こーこー`，并将助词 `へ` 读作 `え`。句子与单词请求返回的音频与直接用 eSpeak NG 合成所存读音得到的 PCM 一致。重新打开配置文件并恢复其便携备份后，波形、计划 ID 与部分输入检查点均得到保留。Rust 回归测试覆盖了作者注音覆盖词典读音的场景。

两个编译后的前端在离线 Chrome 中恢复了该检查点。当引擎返回合成错误后，测试语音拦截了本地浏览器语音：学习界面的朗读按钮为句子发送了 `こーこーえいきます。`，为当前单词发送了 `こーこー`。

### 离线课文与摘要朗读

来自 `739839f` 的两个 Linux 0.1.4 软件包均在概览与完成回顾中完整朗读了导入的日语段落。原生运行禁用了 Web Speech 语音列表。播放在播完第一段 WAV 后才请求下一段，与两句话的固定假名保持一致，并朗读了来自确定性本地分析夹具的展示摘要。切换至单词标签页会丢弃被挂起的段落音频片段，且概览播放期间练习检查点保持不变。

引擎测试确认了精确的语言包内置文章与摘要录音，并拒绝了针对不同选段的生成摘要请求。非零起点的已确认青空文库选段按顺序返回了所选的两句话；另一段 13 句选段的缓存分层摘要在守护进程重启后直接播放，未产生新的推理请求。Chrome 与 Firefox 也通过回环绑定在两个编译前端上完成了两句音频与生成摘要的播放，其中 Firefox 运行使用了隔离的虚拟 PulseAudio 设备。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 课文概览 | [宽屏](web-overview-speech-wide.png) | [宽屏](flutter-overview-speech-wide.png) |
| 完成回顾 | [竖屏](web-overview-speech-review-portrait.png) | [竖屏](flutter-overview-speech-review-portrait.png) |

## 语境分析与词汇关系

语境截图在导入的日语句子上使用了确定性本地模型提供方。两个前端在生成期间均接受了部分输入，并在回顾中复用了带出处依据的语法注释。另一项 Qwen3 4B 运行为 `猫` 选定了经验证的 Tomoshi 义项并保留了目录语法。词汇关系截图使用了第 8 版词典包，展示 `검은색` 的 KRDict 近义词、反义词及所列词形。下表展示 Chrome 中的 Web 前端与原生 Linux 窗口中的 Flutter 前端，两个前端均已在两种壳环境中运行通过。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 语境句子分析 | [宽屏](web-contextual-analysis-wide.png) 与 [竖屏](web-contextual-analysis-portrait.png) | [宽屏](flutter-contextual-analysis-wide.png) 与 [竖屏](flutter-contextual-analysis-portrait.png) |
| 单词详情中的词汇关系 | [宽屏](web-lexical-relations-wide.png) 与 [竖屏](web-lexical-relations-portrait.png) | [宽屏](flutter-lexical-relations-wide.png) 与 [竖屏](flutter-lexical-relations-portrait.png) |

两个原生前端还在精简文章缓存后恢复了部分输入的段落。准备操作恢复了当前句子的注释，并保持下一句及已提交的输入完整无缺。

### 语境单词注释

Linux `--word-context` 运行使用第 27 版入门语言包导入了《我是猫》的第一句。当本地测试模型提供方处于挂起状态时，界面先显示原始 Tomoshi 释义；通过校验的 `吾輩` 注释在两种布局下都会显示在学习界面的选中义项旁以及单词详情中的来源引用下方。返回操作保留了检查点；输入该词并推进到 `は` 后，前一个词的注释会从面板中移除。引擎回归测试在重新打开配置文件以及跨重叠选段时均能读取同一注释，同时还验证了精简缓存会移除该注释并保留词典释义可用。另一项原生升级检查在为同一句子准备当前版本的单词注释之前先读取了旧版语法叠加层。

在 Linux 的 AVX2 运行器下，Qwen3 4B 为 `吾輩` 选定了 Tomoshi `1606640:1` 并返回了一条关于其第一人称用法的简体中文注释。Qwen2.5 1.5B 对测试的漱石、VOA 与 Melville 节选均返回了有效的空叠加层。标准版 Qwen3 运行器在两篇英语节选上触及了 60 秒时限。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 标准学习中的用法注释 | [宽屏](web-word-note-study-wide.png) 与 [竖屏](web-word-note-study-portrait.png) | [宽屏](flutter-word-note-study-wide.png) 与 [竖屏](flutter-word-note-study-portrait.png) |
| 单词详情中的用法注释 | [宽屏](web-word-note-detail-wide.png) 与 [竖屏](web-word-note-detail-portrait.png) | [宽屏](flutter-word-note-detail-wide.png) 与 [竖屏](flutter-word-note-detail-portrait.png) |

### 从学习界面打开语境义项

Linux `--contextual-sense` 检查使用第 27 版入门语言包导入了《白鲸》的开篇第一句。在测试提供方完成前，“查看单词”打开了 `call` 的首个 ECDICT 义项（名词）。在提供方选定动词 `call:2` 期间，已打开的详情页保持该义项不变；返回学习界面后，两个前端均展示了语境选定的动词、其分类标签以及用法注释。再次打开“查看单词”时，即使新的读取请求被桥接层挂起，界面仍会显示该精确条目与已有注释。收藏该动词会保存 `call:2` 及其词典释义，返回学习界面则保留检查点。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 标准学习中语境选定的动词 | [宽屏](web-contextual-sense-study-wide.png) 与 [竖屏](web-contextual-sense-study-portrait.png) | [宽屏](flutter-contextual-sense-study-wide.png) 与 [竖屏](flutter-contextual-sense-study-portrait.png) |
| 单词详情中的同一义项 | [宽屏](web-contextual-sense-detail-wide.png) 与 [竖屏](web-contextual-sense-detail-portrait.png) | [宽屏](flutter-contextual-sense-detail-wide.png) 与 [竖屏](flutter-contextual-sense-detail-portrait.png) |

### 回顾页生成准备与原句出现位置

`--review-context` 原生运行在清除派生分析后打开了一段已完成的《我是猫》节选。语法回顾选中第二句，在一次被拒绝的响应后展示了重试按钮，随后在原位显示出通过校验的注释。单词详情接着为第一句生成准备内容并显示了匹配的词典义项。测试夹具仅记录了请求的三次尝试，已保存的检查点保持完全相同，且节选文本与已存储的分类在生成前与生成期间始终可用。[青空文库原文](https://www.aozora.gr.jp/cards/000148/card789.html)

在重试后的第二句处于生成中状态时，原生测试将选中项切换到了第一句，而完成后的注释正确出现在第二句的语法出现位置上。从“我的练习”重新打开回顾时，从磁盘恢复了选中第一句状态下对应的该条注释，且在第一句处于生成准备期间该注释依然可见。引擎回归测试检查了稀疏只读结果、跨重叠范围的精确索引、独立的参考语言、被拒绝的时间窗口以及缓存清理。

重新打开已完成的段落时，测试桥接层以一次瞬时连接错误拒绝了首次语法列表读取；两个前端均重试了同一列表，并在第一句仍被选中的状态下展示了已保存的第二句注释。测试还挂起了一项中文缓存响应，直至同一修订版本在选中英语的状态下打开：英语列表收到了自身的空缓存响应，并在前一条响应交付后仍未混入早先的注释。这些缓存读取未改变模型调用轨迹与练习检查点。

该回归测试还提供了两个具有相同跨度的语法条目，并验证了生成准备操作会跟随所选条目，即使在竖屏下打开其原句后也是如此。在词汇筛选中，`は` 在两句话中均有出现且仅在第二句中打错：两个客户端均选中第二句进行预览并在单词详情中将其排在首位。每行显示文章标题以及高亮突出 `は` 的精确原句，收藏与笔记操作位于原句行上方。键盘操作“原文”与“返回”可将焦点保持在该次出现上；在宽屏与竖屏下从单词详情返回均能将焦点恢复至“错词”下原本聚焦的“查看单词”操作。

该回顾测试还选中了同一第一句内的 `は` 与 `である`：每条语法例句都高亮自身跨度，且宽屏预览会跟随选中状态变化。在通过键盘打开宽屏预览并在原句处于打开状态时收窄窗口，焦点会回到竖屏中对应的语法行或单词操作上；在“错词”下，该往返流程使用的是第二句中的 `は`，并保持对应的词典义项处于选中状态。

两个原生前端均使用了具有相同原句跨度的两条语法条目中第二条旁的箭头按钮：该箭头在两种布局下都会打开高亮的原句。键盘“返回”可将焦点恢复到可见箭头上，包括在原句打开期间收窄窗口的情形。Web 运行还在相同宽度下检查了该箭头的位置，且从原句返回后语境分析操作仍保持在所选条目下方。

同一段两句话的节选在两种布局下均直接显示“全部”、“第一句”与“第二句”控件。键盘选择会将焦点保持在所选控件上，将语法卡片限定到对应句子，并更新宽屏原句预览。当选择仅分配给第二句的课程级别时，即使第一句没有匹配项，两个筛选器仍保持可用；选择“全部”会清除句子选择并保留课程级别。36 句的 `--review-tabs` 节选则改用句子选择器。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 语法回顾生成准备 | [宽屏](web-review-context-grammar-before-wide.png) 与 [竖屏](web-review-context-grammar-before-portrait.png) | [宽屏](flutter-review-context-grammar-before-wide.png) 与 [竖屏](flutter-review-context-grammar-before-portrait.png) |
| 语法回顾及生成结果 | [宽屏](web-review-context-grammar-ready-wide.png) 与 [竖屏](web-review-context-grammar-ready-portrait.png) | [宽屏](flutter-review-context-grammar-ready-wide.png) 与 [竖屏](flutter-review-context-grammar-ready-portrait.png) |
| 待处理句旁保留的已存语法注释 | [宽屏](web-review-context-grammar-retained-wide.png) 与 [竖屏](web-review-context-grammar-retained-portrait.png) | [宽屏](flutter-review-context-grammar-retained-wide.png) 与 [竖屏](flutter-review-context-grammar-retained-portrait.png) |
| 重试缓存读取后恢复的已存语法注释 | [宽屏](web-review-context-grammar-recovered-wide.png) 与 [竖屏](web-review-context-grammar-recovered-portrait.png) | [宽屏](flutter-review-context-grammar-recovered-wide.png) 与 [竖屏](flutter-review-context-grammar-recovered-portrait.png) |
| 语法跨度与焦点返回至对应行 | [宽屏](web-review-context-grammar-highlight-wide.png) 与 [竖屏返回](web-review-context-grammar-highlight-portrait.png) | [宽屏](flutter-review-context-grammar-highlight-wide.png) 与 [竖屏返回](flutter-review-context-grammar-highlight-portrait.png) |
| 返回至语法原句定位箭头 | [宽屏](web-review-grammar-locate-wide.png) 与 [竖屏](web-review-grammar-locate-portrait.png) | [宽屏](flutter-review-grammar-locate-wide.png) 与 [竖屏](flutter-review-grammar-locate-portrait.png) |
| 第二句筛选 | [宽屏](web-review-grammar-sentence-filter-wide.png) 与 [竖屏](web-review-grammar-sentence-filter-portrait.png) | [宽屏](flutter-review-grammar-sentence-filter-wide.png) 与 [竖屏](flutter-review-grammar-sentence-filter-portrait.png) |
| 错词跨度与焦点返回至对应行 | [宽屏](web-review-context-word-highlight-wide.png) 与 [竖屏返回](web-review-context-word-highlight-portrait.png) | [宽屏](flutter-review-context-word-highlight-wide.png) 与 [竖屏返回](flutter-review-context-word-highlight-portrait.png) |
| 单词详情生成准备 | [宽屏](web-review-context-word-before-wide.png) 与 [竖屏](web-review-context-word-before-portrait.png) | [宽屏](flutter-review-context-word-before-wide.png) 与 [竖屏](flutter-review-context-word-before-portrait.png) |
| 单词详情及生成结果 | [宽屏](web-review-context-word-ready-wide.png) 与 [竖屏](web-review-context-word-ready-portrait.png) | [宽屏](flutter-review-context-word-ready-wide.png) 与 [竖屏](flutter-review-context-word-ready-portrait.png) |
| 含两处精确原句出现位置的单词详情 | [宽屏](web-review-context-word-sources-wide.png) 与 [竖屏](web-review-context-word-sources-portrait.png) | [宽屏](flutter-review-context-word-sources-wide.png) 与 [竖屏](flutter-review-context-word-sources-portrait.png) |
| 错词出现位置对应的原句 | [宽屏](web-review-context-mistyped-source-wide.png) 与 [竖屏](web-review-context-mistyped-source-portrait.png) | [宽屏](flutter-review-context-mistyped-source-wide.png) 与 [竖屏](flutter-review-context-mistyped-source-portrait.png) |

| 界面 | Web | Flutter |
| --- | --- | --- |
| 显式重新分析句子 | [在宽屏准备](web-contextual-recovery-wide.png) 与 [竖屏结果](web-contextual-recovery-portrait.png) | [在宽屏准备](flutter-contextual-recovery-wide.png) 与 [竖屏结果](flutter-contextual-recovery-portrait.png) |
### 课文回顾标签页位置

原生 `--review-tabs` 运行会从“以往练习”中打开《我是猫》的 36 句节选。当节选正文、单词或语法列表滚动时，这三个选项卡控件始终保持可见。通过键盘激活时，焦点会留在所选控件上。每个标签页在首次访问时均从顶部开始显示；返回时，各标签页中至少有两个可见条目与已保存位置的偏差在 3 像素以内。点击“返回”会将焦点恢复到同一条归档记录行，且归档检查点与当前检查点均保留各自已保存的状态。

在宽屏模式下，单词与语法截图展示了靠后位置的选中项，其原句仍可见于标签页下方。通过键盘打开原句会将焦点定位到所选来源句；返回时焦点会恢复到预览操作控件，且至少有两行条目回到此前位置 3 像素范围内。语法预览同样支持通过指针点击打开并返回同一选中项。

在入门语言包修订版 19 下，两个原生前端均在竖屏与宽屏下通过键盘激活了“名词”快捷筛选，词性选择器同步显示同一选项。通过单词详情箭头进入后再返回时，筛选条件保持不变，且焦点恢复到该箭头按钮。当“错词”筛选结果为空时，该快捷筛选仍保持可用，选择“全部”即可恢复完整单词列表。

完全未修改的 RC7 Web 与 Flutter Debian 软件包在 WebKitGTK 下配合入门包 r33 复测了归档回顾检查。两者均保留了独立的标签页位置、固定原句以及当前和归档检查点。对应报告位于 `app/.artifacts/native-study-review-rc7-20261209/`。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 课文 | [宽屏](web-review-tabs-article-wide.png)与[竖屏](web-review-tabs-article-portrait.png) | [宽屏](flutter-review-tabs-article-wide.png)与[竖屏](flutter-review-tabs-article-portrait.png) |
| 单词 | [宽屏](web-review-tabs-word-wide.png)与[竖屏](web-review-tabs-word-portrait.png) | [宽屏](flutter-review-tabs-word-wide.png)与[竖屏](flutter-review-tabs-word-portrait.png) |
| 名词筛选 | [宽屏](web-review-nouns-wide.png)与[竖屏](web-review-nouns-portrait.png) | [宽屏](flutter-review-nouns-wide.png)与[竖屏](flutter-review-nouns-portrait.png) |
| 语法 | [宽屏](web-review-tabs-grammar-wide.png)与[竖屏](web-review-tabs-grammar-portrait.png) | [宽屏](flutter-review-tabs-grammar-wide.png)与[竖屏](flutter-review-tabs-grammar-portrait.png) |

### 个人学习记录加载期间的生词标记控件

在原版 RC8 原生 Web 软件包上，延迟到达的真实 `getPersonalItem` 响应替换了竖屏“单词”详情页中的控件，使已启用的“标为生词”按钮位移了 101 像素。在原坐标处释放原生指针后，该标记仍保持已设置状态，且未发出 `setReviewUnfamiliar` 写入请求。首次常规冒烟测试失败记录与一份独立的分离指针追踪结果均保留在 RC8 证据目录中。

RC8 之后的原生 Web 诊断构建在保留原始生词按钮的同时更新了个人记录片段。在 390 × 740 与 1320 × 880 分辨率下，被延后放行的响应仍会改变布局；指针释放命中了同一控件，并为固定的 `猫` 出现位置精确写入了一次 `unfamiliar=false`。早期的捕获尝试在向外拖出指针后仍可能触发一次写入，而最终的 390 像素宽回放取消了该次释放并保留了生词标记。同一最终诊断构建通过了活用词形与归档单词详情元数据检查，限定作用域的个人记录刷新也通过了原生笔记与收藏检查。构建标识、原始事件追踪、哈希值与截图位于 `app/.artifacts/review-unfamiliar-race-r33-20261209/`。

### 无匹配词义的词汇处理

原生 `--unresolved-review` 运行将《白鲸》首句导入两次。第二次出现 `Ishmael` 时的输入错误会将该分组条目归入“错词”，并在单词详情中优先列出该次出现位置。两个客户端均显示“未找到匹配的词义”，支持收藏该词形、通过键盘打开原句并返回，以及在将其标为生词后在“生词”分类下找到同一分组；练习进度保持完好。引擎回归测试会重新打开包含该收藏、笔记、两个原句锚点及生熟度标记的配置档案，同时验证另一篇文章中的相同拼写拥有独立的词条身份。

| 前端 | 单词详情 |
| --- | --- |
| Web | [宽屏](web-unresolved-word-wide.png)与[竖屏](web-unresolved-word-portrait.png) |
| Flutter | [宽屏](flutter-unresolved-word-wide.png)与[竖屏](flutter-unresolved-word-portrait.png) |

同一批测试在两种宽度下均从回顾页打开“语言要素”。另一份已学导入文章将首句重复了三次。“已学课文”视图显示两条 `Ishmael` 记录及其各自对应的来源标题与修订号；选中第二次导入的条目时，所选行保持可见并可打开其原句链接。通过键盘执行“返回”会恢复焦点及原链接的滚动位置。引擎回归测试核查了本篇与已学范围的查询结果、原始词条身份以及在名词筛选下的省略行为。

| 前端 | 已学课文 |
| --- | --- |
| Web | [宽屏](web-unresolved-elements-wide.png)与[竖屏](web-unresolved-elements-portrait.png) |
| Flutter | [宽屏](flutter-unresolved-elements-wide.png)与[竖屏](flutter-unresolved-elements-portrait.png) |

### 句子分析通知

来自 `fffe97b` 的 Linux x86-64 软件包与两套浏览器构建版本均配合入门语言包修订版 13 运行，且仅启用回环网络接口。受控的本地提供程序暂扣了导入的《我是猫》节选中 `もし` 的语境解析结果。两个前端均展示了语言包目录释义与准备状态，接受了部分按键 `m`，并在同一次通知等待请求期间无需重读待处理句子。将参考语言从中文切换为英文后，两个客户端均转为等待英文任务、忽略随后送达的中文结果，并在保持打字光标不变的情况下显示英文注解。原生窗口、Chrome 与 Firefox 均分别验证了宽屏与竖屏布局；浏览器日志确认句子等待使用的是已认证的 WebSocket 连接。[原文出处](https://www.aozora.gr.jp/cards/000148/card789.html)

两个原生客户端还在双语长文选段预览与学习界面中使用了真实的 CTranslate2 输出，每条观测结果的通知均准确对应到匹配的行与模型归属标注。守护进程回归测试确认，当另一个无关任务的等待仍处于打开状态时，练习输入与相匹配的等待任务均可正常完成，同时验证了守护进程重启后的状态重置及缓存译文的复用。在另一项仅启用回环接口的测试中，Qwen3 4B 在 26.74 秒后为 `もし` 生成了一条简体中文注解；精确任务通知在八次有界超时后送达，且守护进程重启后仍返回了相同的注解与原句跨度。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 带有基础释义依据的语法准备中状态 | [宽屏](web-sentence-events-grammar-pending-wide.png) | [宽屏](flutter-sentence-events-grammar-pending-wide.png) |
| 切换参考语言后的语境注解 | [竖屏](web-sentence-events-grammar-ready-portrait.png) | [宽屏](flutter-sentence-events-grammar-ready-wide.png) |
| 按句对齐的离线译文 | [宽屏](web-sentence-events-translation-wide.png) | [宽屏](flutter-sentence-events-translation-wide.png) |

## 韩语词典分级

两个前端均完成了一段导入的四词韩语选段，并分别按全部四个 KRDict 分级对所得词汇进行了筛选。宽屏截图展示了包含 `가난` 的中级筛选状态；竖屏截图则保留了明确标为未分级的词条 `가늘어지다`。这些测试在原生 Linux 窗口及 Chrome 中使用了修订版 9 扩展语言包。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 单词回顾 | [宽屏](web-korean-grade-wide.png)与[竖屏](web-korean-grade-portrait.png) | [宽屏](flutter-korean-grade-wide.png)与[竖屏](flutter-korean-grade-portrait.png) |

## 即时打字反馈

浏览器测试在首个输入请求到达引擎前将其暂扣。两个前端在专注模式下均绘制了已接受的 `n` 并为 `neko` 中待输入的 `e` 添加了下划线，且在更改视口宽度后依然保持。引擎检查点在请求被放行前维持于上一状态。回放测试还验证了错误反馈、排队中的重打与跳过操作，以及在第二个写入方修改检查点后的恢复能力。

| 前端 | 宽屏 | 竖屏 |
| --- | --- | --- |
| Web | [待确认输入](web-instant-typing-wide.png) | [待确认输入](web-instant-typing-portrait.png) |
| Flutter | [待确认输入](flutter-instant-typing-wide.png) | [待确认输入](flutter-instant-typing-portrait.png) |

### 错词输入反馈

原生 `--reading-layout` 检查在 `neko` 中的 `n` 已被接受后，将一次练习保存请求拦截在到达引擎之前。Web 与 Flutter 在宽屏标准学习模式及竖屏专注模式下均显示了红色错误底色提示，并在保存仍处于挂起状态时恢复为常规高亮。放行该保存请求后，系统记录了一次错误，并保持相同的会话、句子、单词与已输入前缀；响应返回时，已过期的错误底色保持清除状态。

| 模式 | Web | Flutter |
| --- | --- | --- |
| 宽屏标准学习 | [被拒绝的输入](web-mistyped-word-wide.png) | [被拒绝的输入](flutter-mistyped-word-wide.png) |
| 竖屏专注模式 | [被拒绝的输入](web-mistyped-word-focus-portrait.png) | [被拒绝的输入](flutter-mistyped-word-focus-portrait.png) |

### 路线图富士山例句

完全未修改的 RC11 Web 与 Flutter Chrome 归档包将阶段 1 验收标准中列出的单句导入了全新的离线配置档案。在 430 与 1,320 像素视口宽度下，两个前端均显示了 `世界`、`雪`、`富士山` 与 `有名` 的固定假名注音。前两个真实罗马字按键激活了 `世界`；在全部四次运行中，Alt+S 均播放了同一段 2.826 秒的本地 WAV 音频，播放未改变部分输入光标。随后按节奏完成了同一会话中的全部 38 个预设按键，零错误。完成界面显示 100% 准确率、18 个字符、10 个词与 1 句已完成句子，并附带用时与节奏。[原句与验收标准](../../design/product/roadmap.md#phase-1-responsive-typing-core--enginebridge-skeleton-mvp) · 四份回放日志与截图（`app/.artifacts/rc11-fuji-sentence-20261210/VERIFICATION.md`）

完整的出版方原文及其在物理 Android 设备竖屏下的检查仍待完成。

## 保持打字目标在视野内

在 Linux Chromium 中，两套编译后的前端均在 1320 与 430 像素宽度下通过“继续”打开了已保存的《我是猫》节选。恢复后的打字目标在标准学习模式下立即可见。手动将其滚出视野后，输入上一句的最后一个按键会在保存请求仍被扣留在引擎之前就使 `吾輩` 及其完整的 `wagahai` 提示重新显露，且竖屏底部导航栏始终位于目标下方。当对应的保存响应到达后，第二次手动滚动的位置仍保持原地不动；而在专注模式下继续打字也会将目标拉回视野内。两个前端在竖屏下使用 VOA 第 2 课重复了上述检查。

| 模式 | Web | Flutter |
| --- | --- | --- |
| 标准学习 | [宽屏](web-caret-standard-wide.png)与[竖屏](web-caret-standard-portrait.png) | [宽屏](flutter-caret-standard-wide.png)与[竖屏](flutter-caret-standard-portrait.png) |
| 专注模式 | [宽屏](web-caret-focus-wide.png)与[竖屏](web-caret-focus-portrait.png) | [宽屏](flutter-caret-focus-wide.png)与[竖屏](flutter-caret-focus-portrait.png) |

### 恢复练习后的空格输入

在 1320 与 430 像素宽的 Linux Chromium 中，两个前端输入了《白鲸》的首字母，暂停返回“我的练习”，随后恢复同一轮练习。在学习界面保持打开的状态下，于 `Call` 之后按下 `Space` 将已保存的光标推进到 `me`。输入节选其余部分后以零错误完成练习，两个空格均被正确接受。文章版本检查针对较早修订版重复了该流程，并验证了从完成回顾页通过键盘返回的行为。专注模式检查使用 `Tab` 与 `Space` 激活模式切换按钮，并确认已保存的光标保持在原位。Flutter 还通过了日语输入法及带 Shift 的韩语两套式输入法检查。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 恢复并输入空格后的下一个词 | [宽屏](web-resume-space-wide.png)与[竖屏](web-resume-space-portrait.png) | [宽屏](flutter-resume-space-wide.png)与[竖屏](flutter-resume-space-portrait.png) |

## 键盘快捷键

两套浏览器前端均在 1320 × 880 与 430 × 650 像素的 Chromium 中接受了检查。按下 Tab 可从已填入组合键的捕获输入框依次移动至“取消”和“保存”，同时保留组合键；按下 Escape 则保持原保存的快捷键不变。在并发修改单词朗读快捷键后，待保存的跳过快捷键产生了冲突；两个编辑器均保留了当前组合键、提示冲突、接受新的组合键，并在保存后将键盘焦点返回至所编辑的行。新保存的跳过快捷键完整保留了并发修改的单词朗读设置。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 键盘快捷键 | [宽屏](web-shortcuts-wide.png)与[竖屏](web-shortcuts-portrait.png) | [宽屏](flutter-shortcuts-wide.png)与[竖屏](flutter-shortcuts-portrait.png) |
| 捕获快捷键 | [宽屏](web-shortcuts-capture-wide.png)与[竖屏](web-shortcuts-capture-portrait.png) | [宽屏](flutter-shortcuts-capture-wide.png)与[竖屏](flutter-shortcuts-capture-portrait.png) |

## 专注模式控件

`--focus-mode` 冒烟测试在两种宽度下使用《我是猫》验证了两个原生 Linux 前端。测试完成了第一句，输入了第二句的一部分，并确认“重打本句”按钮重置该句的同时保留了本轮练习、此前进度与累计错误数。查词操作与当前活跃单词本身均可在单页内打开查词面板。`Alt+W` 将对应的内置单词音频片段准确发送至音频播放器。连续按下两次 `Esc` 先关闭查词面板，再恢复标准学习控件，且检查点与译文可见状态保持不变。两个前端还通过回环启动器在 Chromium 中通过了相同检查；在 Chromium 中，两个前端在两种宽度下均可通过 `Tab` 到达查词控件并按 Enter 打开。

原生键盘回归测试在两个前端的两种宽度下使用了入门语言包修订版 17。`Tab` 与 Enter 可到达模式切换、查词控件及当前单词。在词义响应被拦截在引擎桥接层时，通过键盘激活查词会将焦点置于关闭控件上；此时继续输入一个按键并放行词义响应，关闭控件依然保持焦点。通过 Enter 或 `Esc` 关闭查词会将焦点返回触发控件，再次按下 `Esc` 则选中标准学习中的模式按钮。在竖屏下，“开始输入”会将焦点移至直输输入框，按 `Tab` 可重打本句。独立的 `--input-profile` 测试还验证了日语输入法组词输入及固定版本的恢复。

在入门包修订版 31 下，编译后的浏览器前端在 1320 与 430 像素宽度下验证了全部三级 Escape 退避逻辑。当焦点位于查词朗读按钮上时，第一次按 Escape 会关闭其工具提示并保持按钮聚焦；第二次 Escape 关闭查词面板；第三次 Escape 恢复到标准学习模式。部分输入的日语字符、练习统计指标及译文可见性在整个过程中均完好保留。修复前，两个前端在第一次按 Escape 时就会直接关闭查词面板。

RC4 之后的 Web 冒烟测试还在打字输入框保有键盘焦点时将真实 Chromium 指针悬停到查词朗读按钮上。RC4 浏览器前端会跳过可见的工具提示并直接退出查词面板；而重新构建的 Web 前端先由工具提示响应第一次 Escape，保持输入框聚焦，并保留查词面板与精确的日语部分输入检查点。完整的 `--focus-mode` 流程在 1320 × 880 与 430 × 920 下配合 RC4 守护进程与入门包 r33 通过测试，键盘聚焦下的三步退避序列也同样通过。

| 状态 | Web | Flutter |
| --- | --- | --- |
| 词义返回后的键盘焦点 | [竖屏](web-focus-lookup-keyboard-portrait.png)、[宽屏](web-focus-lookup-keyboard-wide.png) | [竖屏](flutter-focus-lookup-keyboard-portrait.png)、[宽屏](flutter-focus-lookup-keyboard-wide.png) |

### 固定的专注模式页眉

Linux Chromium 在 1320、430 与 320 像素宽度下使用《我是猫》的九句节选测试了两套编译后的前端。从当前活跃单词滚动离开时，标题、进度行与退出按钮依然保持固定可见。宽屏下指针点击或竖屏下触控轻点均可返回标准学习模式并保留同一检查点；按 Esc 可将键盘焦点返回到可见的标准学习模式按钮。重新进入专注模式后，在保存请求仍被引擎扣留的情况下，下一个按键即可将活跃单词与输入提示拉回页眉下方的视野内。现有的专注模式冒烟测试也已在 Chromium 宽屏与竖屏下对两个前端全部通过。

| 状态 | Web | Flutter |
| --- | --- | --- |
| 浏览靠后句子 | [宽屏](web-focus-pinned-wide.png)、[竖屏](web-focus-pinned-portrait.png) | [宽屏](flutter-focus-pinned-wide.png)、[竖屏](flutter-focus-pinned-portrait.png) |
| 输入时返回当前单词 | [宽屏](web-caret-focus-wide.png)、[竖屏](web-caret-focus-portrait.png) | [宽屏](flutter-caret-focus-wide.png)、[竖屏](flutter-caret-focus-portrait.png) |

## 标准学习句子与竖屏面板

原生 `--study-panels` 运行配合入门语言包修订版 17 使用了《我是猫》。宽屏在右侧检查器中显示选中句；竖屏将摘要入口置于课文上方，并将句子、单词与语法标签页紧邻其下。从摘要页返回时保持“句子”标签页选中；“定位原句”操作在原文中打开第一句，点击“返回”则恢复所选面板及其滚动位置。两个前端在整个往返过程中均保留了 `neko` 中的部分输入 `n`。继续打字会将面板推进至第二句原句及其中文译文。

当前句子截图在两个原生 Linux 客户端中均使用了入门语言包修订版 19，展示了只读原文上方的固定假名注音与罗马音。在两个前端的两种宽度下，通过键盘跳转至原句并返回均保留了部分输入的单词，输入剩余按键则更新面板及其译文。此前的 Chromium 回环检查基于已保存的显示偏好分别验证了仅显示假名注音、仅显示罗马音以及纯原文显示；在 Web 中强制收窄行宽确认了 `吾` 与 `輩` 各自保持对齐的注音片段。

原生 `--study-panels` 运行还验证了通过键盘收起和重新展开译文，同时焦点保持在同一控件上。参考语言选择器会标出当前选项，且在选择期内按 Tab 与可打印字符键均不会影响练习检查点；选择英文、切回中文并用 Escape 关闭选择器后，焦点仍停留在参考语言控件上，并保留 `neko` 中的部分输入 `n`。该测试在 430 与 1320 像素宽度下覆盖了两个客户端。

两个前端均为 `吾輩` 显示了两行汉字构成条目，在打字到达 `は` 时隐藏该区块，并在部分输入 `n` 时显示 `猫` 的来源构件分组。构件表自固定 XML 按字节精确复现。修订版 27 的单词面板截图展示了从单词详情返回后的焦点状态，其中 KANJIDIC2 区块可见于“查看单词”上方。汉字构件数据与复现（`typologue-resources: README.md#kanji-components`）

| 视图 | Web | Flutter |
| --- | --- | --- |
| 当前句子 | [竖屏](web-current-sentence-portrait.png)、[宽屏](web-current-sentence-wide.png) | [竖屏](flutter-current-sentence-portrait.png)、[宽屏](flutter-current-sentence-wide.png) |
| 学习参考语言选择器 | [竖屏](web-study-reference-picker-portrait.png)、[宽屏](web-study-reference-picker-wide.png) | [竖屏](flutter-study-reference-picker-portrait.png)、[宽屏](flutter-study-reference-picker-wide.png) |
| 当前单词与汉字构成 | [竖屏](web-study-word-panel-portrait.png)、[宽屏](web-study-word-panel-wide.png) | [竖屏](flutter-study-word-panel-portrait.png)、[宽屏](flutter-study-word-panel-wide.png) |
| 竖屏语法 | [竖屏](web-study-grammar-panel-portrait.png) | [竖屏](flutter-study-grammar-panel-portrait.png) |

### 重试失败的学习译文

配合入门语言包修订版 29 的原生 `--study-panels` 运行导入了《我是猫》开头部分，并在第一个词中保存了 `wa`。一次受控的译文生成失败会显示“重试译文”。通过键盘激活后，每次尝试精确发送一条针对第 0 句、固定修订版与简体中文的显式请求；在两种布局下，焦点均先移至等待状态，随后移至返回的译文。已保存的打字位置与错误计数保持不变。

Rust 回归测试在翻译工作线程暂停期间排队发起独立翻译模型重试，并对非零起点学习片段中失败的共用模型结果执行重试。普通读取仍保留失败状态；显式重试则会合并等待中的任务、使用相同的句子地址，并复用已提交至该地址的结果。存在重叠的片段会从同一缓存中读取该句译文。

| 句子翻译失败 | Web | Flutter |
| --- | --- | --- |
| 重试操作 | [竖屏](web-study-translation-retry-portrait.png)、[宽屏](web-study-translation-retry-wide.png) | [竖屏](flutter-study-translation-retry-portrait.png)、[宽屏](flutter-study-translation-retry-wide.png) |

### KANJIDIC2 汉字资料

原生 `--kanji-reference` 检查配合修订版 26 入门包与扩展包打开《我是猫》，验证了 `吾` 与 `輩` 按书写顺序出现、`は` 不含汉字区块，以及 `猫` 显示 11 画、`ビョウ`、`ねこ` 与英文释义 `cat`。查看此前的单词、切换布局以及进入专注模式均会保留 `neko` 中的部分输入 `n`，专注模式查词面板保持紧凑。另一段已确认片段在两种日语参考语言设置下均会为 `代る代る` 中的 `代` 返回唯一一条汉字记录。[青空文库版本](https://www.aozora.gr.jp/cards/000148/files/789_14547.html) [KANJIDIC2 源格式](https://www.edrdg.org/kanjidic/kanjidic2_dtdh.html)

两份词典均包含 13,108 条与固定源字段一致的汉字记录，SQLite 通过主键执行字符查询。两个语言包均通过了完整性与外键检查，并在比对课文内容及校验现有校验和后复用了原有音频。两个 Linux 前端在使用入门包时于竖屏和宽屏下均通过检查，在使用扩展包时于宽屏下通过，且在上一版修订版 25 入门包下同样通过。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 汉字资料与字形构件 | [竖屏](web-kanjidic-portrait.png)、[宽屏](web-kanjidic-wide.png) | [竖屏](flutter-kanjidic-portrait.png)、[宽屏](flutter-kanjidic-wide.png) |

## 键盘导航至原句

Linux `--study-panels` 运行通过键盘遍历与 Enter 键打开《我是猫》中的高亮原句，原句会获得可见的键盘焦点。从“课文概览”返回时焦点回到 `打开课文概览`，从原句返回时则恢复 `定位原句` 操作按钮及原滚动位置。同一测试还在两种宽度下从学习单词控件打开“单词”详情并返回。两个前端均保留 `neko` 中的部分输入 `n` 并可继续接着打字。`--review-context` 运行还检查了单词详情中某个句内出现位置的键盘焦点与返回；`--study-grammar-scroll` 运行则检查了精确语法原句及其返回至已滚动卡片的行为。

在入门语言包修订版 27 下，测试会等待汉字资料加载完成后再打开单词详情。返回时，两个前端均使汉字资料保持在原位；在 430 与 1320 像素宽度下，“查看单词”均在距原垂直位置 2 像素以内重新获得焦点。[单词面板截图](#standard-study-sentence-and-portrait-panels)

原句页面在宽屏下采用 690 px 阅读栏，在竖屏下自适应可用宽度。`--study-panels` 与 `--personal` 运行检查了可见高亮及邻近的 48 px 朗读按钮。竖屏收藏检查添加了足够多的前文语境以将该句推至初始视口下方，并验证打开时会将高亮句滚动至底部导航栏上方。

| 布局 | Web | Flutter |
| --- | --- | --- |
| 竖屏 | [原句上的键盘焦点](web-source-keyboard-portrait.png) | [原句上的键盘焦点](flutter-source-keyboard-portrait.png) |
| 宽屏 | [原句上的键盘焦点](web-source-keyboard-wide.png) | [原句上的键盘焦点](flutter-source-keyboard-wide.png) |

## 标准学习中的可滚动语法列表

完全未修改的 RC9 原生应用在 360 × 740 桌面内容视口上通过了 `--study-grammar-scroll --minimum-study-viewport`。测试夹具暂扣一条生成的语法注解，输入当前单词的一部分，展开当前提示并切回语法列表以验证内部滚动位置保持不变，随后展示原句操作、打开原句并检查“返回”，再推进至下一句。最初的 Web 驱动点击曾落在了底部导航栏后面；早期的 Flutter 探测在外层课文移动后测到了被裁剪的语义标题。修正后的驱动改为测量可见标题并以更小步长滚动内部列表。原始日志与截图以及修正后的运行结果均位于 `app/.artifacts/native-compact-study-rc9-20261210/`。移动端、无障碍字体缩放及屏幕旋转切换仍待验证。

完全未修改的 RC7 Web 与 Flutter Debian 软件包配合入门包 r33 在竖屏下复测了暂扣语境注解检查。当注解送达时、输入按键保存后以及从原句返回后，两者均保持可见的语法卡片不动；推进到下一句时则从其第一张语法卡片顶部打开。测试框架现已支持导入选段后直接进入学习界面，并在导航后相对于可见页眉测量 Flutter 卡片位置。最初失败的断言、修正后的运行与截图位于 `app/.artifacts/native-study-review-rc7-20261209/`。

原生 `--study-grammar-scroll` 运行配合入门语言包修订版 17 使用了《我是猫》中的两句连续句子。受控本地测试夹具在学习者滚动到最后一张语法卡片时暂扣第一张语法卡片的语境解释。在两个前端的两种宽度下，当上方解释到达时、在练习保存期间以及从原句返回后，最后一张卡片均保持其位置不变；打字完成该句则会打开下一句的第一张卡片。准备状态提示保持在独立滚动列表下方。两个前端还同时通过了 `--study-panels` 与 `--passage-analysis`。源节选（`typologue-resources: language-packs/definitions/ja/corpus/soseki-i-am-a-cat.txt`）

| 状态 | Web | Flutter |
| --- | --- | --- |
| 分析准备中 | [竖屏](web-study-grammar-scroll-pending-portrait.png)、[宽屏](web-study-grammar-scroll-pending-wide.png) | [竖屏](flutter-study-grammar-scroll-pending-portrait.png)、[宽屏](flutter-study-grammar-scroll-pending-wide.png) |
| 分析已就绪 | [竖屏](web-study-grammar-scroll-ready-portrait.png)、[宽屏](web-study-grammar-scroll-ready-wide.png) | [竖屏](flutter-study-grammar-scroll-ready-portrait.png)、[宽屏](flutter-study-grammar-scroll-ready-wide.png) |

### 200% 浏览器缩放下的标准学习

两套原版 RC9 浏览器前端通过浏览器缩放 API 将实际 Chrome 标签页从 100% 缩放至 200%。此时的 640 × 1290 截图对应 320 × 645 CSS 视口，扣除垂直滚动条后 Web 端内容宽度为 312 CSS 像素。两者均通过键盘遍历到达句子、单词、语法标签页以及专注模式控件；Flutter 在用 Tab 移向屏外检查器行和单词详情按钮前先使用了 PageDown。两者均保留了原有的 `wag` 检查点，并以零错误将其推进至 `waga`。另一项对照测试复现了在打字目标上直接按 Tab 触发默认重打本句的行为。

原版 RC9 Web 将最后一个语法定位按钮聚焦在固定底部导航栏顶部下方 12.48 CSS 像素处，按下 PageDown 可使该控件露出。使用完全相同的 RC9 引擎与入门包 r34 对新版 Web UI 进行私有 Vite 重新构建后，在原生 Tab 导航下该控件呈现于导航栏上方 55.52 CSS 像素处；按 Enter 打开了精确的 `である` 出现位置，返回后在同一边界位置恢复了同一聚焦定位按钮。根容器在窄屏标准学习视图中使用了 68px 底部滚动内边距，而在原句、专注模式及 1320 CSS 像素标准学习视图中保持默认内边距。相关检查与截图位于 `app/.artifacts/rc9-study-real-zoom-20261210/` 与 `app/.artifacts/standard-study-rail-focus-20261210/rc9-browser-check/`。系统级文字缩放与移动硬件实测仍待验证。

## 日语读音分组

原生 `--reading-layout` 运行使用了入门语言包修订版 17。两个前端在包含竖屏标准学习与专注模式在内的视图中均在 `猫` 下方完整显示 `neko`，其中 `n` 已接受、`e` 带下划线。在强制 24 像素行宽下，Web 测试检查了词形组与提示行可各自独立滚动，且末尾的 `o` 可见。在窗口缩放、切换专注模式以及重新打开练习后，两个前端均保持 `sennpai` 中的 `sen` 处于已接受状态。Web 强制窄宽截图展示了 `先 / せん / se n` 与 `輩 / ぱい / pa i`，第二个 `n` 带下划线。受限宽度的 Flutter 组件测试框架验证了相同的读音片段、连续输入过程中稳定的居中 `neko` 显示，以及当 `今日` 与其输入提示均超出可用宽度时的独立滚动。

两个前端在修订版 27 下也均通过检查。当点击“我的练习”条目直接进入学习界面时测试夹具直接跟进，若打开课文概览则从概览页开始练习。

### 课文输入光标

配合入门语言包修订版 28 的两个原生 `--reading-layout` 运行在竖屏缩放与切换至专注模式期间均将光标保持在 `猫` 处，且部分输入 `n` 依然处于已接受状态。Web 检查观测到了从 `吾輩` 到 `は` 的同行滑动以及在减弱动画效果下的即时定位；强制收窄课文宽度使 `吾輩` 与 `先輩` 折行拆分时，仍在其末尾片段保留唯一可见的光标。Flutter 组件测试在向前移动、快速输入、折行、后退重打、布局变化及减弱动画效果下采样检测了绘制的光标，并验证了末尾片段及超大读音组内的裁剪标记。

同一修订版下，两个原生 `--focus-mode` 运行也在竖屏与宽屏宽度下通过了包含重打、查词与返回标准学习在内的全部流程。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 标准学习，`猫` | [竖屏](web-reading-neko-portrait.png)、[宽屏](web-reading-neko-wide.png) | [竖屏](flutter-reading-neko-portrait.png)、[宽屏](flutter-reading-neko-wide.png) |
| 专注模式，`猫` | [竖屏](web-reading-neko-focus-portrait.png) | [竖屏](flutter-reading-neko-focus-portrait.png) |
| 标准学习，`先輩` | [宽屏](web-reading-senpai-wide.png) | [宽屏](flutter-reading-senpai-wide.png) |
| 专注模式，`先輩` | [竖屏](web-reading-senpai-focus-portrait.png) | [竖屏](flutter-reading-senpai-focus-portrait.png) |
| 强制收窄课文行宽，`先輩` | [宽屏](web-reading-senpai-forced-wide.png) | 组件测试框架 |

### 概览与回顾中的日语注音

原生 `--readonly-readings` 检查导入了《我是猫》首章的 EPUB 节选。两个 Linux 客户端均在 `今日` 与 `隣家` 上方显示固定注音 `こんにち` 与 `となり`，并在罗马音层显示 `konnichi` 与 `tonari`。从“我的练习”打开课文概览不会创建练习会话；在学习过程中打开概览并返回则会保留 `今日` 处的部分输入 `kon`。课文回顾保留两层注音，并将 `今日` 准确标为曾跳过的单元。关闭两层注音后，原文、跳过状态及已保存检查点均保持不变。经核验的青空文本（`typologue-resources: language-packs/definitions/ja/corpus/soseki-i-am-a-cat.txt`）

原生 `--portion-coverage` 回归测试在已完成片段节选、课文回顾及归档回顾中核查了相同的跳过锚点。在课文、单词与语法标签页之间切换时，课文标签页保留各自的滚动位置。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 课文概览 | [竖屏](web-readonly-readings-overview-portrait.png)、[宽屏](web-readonly-readings-overview-wide.png) | [竖屏](flutter-readonly-readings-overview-portrait.png)、[宽屏](flutter-readonly-readings-overview-wide.png) |
| 标有已跳过 `今日` 的课文回顾 | [竖屏](web-readonly-readings-review-portrait.png)、[宽屏](web-readonly-readings-review-wide.png) | [竖屏](flutter-readonly-readings-review-portrait.png)、[宽屏](flutter-readonly-readings-review-wide.png) |

## 深色外观

两个 Linux 调试前端均通过了外观切换、重载后持久化保存，以及在切换专注模式与后续外观变更期间保留部分输入罗马音的检查。这组截图使用 1320 × 880 与 450 × 820 像素窗口。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 外观设置 | [宽屏](web-dark-settings-wide.png)与[竖屏](web-dark-settings-portrait.png) | [宽屏](flutter-dark-settings-wide.png)与[竖屏](flutter-dark-settings-portrait.png) |
| 标准学习 | [宽屏](web-dark-study-wide.png)与[竖屏](web-dark-study-portrait.png) | [宽屏](flutter-dark-study-wide.png)与[竖屏](flutter-dark-study-portrait.png) |
| 专注模式 | [竖屏](web-dark-focus-portrait.png) | [竖屏](flutter-dark-focus-portrait.png) |
| 快捷键捕获 | [宽屏](web-dark-dialog-wide.png) | [宽屏](flutter-dark-dialog-wide.png) |

## 原生英语与韩语设置

完全未修改的 Linux RC2 Web 与 Flutter Debian 软件包在隔离配置档案中配合原生 Tauri 桥接与 WebKitGTK 2.54.3 运行，两者均在 1320 × 880 与 430 × 820 分辨率下通过了 04c 与 04r 测试。英语音标开关在不切换当前日语学习语言的前提下独立持久化；韩语仅提供通用打字控件，并通过设置编辑器保存了图示的“先日语后英语”参考语言组合。该检查还验证了参考语言编辑取消、共享打字统计以及从“课文解读”返回后的键盘焦点恢复。

在 RC2 中，Web 端开关呈方形复选框样式，且两个客户端中的音标分组均使用通用注音标题。竖屏记录同时包含初始首屏与向下滚动后的下半部分位置；截图中的韩语参考语言组合为显式手动选择的结果，新建配置档案则会继承初始参考语言组合。

| 客户端 | 英语宽屏 | 英语竖屏 | 韩语宽屏 | 韩语竖屏 |
| --- | --- | --- | --- | --- |
| Web | [宽屏](web-rc2-settings-en-wide.png) | [竖屏](web-rc2-settings-en-portrait.png)、[下方控件](web-rc2-settings-en-portrait-lower.png) | [宽屏](web-rc2-settings-ko-wide.png) | [竖屏](web-rc2-settings-ko-portrait.png)、[下方控件](web-rc2-settings-ko-portrait-lower.png) |
| Flutter | [宽屏](flutter-rc2-settings-en-wide.png) | [竖屏](flutter-rc2-settings-en-portrait.png)、[下方控件](flutter-rc2-settings-en-portrait-lower.png) | [宽屏](flutter-rc2-settings-ko-wide.png) | [竖屏](flutter-rc2-settings-ko-portrait.png)、[下方控件](flutter-rc2-settings-ko-portrait-lower.png) |

### 草案中的语言分区与开关

编译后的 Web 与 Flutter 前端在 Chrome 158 中配合本地守护进程与入门语言包修订版 31 于 1320 × 880 与 430 × 820 下运行。两者在中英文界面语言下均分别显示独立的日语与英语专属选项。“每日学习量”与“课文解读”保持相互独立，韩语保留通用打字控件；键盘返回在竖屏下恢复焦点至“每日学习量”，在宽屏下恢复至“课文解读”。切换音标仅变更英语配置档案；切换日语输入方式则保持对应的宽容匹配行为。

新版 Web 开关行高 54–55 像素，轨道尺寸为 42 × 26 像素；在开启与关闭两种状态下，可见边框与浅色卡片的对比度为 7.51:1，与深色卡片的对比度为 8.55:1。深色模式下滑块与轨道的对比度在开启时为 5.96:1、关闭时为 7.98:1。以下较早的设置截图展示的是原始的“打字统计”行。

#### “通用打字”标题旁的“打字统计”入口

RC4 之后的两个前端均将 48 像素的“打字统计”操作置于“通用打字”标题旁，与日语、英语及韩语设置线框图保持一致。Chrome 158 配合本地守护进程在 1320 × 880 与 430 × 820 下于全部三种语言配置档案中验证了该操作：测试通过 Enter 打开页面、确认焦点落在“返回”上，随后返回原配置档案并恢复焦点与滚动位置。另一项冷启动 Flutter 检查在 430 × 820 下打开日语设置，此时该操作按钮完全位于视口下方；从初始焦点按 Tab 无需指针滚动即可将其带入视野，按 Enter 打开统计页，按“返回”恢复可见按钮与滚动位置。竖屏 Flutter 截图展示了这一键盘焦点状态。原生无障碍支持与物理输入仍待验证。

| 前端 | 宽屏 | 竖屏 |
| --- | --- | --- |
| Web | [标题操作](web-typing-statistics-heading-wide.png) | [标题操作](web-typing-statistics-heading-portrait.png) |
| Flutter | [标题操作](flutter-typing-statistics-heading-wide.png) | [标题操作](flutter-typing-statistics-heading-portrait.png) |

| 学习配置档案 | Web | Flutter |
| --- | --- | --- |
| 日语 | [宽屏](web-draft-settings-ja-wide.png)、[竖屏](web-draft-settings-ja-portrait.png) | [宽屏](flutter-draft-settings-ja-wide.png)、[竖屏](flutter-draft-settings-ja-portrait.png) |
| 英语 | [宽屏](web-draft-settings-en-wide.png)、[竖屏](web-draft-settings-en-portrait.png)、[深色宽屏](web-draft-settings-en-wide-dark.png) | [宽屏](flutter-draft-settings-en-wide.png)、[竖屏](flutter-draft-settings-en-portrait.png) |
| 韩语 | [宽屏](web-draft-settings-ko-wide.png)、[竖屏](web-draft-settings-ko-portrait.png) | [宽屏](flutter-draft-settings-ko-wide.png)、[竖屏](flutter-draft-settings-ko-portrait.png) |

#### 共享打字设置与管理操作

草案在日语与英语宽屏下将各语言专属标题与“通用打字”标题并排对齐。学习语言、每日目标与参考语言控件位于共享外观控件之前；“通用打字”包含共享开关与键盘快捷键。宽屏的“数据与内容”卡片将备份、存储、资讯来源与离线资源归为一组；竖屏与韩语宽屏则以单行三个等宽按钮展示“课文解读”、“备份与恢复”和“存储管理”，下方排列资讯来源与离线资源链接。

Chrome 158 配合真实守护进程与入门包 r33，在 1320 × 880 与 430 × 820 下于全部三种语言配置档案中测试了两套编译后的前端，英语界面还适配了 320 × 740 宽度。进入“课文解读”、“备份与恢复”和“存储管理”的全部 36 次键盘往返均保留了当前配置档案，进入时聚焦“返回”，返回时在实测像素误差内恢复原操作按钮与滚动位置（这些往返覆盖界面导航，未打开系统文件对话框或修改已存数据）。日语与英语宽屏还在“数据与内容”旁显示原有的摘要、语法与单词开关；Chromium 测量了其对齐分组，并为每个前端测试了 12 次持久化开关写入。在父页面全部关闭再从独立页面全部开启，使两处界面保持同步；反向操作序列与浏览器重载后，共享值在日语、英语与韩语间均完整保留。紧凑竖屏与韩语宽屏设置会打开同一独立页面并恢复键盘位置。物理设备无障碍测试仍待完成。

| 前端 | 宽屏 | 竖屏 |
| --- | --- | --- |
| Web | [管理操作](web-settings-management-wide.png) | [管理操作](web-settings-management-portrait.png) |
| Flutter | [管理操作](flutter-settings-management-wide.png) | [管理操作](flutter-settings-management-portrait.png) |

#### 学习语言、每日学习量与参考语言入口

竖屏设置将“每日学习量”与“参考语言”以一对等高卡片置于学习语言选择器下方；在宽屏尺寸下，三项入口排成单行对齐。两个前端配合 r33 守护进程在 Chromium 的 430 × 820 与 1320 × 880 下分别验证了日语、英语与韩语，英语界面在标签换行后也适配 320 × 740。按 Escape 关闭选择器可恢复其焦点，包括 Flutter 按钮测得的相同位置；在两种布局下，通过键盘进入并点击“返回”均会恢复“每日学习量”与“参考语言”入口焦点以及当前学习配置档案。[Web 竖屏](web-settings-top-portrait.png) · [Flutter 竖屏](flutter-settings-top-portrait.png)

## 文章缓存操作

两个 Linux 调试前端配合确定性本地测试提供程序与《我是猫》开头节选通过了 `--cache-actions`。该测试精简并清除了已存解读，在两句中有一句已准备就绪时截取了重新解析过程，并通过常规读取操作检查了完成后的课文概览及符合条件的语境结果，同时验证了重新解析后的原文与练习检查点。

两套编译后的浏览器前端配合修订版 31 入门包与本地守护进程回放了同一工作流。在报告一句已准备就绪后，测试框架在请求发出前拦截并拒绝了一次进度查询及第一次取消请求。两个前端均显示了错误提示并保持“取消解析”按钮可用；随后再次点击取消将原任务 ID 发送给守护进程。被阻塞的结果放行后，已提交的课文概览与打字检查点完好保留，且第二句未完成的语境结果未写入。此前的 Web 构建在轮询失败后曾无法发出取消请求。

引擎回归测试从长篇作品中选取了一段非零起点的两句片段，核查了原文范围、句子翻译运行期间的取消操作、从无效语境输出中的恢复，以及再次重新解析时对此前已提交结果的复用。

在导入的《我是猫》节选存在两个已保存修订版本的情况下，两套编译后的前端在 Chromium 中均显示非零的分词与输入计划占用量，每项占用均能标识较早练习会话所需的子集。测试打开“存储管理”，在两种宽度下查看文章缓存明细，打开限定范围的清理估算，随后恢复原定计划。Rust 回归测试核对了各类别总计，并确认清除已生成解读会保留两个修订版的分词与输入计划字节数，而移除不再需要的离线副本则会清理其缓存记录。

Rust 回归测试以较小的上限值验证了双缓存预算、老化与最近使用排序，确认投影与详情数据淘汰先于索引淘汰、回收索引仅推进对应来源的清理纪元，且运行中的概览可使用已通过校验的笔记完成综合归纳。包含超过 64 MiB 可清理缓存的配置档案可导出紧凑备份，并精确恢复其练习检查点与便携式摘要。

空闲压缩测试覆盖了有界增量压缩轮次、旧版数据库切换至增量模式、前台操作打断以及读取方推迟 WAL 截断等场景。配合 5 MiB 缓存测试夹具，Chromium 显示已打开的 Web 与 Flutter 存储视图在清理与空闲维护后由 109 MB 降至 106.9 MB，且随后可正常重新打开同一导入课文与练习光标。

一项引擎回归测试在输入并重练一段文章后重新打开配置档案，核查“练习记录和笔记”包含当前检查点、归档尝试与学习活动记录，且“其他本地数据”中的三行条目与类别总计完全一致。

守护进程回归测试读取连续的存储分页、按类别筛选已导入文章，并通过父级 ID 获取文章及“其他本地数据”明细；新增受管文件会使上一代列表过期，下一次请求会收到不含行数据的刷新结果。回环服务器测试还检查了分页资源行已禁用原生释放操作。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 文章缓存明细 | [宽屏](web-article-storage-breakdown-wide.png)与[竖屏](web-article-storage-breakdown-portrait.png) | [宽屏](flutter-article-storage-breakdown-wide.png)与[竖屏](flutter-article-storage-breakdown-portrait.png) |
| 精简缓存 | [宽屏](web-cache-trim.png)与[竖屏](web-cache-trim-portrait.png) | [宽屏](flutter-cache-trim.png)与[竖屏](flutter-cache-trim-portrait.png) |
| 清除解读 | [宽屏](web-cache-clear.png)与[竖屏](web-cache-clear-portrait.png) | [宽屏](flutter-cache-clear.png)与[竖屏](flutter-cache-clear-portrait.png) |
| 重新解析 | [宽屏](web-cache-rebuild.png)与[竖屏](web-cache-rebuild-portrait.png) | [宽屏](flutter-cache-rebuild.png)与[竖屏](flutter-cache-rebuild-portrait.png) |

### 全部文章缓存目录

Chromium 配合本地守护进程、修订版 31 入门包及确定性解析提供程序运行了两套编译后的前端。测试加载了《我是猫》与《猫的事务所》的已存解读；目录页显示了总计占用、每篇文章的总占用量及其报告的构成明细。在 1320 像素下卡片并排排列，在 430 像素下在视口内纵向堆叠；打开“管理”并返回时，键盘焦点恢复到该文章的操作按钮上。

取消全局精简保留了已存占用量；确认精简保留了两篇文章的摘要，确认清除则移除了两者已生成的摘要。两个固定练习光标及版本在整个过程中始终保持可用。

| 客户端 | 宽屏 | 竖屏 |
| --- | --- | --- |
| Web | [1320 像素](web-all-article-cache-wide.png) | [430 像素](web-all-article-cache-portrait.png) |
| Flutter | [1320 像素](flutter-all-article-cache-wide.png) | [430 像素](flutter-all-article-cache-portrait.png) |

## 备份与恢复

两个 Linux 调试前端在隔离的 X11 显示环境下通过了 `--backup` 测试。原生 GTK 文件选择器将 ZIP 与 CSV 保存至选定目标路径、取消了一次保存与一次恢复操作，并拒绝了格式错误的 ZIP 包；确认恢复则还原了已保存的检查点与偏好设置。该检查验证了文件选择器关闭后、确认后及返回设置后的键盘焦点，并包含在打开“备份与恢复”期间将窗口调整为竖屏尺寸的场景。

在 Chromium 的竖屏与宽屏宽度下，两个前端均通过浏览器导出了 ZIP 与 CSV，并将焦点返回到触发操作。取消文件选择或取消校验后的确认步骤均保留当前检查点；注入的可重试失败保持确认弹窗打开且不破坏当前学习数据。重试后成功恢复了已保存的检查点与偏好设置，在练习库刷新期间保持确认状态，并返回至韩语设置配置档案。Rust 测试套件在共享同一配置档案的两个并发引擎实例间验证了不同的恢复代次，并确认旧的确认回执会保留较新的结果。

同一 Rust 绑定通过了 Windows x64 与 macOS arm64 交叉编译检查，macOS 桥接层还针对 AppKit 完成编译并链接进了 arm64 Mach-O 探测程序。Windows 与 macOS 上的交互式文件选择器验证仍待完成。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 备份与恢复 | [宽屏](web-backup-wide.png)与[竖屏](web-backup-portrait.png) | [宽屏](flutter-backup-wide.png)与[竖屏](flutter-backup-portrait.png) |
| 确认恢复 | [宽屏](web-backup-confirm-wide.png)与[竖屏](web-backup-confirm-portrait.png) | [宽屏](flutter-backup-confirm-wide.png)与[竖屏](flutter-backup-confirm-portrait.png) |

### RC2 中的原生课文与导出对话框

在配备 GTK 3.24.49 与 WebKitGTK 2.54.3 的 Debian 13 上，两个原版 RC2 Debian 软件包在 1320 × 880 与 390 × 740 应用窗口中均打开了真实的宿主系统对话框，对话框自身采用 1096 × 822 桌面几何尺寸。课文导入检查采用常规应用启动与物理 X11 输入；导出检查使用真实的 Tauri 保存命令，在无窗口管理器的 Xvfb 显示环境下，导出测试框架在读取聚焦控件前会先恢复顶层 X11 输入焦点。

在 Web 端，通过 GTK 选择加载了一本 EPUB 及其第二章；从该已填充表单点击取消在两种布局下均保留了文件名、章节、滚动位置与键盘焦点。在 Flutter RC2 中，GTK 接受 EPUB 或 TXT 路径并关闭后，编辑器仍保持空白；从该空白表单点击取消保留了滚动位置并将键盘焦点返回至“选择课文文件”。在 Web 与 Flutter 端，全部八次导出取消操作均未生成任何输出文件，并把焦点返回至对应的 ZIP 或 CSV 操作按钮。

| 原生对话框 | Web 宽屏 | Web 竖屏应用 | Flutter 宽屏 | Flutter 竖屏应用 |
| --- | --- | --- | --- | --- |
| 课文文件 | [GTK](web-rc2-dialog-02f-wide.png) | [GTK](web-rc2-dialog-02f-portrait.png) | [GTK](flutter-rc2-dialog-02f-wide.png) | [GTK](flutter-rc2-dialog-02f-portrait.png) |
| 导出 ZIP | [GTK](web-rc2-dialog-04q-wide-zip.png) | [GTK](web-rc2-dialog-04q-portrait-zip.png) | [GTK](flutter-rc2-dialog-04q-wide-zip.png) | [GTK](flutter-rc2-dialog-04q-portrait-zip.png) |
| 导出 CSV | [GTK](web-rc2-dialog-04q-wide-csv.png) | [GTK](web-rc2-dialog-04q-portrait-csv.png) | [GTK](flutter-rc2-dialog-04q-wide-csv.png) | [GTK](flutter-rc2-dialog-04q-portrait-csv.png) |

### RC2 之后的 Flutter 课文文件选择

草案版本在每个编辑器实例中仅构建一次隐藏的宿主输入元素，在文件选择器激活期间保持其挂载状态，并在离开编辑器时将其移除。文件选择按钮与 EPUB 章节选择器为相互独立的无障碍控件。

在宿主机构建的 Flutter 调试二进制文件于常规 Linux Tauri 启动方式下配合 GTK 3.24.49、WebKitGTK 2.54.3 与入门语言包修订版 31 运行。真实的 GTK 选择在独立配置档案中均成功接受 EPUB 与 TXT 文件。从已填充的 EPUB 表单中，在 1320 × 880 与 390 × 740 下点击取消均保留了文件名、所选章节与视口位置，原生键盘焦点返回到“选择课文文件”。随后选择“导入”将第二章及其作者、路径与正文持久化存入 SQLite。

Flutter Linux `--article-import-navigation` 冒烟测试配合本地原生引擎在两种布局下均已通过。范围更广的 Chromium 驱动在先前与当前编译的 Flutter 构建上均于竖屏“发现”页搜索框处超时；当前的 Chromium EPUB 检查与真实原生课文导航均已通过。编译后的 Chromium EPUB 检查也在两种宽度下通过了测试，涵盖了保持挂载的输入元素、格式错误提示后读取有效的第二章，以及选择章节后保持独立的文件选择按钮。[Web 与 Flutter 文章回归测试配置](#article-import-editor)

| 原生状态 | 证据 |
| --- | --- |
| 宽屏应用 | [GTK 对话框](flutter-draft-article-picker-wide.png)、[取消后的表单](flutter-draft-article-picker-wide-after.png) |
| 竖屏应用 | [GTK 对话框](flutter-draft-article-picker-portrait.png)、[取消后的表单](flutter-draft-article-picker-portrait-after.png) |
| TXT 选择 | [已填充表单](flutter-draft-article-picker-txt.png) |
## 语言包发布

在 390 和 1320 像素宽度下，两个 Linux 前端均将推荐的韩语入门包显示为 12.3 MB，且不将其计入本地存储总占用。原生文件选择器拒绝了不相关的语言包，在取消选择后恢复了焦点，并导入了依据入门包修订版 17 复现的归档文件。安装后，本地化已安装卡片替换了推荐项，并将焦点置于其“管理”操作上。卸载后则恢复了推荐项。在竖屏与宽屏之间调整窗口大小后，Chromium 检查也将焦点返回到了存储明细操作。归档构建配方（`typologue-resources: README.md#recommended-korean-starter`）

| 资料目录 | Web | Flutter |
| --- | --- | --- |
| 推荐语言包 | [宽屏](web-recommended-pack-wide.png)与[竖屏](web-recommended-pack-portrait.png) | [宽屏](flutter-recommended-pack-wide.png)与[竖屏](flutter-recommended-pack-portrait.png) |

两个 Linux 前端均在隔离的 X11 显示环境下通过 GTK 选择器导入了真实的 `.typopack` 文件。测试在安装语言包前先后取消了选择器和已校验的预览界面，随后确认原始归档文件仍保留在原处。重启应用后激活了所选版本，并再次切换回内置语言包。测试先后取消并确认了非活动版本的移除操作，同时保留了学习断点。Windows x64 与 macOS arm64 的壳层及测试源码均已通过交叉检查，其中包括面向 macOS 的 AppKit 桥接链接探测。这些宿主平台上的交互式实机验证仍有待完成。

内置版本详情展示了来自已安装清单的“资料内容”，且“正在使用”和“将在下次启动时使用”状态可同时显示。韩语交换包提供了辞典和入门对话课程。其卸载确认界面标明了本地化后的版本名称，报告了已占用大小，并提示学习记录将予以保留。原生键盘检查在取消卸载时将焦点恢复至“卸载”，并在从目录移除后恢复至韩语推荐项。

Linux 键盘测试在取消选择器和取消已校验预览后均返回到了目录的“导入资源”操作。更新预览则返回到同一版本的“导入更新”。安装完成后点击“完成”恢复了该目录操作。预览界面显示文件名以及分开的源文件大小与预计占用行；结果界面则显示实测大小和原始文件状态。

在 Chromium 中 430 和 1320 像素宽度下，模拟的传输响应验证了暂存阶段取消、发布锁、导入失败，以及在保留原文件前提下重试并安装该版本的流程。紧凑布局测试在取消选择器后恢复了目录滚动位置。两个客户端在预览、暂存取消和导入完成后，均返回至同一版本的“导入更新”操作。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 导入预览 | [宽屏](web-resource-import-preview-wide.png)与[竖屏](web-resource-import-preview-portrait.png) | [宽屏](flutter-resource-import-preview-wide.png)与[竖屏](flutter-resource-import-preview-portrait.png) |
| 导入结果 | [宽屏](web-resource-import-result-wide.png)与[竖屏](web-resource-import-result-portrait.png) | [宽屏](flutter-resource-import-result-wide.png)与[竖屏](flutter-resource-import-result-portrait.png) |
| 已安装语言包 | [宽屏](web-resource-language-pack-wide.png)与[竖屏](web-resource-language-pack-portrait.png) | [宽屏](flutter-resource-language-pack-wide.png)与[竖屏](flutter-resource-language-pack-portrait.png) |
| 已选定版本 | [宽屏](web-resource-next-release-wide.png)与[竖屏](web-resource-next-release-portrait.png) | [宽屏](flutter-resource-next-release-wide.png)与[竖屏](flutter-resource-next-release-portrait.png) |
| 确认卸载 | [宽屏](web-resource-uninstall-wide.png)与[竖屏](web-resource-uninstall-portrait.png) | [宽屏](flutter-resource-uninstall-wide.png)与[竖屏](flutter-resource-uninstall-portrait.png) |

### 通过 RC5 安装包发布并验证扩展包 r33

两个精确对应的 RC5 Debian 安装包均在带真实 GTK 的隔离 Linux Xvfb 环境中运行，并从发布路径安装了经独立校验的 `typologue-expanded-r33.typopack`。该归档文件大小为 844,195,840 字节，其清单列有 780 个负载条目。重启应用后激活了扩展包 r33。已安装清单与归档文件一致，翻译数据库也与清单一致。随后 VOA 示例返回了仅存在于扩展包中且带有出处的 Tatoeba 词条 `493913`。第二次重启后重新激活了内置入门包。取消卸载时保留了已安装副本，而确认移除非活动版本后则将其移除，同时保留了原始归档文件。

两个前端在导入前均以键盘输入 `waga` 固定了一篇本地文章和一节内置课程的进度。本地文章在两次版本激活和一次移除期间始终保持了完全一致的暂停会话与输入方案。在扩展包运行期间，该入门包课程拥有独立作用域的会话对当前活动语言包不可用；其 SQLite 记录保持逐字节一致，且在回退至内置语言包后仍可继续使用同一暂停会话。精确校验和、选择器截图、断点 JSON、运行轨迹与测试运行器位于 `app/.artifacts/pack-archives/r33/native-rc5/`。

### 存储与选择器故障恢复

已编译的 Web 与 Flutter 构建产物在 Chromium 中以 420 和 1100 像素宽度运行，并使用模拟原生桥接响应。首次存储请求失败后，点击重试恢复了资料目录。在韩语语音详情页中，选择器拒绝了第一个归档文件；点击“选择资源文件”后，选择器以相同的 `speechModel` 和 `ko` 限制条件重新打开。成功响应后打开了预览界面且不再显示之前的错误。取消后释放了该预览令牌并返回“导入更新”；在重试打开的选择器内部取消时也返回到同一详情页。Web 键盘测试在成功选择文件后将焦点置于“返回”。[资源导入行为](../../design/product/vision-and-prd.md#332-importing-local-resource-files)

`--storage-refresh-recovery` 场景从本地守护进程加载了实际清单行，在测试响应中设置了压缩标记，并拒绝了随后按计划发起的读取请求。已编译的 Web 与 Flutter 前端保留了先前的清单行，并将键盘焦点维持在“查看存储明细”上。两者均展示了错误信息及“重试”按钮。通过键盘触发重试后重新拉取了最新清单并清除了错误。此前的 Web 客户端则在出错后继续使用先前清单行而未提供重试入口。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 存储重试 | [宽屏](web-storage-load-failed-wide.png)与[竖屏](web-storage-load-failed-portrait.png) | [宽屏](flutter-storage-load-failed-wide.png)与[竖屏](flutter-storage-load-failed-portrait.png) |
| 选择器校验失败 | [宽屏](web-resource-retry-wide.png)与[竖屏](web-resource-retry-portrait.png) | [宽屏](flutter-resource-retry-wide.png)与[竖屏](flutter-resource-retry-portrait.png) |
| 成功预览 | [宽屏](web-resource-retry-success-wide.png)与[竖屏](web-resource-retry-success-portrait.png) | [宽屏](flutter-resource-retry-success-wide.png)与[竖屏](flutter-resource-retry-success-portrait.png) |

## 模型回执锁恢复

RC5 之后的首轮并行 Rust 测试套件在注册表事务关闭后进行回执探测时返回了 `busy`。一项针对性的 Linux 回归测试通过保留一个重复的注册表描述符，复现了并发进程启动时的锁生命周期。在之前的源码上，即使事务结束，回执探测仍处于阻塞状态。加入显式解锁后，探测在事务进行期间仍会返回可重试的 busy 响应，随后即可恢复精确回执，同时保留原始归档文件，并在重复描述符仍打开的情况下记录不确定的移至回收站结果。两份针对性日志分别位于 `app/.artifacts/model-registry-lock-baseline.log` 和 `app/.artifacts/model-registry-lock-fixed.log`。

## 资源导入进度

两个 Linux 前端在编译包含 47,379 行数据的韩语交换包归档时，均显示了实测的暂存百分比。每次运行都在宽屏模式下于发布前取消导入，确认暂存目录已清除且原始归档完好无损，随后在竖屏模式下成功导入了同一文件。Web 测试还使用 76,584,960 字节的 VITS 语音归档执行了相同的取消与重试流程。[语音归档导入](web-voice-import-progress-portrait.png)

已编译的 Chromium 前端还接收了模拟的选择器预览、40% 的暂存进度响应，以及随后一次失败的进度查询调用。下一次成功调用展示了不定长安装进度，并在安装结果挂起期间禁用了“取消”和“返回”。放行结果后界面打开了成功页。此前的 Web 前端在进度调用失败后会直接中止。打包好的 RC2 测试已分别验证了实际的原生文件选择器与语言包安装流程。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 归档暂存 | [宽屏](web-resource-progress-wide.png)与[竖屏](web-resource-progress-portrait.png) | [宽屏](flutter-resource-progress-wide.png)与[竖屏](flutter-resource-progress-portrait.png) |

引擎回归测试覆盖了令牌隔离、进度偏移量、准备阶段取消，以及进入发布阶段后拒绝取消等行为。Android Web APK 已成功构建，iOS 模拟器、Windows x64 与 macOS arm64 目标也已通过交叉检查。

Linux 引擎测试验证了移动端私有副本路径从部分复制到预览再到安装的完整过程。完整链接副本与保留的句柄报告了相同的归档长度和清单代次。测试还计量了暂存的备份与语音文件，跳过了无关缓存项与符号链接，并验证移除临时文件后会释放其空间占用计费。被拒绝的源文件、取消导入及完成安装均会释放归档字节占用。独立的翻译模型测试覆盖了相同的预览与安装空间核算逻辑。Android 与 iOS arm64 构建均已通过 Rust 壳层交叉检查。

## 本地模型、翻译与录音

资源详情截图使用了经验证的 Qwen3 4B 推理组件与内置入门语言包。两个 Linux 前端均检查了权重与推理程序大小、共用的翻译模型空间核算及其指向模型的链接，并确认录音控件会将经验证的日语 WAV 音频送往播放。这些详情页均可从资源目录与存储概览两条路径返回。在补充原生 Windows 与 macOS 推理组件格式后，两项检查均随入门包修订版 28 再次通过。

Chromium 在 390 和 1320 像素宽度下的检查通过只读桥接提供了托管翻译模型与神经语音清单的夹具数据。两个客户端均显示了实测大小以及独立的“将在下次启动时使用”或“正在使用”状态。语音试听则提供了具备 48 逻辑像素点击区域的语言专属控件。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 本地语言模型 | [宽屏](web-resource-language-model-wide.png)与[竖屏](web-resource-language-model-portrait.png) | [宽屏](flutter-resource-language-model-wide.png)与[竖屏](flutter-resource-language-model-portrait.png) |
| 共用翻译模型 | [宽屏](web-resource-translation-model-wide.png)与[竖屏](web-resource-translation-model-portrait.png) | [宽屏](flutter-resource-translation-model-wide.png)与[竖屏](flutter-resource-translation-model-portrait.png) |
| 语言包录音 | [宽屏](web-resource-voice-pack-wide.png)与[竖屏](web-resource-voice-pack-portrait.png) | [宽屏](flutter-resource-voice-pack-wide.png)与[竖屏](flutter-resource-voice-pack-portrait.png) |

### RC5 安装包中的托管 OPUS-MT

两个精确对应的 RC5 Debian 安装包均通过真实 GTK 选择器导入了 83,312,640 字节的日译英 OPUS-MT 归档，并搭配本地保留的 CTranslate2 与 SentencePiece 运行时。两者在初始状态下均显示同一句新导入的 `図書館の隣で古い地図を見つけました。` 译文不可用。重启后，常规精读界面显示了 `I found an old map next to the library.` 及“独立翻译模型”来源标注。每个前端均从已安装的指纹目录发起了一次真实推理调用；随后的重启直接复用了该结果而未再次调用。停用并重启后，先前请求过的句子与新句子均返回不可用，同时原文保持不变。各自隔离的配置档案之间没有共用模型。

“已选定”与“正在使用”版本保护机制均阻止了卸载。两个客户端最终都通过界面移除了非活动安装版本，并保留了原始归档文件。包含会话与输入方案在内的精确 `waga` 暂停断点在两个配置档案中均保持一致。校验和、日志、结构化结果与截图位于 `app/.artifacts/candidates/0.1.5-rc.5/linux/verification/managed-provider-r33/`。

### 独立句子翻译

基于 `604291e` 构建的两个 Linux 0.1.4 软件包均运行了独立配置的 INT8 OPUS-MT 日译英推理组件，配合 CTranslate2 4.9.2 与 SentencePiece 0.2.3。验证环境仅启用了回环网络接口。两个前端均可从“资源”和“存储管理”打开该模型，显示其 83.3 MB 的运行程序与模型资产，并在双语选段预览和常规精读中展示“独立翻译模型”来源归属。在同一离线环境下，Chrome 与 Firefox 也通过回环启动器验证了两个已编译前端。[原始 OPUS-MT 检查点](https://huggingface.co/Helsinki-NLP/opus-mt-ja-en) · 复现推理组件（`typologue-app: README.md#desktop-dedicated-sentence-translation`）

当存在人工编写的译文时，引擎会优先保留该译文。作品预览中的漱石第 3 句与从该句起始的已采纳选段首句共用了同一条持久化缓存行。更换推理组件标识则会生成新的缓存结果。在同时配置了两种运行时的档案中，符合条件的独立翻译模型优先生效；当独立推理程序退出并返回错误时，已配置的本地指令模型会为当前请求提供译文。

三句日译英测试句分别覆盖了图书馆场景、具名人物与否定表达，以及书籍订购数量。Linux 宿主机采用 Intel Core i5-12500H 处理器，使用 2 个推理线程。延迟按 40 ms 轮询周期测量每次未命中缓存的引擎请求直到首条就绪译文返回的时间；峰值 RSS 测量翻译期间推理进程的常驻内存；文件大小则为对比所用的常规可执行文件报告的占用大小。

| 本地提供方 | 单句未缓存耗时 | 推理进程峰值 RSS | 运行时与模型文件 |
| --- | --- | --- | --- |
| OPUS-MT INT8 与 CTranslate2 | 0.45–0.49 秒 | 534 MiB | 83.3 MB |
| Qwen3 4B 与 llama.cpp | 5.05–5.58 秒 | 4.20 GiB | 2.51 GB |

独立翻译模型准确保留了图书馆、田中（Tanaka）的人名与否定语义，以及三本书的数量信息，但在 `さん` 前加上了带性别色彩的敬称“Mr.”。共用语言模型保留了前两项语义，但将数量生硬地译为“The book I ordered is three.”。在守护进程启动后，两个提供方重新打开这三条缓存结果均耗时约 0.7 ms。

Linux 守护进程从带校验和的归档导入了带标签的英译简中 OPUS-MT 版本。重新打开后，桌面推理组件从以指纹命名的发布目录读取源标签，将 `Please close the door.` 译为 `请关门` 并标注为独立翻译模型来源。源归档文件保持可用，再次重新打开时直接复用了缓存结果。[带标签模型格式](../../design/architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats)

| 界面 | Web | Flutter |
| --- | --- | --- |
| 双语选段预览 | [宽屏](web-dedicated-translation-preview-wide.png) | [宽屏](flutter-dedicated-translation-preview-wide.png) |
| 常规精读中的句子翻译 | [竖屏](web-dedicated-translation-study-portrait.png) | [竖屏](flutter-dedicated-translation-study-portrait.png) |
| 独立翻译模型详情 | [竖屏](web-dedicated-translation-resource-portrait.png) | [竖屏](flutter-dedicated-translation-resource-portrait.png) |

#### 重开应用时的缓存回退译文

在离线 Linux 守护进程档案中，已配置的英译简中独立模型测试运行器在首次推理请求时退出；随后 Qwen2.5 0.5B 将导入的 `The lantern went out.` 译为 `灯笼熄灭了。`，并标注为“本地模型”来源。守护进程重启后的首次精读请求返回了同一条就绪记录，而调用日志仍显示两种运行时各仅尝试了一次。Rust 回归测试还通过作品预览绑定打开了该缓存结果，并验证当两个提供方缓存中都存在译文时，既有独立翻译模型结果优先胜出。

### 托管翻译模型发布

基于 `9070ec6` 构建的两个 Linux x86-64 桌面软件包在本地配置了 CTranslate2 4.9.2 与 SentencePiece 0.2.3 的条件下，通过原生选择器导入了日译英 INT8 OPUS-MT 模型。测试环境仅启用了回环网络接口。首个版本安装占用 83,297,282 字节。重新打开后，已安装模型以独立翻译模型来源译出了测试句。归档与运行时配置（`typologue-app: README.md#desktop-dedicated-sentence-translation`）

两个客户端均从“资源”和“存储管理”打开了同一版本。在客户端漏收引擎已提交响应的情况下，两者都恢复了导入回执并保留了原始归档。更新操作拒绝了不同翻译方向的模型；使用相同权重重新打包的更新则创建了第二个版本。客户端分别选用了两个已安装版本，对已选定与正在使用的版本实施了保护，停用当前版本，并在重启释放租约后卸载了两个版本。Rust 测试还覆盖了两个翻译方向相互独立的版本选择；回环测试则验证了只读检查功能仍可用且原生写入操作已禁用。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 校验归档 | [宽屏](web-managed-translation-archive-preview-wide.png)与[竖屏](web-managed-translation-archive-preview-portrait.png) | [宽屏](flutter-managed-translation-archive-preview-wide.png)与[竖屏](flutter-managed-translation-archive-preview-portrait.png) |
| 运行中的模型详情 | [宽屏](web-managed-translation-running-details-wide.png)与[竖屏](web-managed-translation-running-details-portrait.png) | [宽屏](flutter-managed-translation-running-details-wide.png)与[竖屏](flutter-managed-translation-running-details-portrait.png) |
| 确认卸载 | [宽屏](web-managed-translation-uninstall-wide.png)与[竖屏](web-managed-translation-uninstall-portrait.png) | [宽屏](flutter-managed-translation-uninstall-wide.png)与[竖屏](flutter-managed-translation-uninstall-portrait.png) |

### 桌面端翻译宿主环境

在仅启用回环网络的 Linux 环境中，守护进程使用真实的 INT8 OPUS-MT 权重翻译了一句日语句子。无论是可执行推理组件还是配合附带 Python 脚本的解释器，均返回了独立翻译模型结果。存储清单统计了本地文件占用，重新打开每个配置档案时均返回了相同的 SQLite 缓存条目。

x86-64 Windows 守护进程在 Wine 下使用 Windows 版 Python、CTranslate2 4.9.2 和 SentencePiece 0.2.3 运行了同一模型。测试验证了翻译输出、独立翻译模型来源标注、存储总计与重开后的缓存复用。Wine 还运行了三项 Windows 归档测试，覆盖发布、版本选择、租约保护、卸载、无效输入及源文件替换。Windows MSVC Tauri 壳层与 Rust 测试通过了类型检查。Wine 测试装置禁用了 OpenMP 亲和性设置，以适配 Wine 尚不完整的 NUMA API。Windows 启动器配置（`typologue-app: README.md#windows-launcher`）

Apple Silicon macOS Tauri 壳层与浏览器守护进程已完成交叉编译，并链接了共用的翻译提供方。macOS 与原生 Windows 桌面系统上的交互式翻译和资源选择器验证仍有待进行。

### 系统朗读语音资源

基于 `a5bd183` 的两个 Linux 0.1.4 软件包将检测到的 eSpeak NG 语音并列展示在语言包录音旁。“资源”和“存储管理”均可打开同一详情页。在已安装应用中，英语、日语与韩语试听均推进了 WebKitGTK 媒体时钟。返回上一级时会暂停试听、丢弃未放行的采样，并恢复先前“资源”页面的滚动位置。客户端还正确处理了省略可选系统条目的存储响应。

守护进程将全部三段试听波形与本地直接合成的结果进行了比对，并验证零字节的系统条目不会改变语音分类总计（使其保持等于录音字节数）。Chrome 与 Firefox 通过回环服务器在两个已编译前端上运行了试听测试。既有的资源详情冒烟检查也在两个 Linux 软件包中通过。

在 `ca061bf` 完成桌面系统语音改动后，Tauri 壳层、Rust 引擎与原生冒烟测试已在 Linux 上针对 `aarch64-apple-darwin` 和 `x86_64-pc-windows-msvc` 通过了类型检查。壳层检查使用了 Clang 编译 macOS Objective-C 辅助模块，并使用 LLVM 资源编译器及生成的 Windows 图标。Windows 工作脚本通过了 PowerShell 解析器检查。Linux 夹具测试覆盖了各项子进程契约、区域选择、文本处理、PCM 校验与超时行为。通过已安装的 macOS 与 Windows 系统语音进行的实际播放仍需在原生宿主机上进行冒烟测试。桌面系统语音（`typologue-app: README.md#desktop-system-speech`）

基于 `ca061bf` 的两个 Linux 软件包在离线状态下于宽屏播放了英语和日语系统语音试听，并在竖屏播放了韩语试听。离开详情页时会停止播放并恢复打开时的资源视图。在仅启用回环网络接口的情况下，守护进程还通过 eSpeak NG 合成了每条导入测试句及其首个单词的语音。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 资源页中的系统语音 | [宽屏](web-system-speech-resources-wide.png) | [宽屏](flutter-system-speech-resources-wide.png) |
| 系统语音详情 | [宽屏](web-system-speech-detail-wide.png)与[竖屏](web-system-speech-detail-portrait.png) | [宽屏](flutter-system-speech-detail-wide.png)与[竖屏](flutter-system-speech-detail-portrait.png) |

### 托管神经语音发布

基于 `0300582` 的 Linux x86-64 软件包通过原生文件选择器导入了量化版英语 VITS VCTK 语音，搭配 Sherpa-ONNX v1.12.20 运行。测试环境仅启用了回环网络接口。该语音占用 76,575,498 字节，且源归档文件予以保留。“资源”和“存储管理”均可打开同一语音详情。运行时配置（`typologue-app: README.md#desktop-offline-neural-speech`） · [VCTK 模型](https://k2-fsa.github.io/sherpa/onnx/tts/pretrained_models/vits.html#vits-english-multi-speaker-109-speakers)

在两个客户端中，试听样本、精读句子及其当前单词均通过 WebKitGTK 播放了彼此不同的 22.05 kHz 单声道 PCM 音频。本地推理程序准确接收到了正在运行版本的模型路径。更新操作要求语言一致，并在重启前保持当前使用中的语音不变。两个前端均在重启后释放了旧版本并予以移除，随后停用新版本并在再次重启后将其移除；原精读句子随后改由 eSpeak NG 播放。注册表测试还覆盖了语言或校验和错误的归档，以及合成探测失败时保留先前选定版本的情况。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 语音归档审核 | [宽屏](web-neural-voice-archive-wide.png)与[竖屏](web-neural-voice-archive-portrait.png) | [宽屏](flutter-neural-voice-archive-wide.png)与[竖屏](flutter-neural-voice-archive-portrait.png) |
| 运行中的语音详情 | [宽屏](web-neural-voice-details-wide.png)与[竖屏](web-neural-voice-details-portrait.png) | [宽屏](flutter-neural-voice-details-wide.png)与[竖屏](flutter-neural-voice-details-portrait.png) |

### 桌面端神经语音宿主环境

在禁用网络的情况下，Linux 引擎与 Wine 下的 x86-64 Windows 引擎使用 Sherpa-ONNX v1.12.20 导入了同一份英语 VCTK 语音及其更新包。两者均校验了所选归档、为精确版本生成了 WAV 试听、合成了一句导入的精读句子、在更新期间保持运行版本不受影响，并在重新打开后移除了旧版本。Windows 检查使用了包含 Unicode 字符的配置档案路径。预备好的 Windows 可执行文件也能够完整接收日语和韩语文本，并通过英语模型写出 22.05 kHz 单声道 PCM。运行时配置（`typologue-app: README.md#desktop-offline-neural-speech`）

Apple Silicon macOS 应用与守护进程已交叉编译并链接 Sherpa-ONNX 提供方；通用运行时包含 Apple Silicon 与 Intel 架构切片。结合原生资源选择器与音频播放的交互式验证在 macOS 与 Windows 上仍有待进行。经过模型与前端完整验证的日语神经语音也仍待确定。

### 日语神经语音兼容性与可懂度评估

经评估的两个 Piper Plus Tsukuyomi 导出模型除了 Sherpa-ONNX v1.12.20 中 Piper 计算图接口所支持的参数外，还要求额外的语言、韵律或说话人输入。相比之下，CSS10 日语 epoch 299 导出模型暴露了音素 ID、输入长度与尺度参数等标准 Piper 输入张量。其原始 ONNX 文件的 SHA-256 为 `fbcd0186e04e9eb9014c32d61892b687a9d218e679fb22ecc7819a686cdc2bea`。[Tsukuyomi 模型文件](https://huggingface.co/ayousanz/piper-plus-tsukuyomi-chan) · [固定版本 CSS10 导出模型](https://huggingface.co/ayousanz/piper-css10-ja/resolve/2546b28de5147f3085c403b68ea3924f64aaf220/css10_ja_full_evaluation/css10_ja_epoch299.onnx)

在 CSS10 探测中，ONNX 元数据选择了 Sherpa 的字符前端，并关闭了自动空白与边界插入。词表将 `U+E200 + id` 处的每个字符映射回其原始 ID。针对 `吾輩は猫である` 的两条未填充序列仅在助词辅音 `w` 与 `h` 处存在差异。Linux 推理程序在离线状态下合成了两条不同的 22.05 kHz 单声道波形。[发布者的音素 ID 映射](https://github.com/ayutaz/piper-plus/blob/d82458143860afd2f6b7ba4502b46b9796231b7c/src/python/piper_train/phonemize/jp_id_map.py)

第二项测试针对六条日语样本，在 Open JTalk 全上下文标签上运行了发布者同期的音素转换器。其符号映射与导出模型一致，且所有输入符号均已覆盖。处于日语模式的离线 INT8 Whisper tiny 模型准确转写了 `よろしくお願いします。` 的 Open JTalk 对照音频，而其对 CSS10 片段的转写结果却是 `と、無しこでら`。无论是否保留发布者的重音标记，全部六条 CSS10 转写结果均与输入文本存在显著偏离。该候选模型目前仅作为运行时兼容性验证结果，尚未提供用于学习的发布包。[发布者的音素转换器](https://github.com/ayutaz/piper-plus/blob/d82458143860afd2f6b7ba4502b46b9796231b7c/src/python/piper_train/phonemize/japanese.py) · [Whisper tiny 测试模型](https://huggingface.co/csukuangfj/sherpa-onnx-whisper-tiny/tree/65176e2deb88badc814a94058666cadccc29b61c)

日语神经语音资源试听与暂存安装检查现已改用《我是猫》开篇中固定下来的 `わがはいわねこである。` 读音（包含主题助词）。一项共用校验会拒绝所有 PCM 采样值完全相同的 WAV 文件。在离线 Linux 应用测试中，一个静音的暂存版本在选定语音前即校验失败；而一个确定性的可听测试夹具则顺利完成安装，并在其精确版本试听中收到了相同的固定样本。当该夹具返回恒定值 PCM 时，试听会报告失败。原有的英语 VCTK 版本仍可通过 Sherpa-ONNX v1.12.20 正常安装，并返回 30,208 字节的 PCM 试听音频。

在 Linux 上配合 Sherpa-ONNX v1.13.2 且禁用网络时，Supertonic 3 INT8 生成了 44.1 kHz 单声道 PCM 音频。在预设 0 下，Whisper 识别出了问候语和 `名前はまだない`，但未能复现固定开篇句与点咖啡请求；将去噪步数增至 16、测试六个预设以及尝试插入短语停顿均未能恢复出固定开篇句。转换后的归档文件 SHA-256 为 `82fa96f91c4ef8abaae3a14a3f4153facf88bed821d1f7331cec2700f432c427`。发布者在 OpenRAIL-M 协议下提供该权重。[Sherpa-ONNX 模型说明](https://k2-fsa.github.io/sherpa/onnx/tts/supertonic.html) · [发布者模型与许可证](https://huggingface.co/Supertone/supertonic-3)

带有 Open JTalk 的 Piper Plus v2.1.0 Linux 可执行程序使用旧版与 zs-v1 版 Tsukuyomi 语音以及独立的 CSS10 六语言 MB-iSTFT 导出模型生成了音频。其词元轨迹保留了固定的主题助词和促音。固定版本的 ONNX Runtime 1.17.1 C API 也直接运行了原始 zs-v1 计算图；在其余输入完全不变时，将助词从 `/wa/` 切换为 `/ha/` 会改变生成的 PCM 波形。Whisper 在这三种语音上均多次出现识别偏差，但能识别相同的 Open JTalk 对照问候语。[Piper Plus 运行时](https://github.com/ayutaz/piper-plus/releases/tag/v2.1.0) · [Tsukuyomi 语音条款](https://huggingface.co/ayousanz/piper-plus-tsukuyomi-chan/resolve/d15064792c4e4f2ffd66c10ecc2fd5a99ff0e16a/releases/zs-v1/NOTICE.md) · [CSS10 六语言导出模型](https://huggingface.co/ayousanz/piper-plus-css10-ja-6lang)

社区版日语 MeloTTS 导出模型的声调感知词典无法在固定版本的 Sherpa VITS 命令下加载。另一项独立探测通过 ONNX Runtime 向未修改的模型显式传入音素与声调张量后，Whisper 识别出了 `よろしくお願いします` 及固定开篇句的部分内容，但仍改动了开篇音节和点咖啡请求。该导出模型使用了全零日语 BERT 嵌入向量。以上评估均仅依赖单个本地识别器，人工听感验收仍有待开展。[固定版本 MeloTTS 转换](https://huggingface.co/MiaoMint/MeloTTS-ONNX/tree/7a50512ba14a067701943e18b6636a6a18e7c69a/onnx_exports/ja)

#### Kokoro 日语试听评估

一项离线 Linux 探测使用 `jf_alpha` 与 `jm_kumo` 音色向量运行了固定版本的 Apache 协议 Kokoro v1.0 uint8 ONNX 导出模型。Misaki 0.9.4 提供了日语前端，其 Open JTalk 变体为固定学习文本生成音素并配合模型的标准 IPA 词元 ID。探测保留了 24 kHz 单声道 PCM、原始输入、音素序列、资产哈希以及识别器原始输出。四线程运行下，Python 测试装置、模型与音素转换器的最大常驻内存为 445,220 KiB RSS。测试中的富士山例句即路线图中记录的文本。[固定版本导出模型](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/tree/1939ad2a8e416c0acfeecc08a694d14ef25f2231) · [发布者音色列表](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md) · [Misaki 前端](https://github.com/hexgrad/misaki)

日语 ReazonSpeech 识别器结合 Open JTalk 成功识别出 `jf_alpha` 八条选定样本中的全部八条。测试集包括《我是猫》开篇句的汉字写法与固定假名写法、其紧随的下一句、两句问候语、一句点咖啡请求、单词 `猫` 以及富士山例句。将主题助词从 `/wa/` 替换为 `/ha/` 的对照测试改变了音频波形以及识别器识别出的助词。在男声音色与 Cutlet 前端上日语识别结果较弱，后者改写了固定假名开篇句并将山名读作 `Fujiyama`。Whisper tiny 同样漏掉了开篇句和点咖啡请求，并在多段录音中遗漏或改动了“富士”，而其标准 Open JTalk 对照样本也出现了部分相同分歧。[日语识别模型](https://k2-fsa.github.io/sherpa/onnx/pretrained_models/offline-transducer/zipformer-transducer-models.html) · [固定版本解码器资产](https://huggingface.co/DeL-TaiseiOzaki/sherpa-onnx-zipformer-ja-reazonspeech-2024-08-01/tree/13b45961a89ff3633ea9028d7701054268921d50)

脚本、音频片段与机器可读结果位于 `app/.artifacts/kokoro-japanese-20261210/`。当前托管的 Sherpa 归档契约运行的是 VITS 语音与独立前端，此次试听尚未形成可安装的发布包。独立试听评估、切实可行的模型打包方案以及所有设备端实测指标仍有待完成。

### 韩语 Mimic 3 神经语音

固定版本的 Linux Sherpa-ONNX v1.12.20 命令在仅启用回环网络接口的环境下运行了官方转换的 `ko_KO/kss_low`。当生成噪声尺度设为零时，精简后的 eSpeak 负载在问候语、含数字的韩语文本以及嵌入拉丁字母标识符的韩语文本上，均复现了与完整下载包一致的 22.05 kHz 单声道 PCM 输出。其中 `ko_dict` 文件是生成韩语音素的必需文件，而 `en_dict` 则复现了拉丁字母读音。[发布者模型下载](https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-mimic3-ko_KO-kss_low.tar.bz2) · 归档构建配方（`typologue-app: README.md#korean-mimic-3`）

搭配入门包修订版 29 的两个原生 Linux 构建均通过系统选择器打开了韩语归档，在安装过程中验证了一段朗读样本，并记录到 63,698,291 字节的已安装占用大小。源归档文件予以保留。重新打开应用后，所选语音显示为正在运行，且“资源”页面报告的实测大小相同。已安装镜像包含模型文件、词表、校验和以及 eSpeak 数据文件。

Linux 引擎与两个原生前端使用已安装版本的 eSpeak 数据合成了资源页试听、精读中的 `저는 오늘 한국어를 공부해요.` 以及当前单词 `저는`。每一项均返回了彼此不同的 22.05 kHz 16 位单声道波形；WebKitGTK 播放也在两个前端上完整推进了每段音频。在取消选中该语音后，引擎仍保留运行中版本的租约，并在重启与移除后回收了其存储空间，同时已归档的源文件与打字断点均完好保留。全部请求均在仅启用回环网络接口下完成。

四项 Rust 神经语音测试全部通过。新增的归档回归测试会拒绝不完整的 eSpeak 负载、混用词典与 eSpeak 的负载，以及标注为其他语言的韩语 eSpeak 归档。安装完成后，修改任何受校验的数据文件都会阻止该版本加载。先前的词典类归档测试也已通过。

预备好的 UTF-8 Windows 版 Sherpa-ONNX v1.12.20 命令也在 Wine 10 下使用包含 Unicode 字符的可执行文件、模型、eSpeak 数据与 WAV 输出路径成功合成了韩语问候语。其确定性的韩英混排样本包含 66,754 帧 22.05 kHz 单声道 PCM，并与 Linux 版 PCM 逐字节完全一致。原生 Windows 选择器与播放应用属于独立的验收检查项。Windows 运行时准备（`typologue-app: README.md#desktop-offline-neural-speech`）

| Linux 视图 | Web | Flutter |
| --- | --- | --- |
| 韩语语音归档 | [宽屏](web-korean-neural-voice-archive-wide.png)与[竖屏](web-korean-neural-voice-archive-portrait.png) | [宽屏](flutter-korean-neural-voice-archive-wide.png)与[竖屏](flutter-korean-neural-voice-archive-portrait.png) |
| 运行中的韩语语音 | [宽屏](web-korean-neural-voice-details-wide.png)与[竖屏](web-korean-neural-voice-details-portrait.png) | [宽屏](flutter-korean-neural-voice-details-wide.png)与[竖屏](flutter-korean-neural-voice-details-portrait.png) |
| 韩语精读朗读 | [宽屏](web-korean-neural-voice-study-wide.png)与[竖屏](web-korean-neural-voice-study-portrait.png) | [宽屏](flutter-korean-neural-voice-study-wide.png)与[竖屏](flutter-korean-neural-voice-study-portrait.png) |

## 托管推理组件

两个 Linux 桌面前端均打开原生文件选择器并校验了自行构建的 Qwen2.5 1.5B 推理组件。模型详情展示了其实测的推理程序、权重及支持文件占用。Web 端还导入了 Qwen3 4B 更新包，保留了原始归档，在重新打开后将翻译切换至所选模型，并在切换与移除期间保持了未打完的输入断点。Flutter 端测试了取消审核、安装后仅将测试归档副本移至回收站，以及从应用内重启以启用并在随后停用该版本。两者均确认在取消卸载之后，非活动版本仍可被移除。

引擎回归测试覆盖了损坏归档、预览后文件变更、并发导入、无效启动标记以及由活跃推理进程继承的模型租约。独立启用的真实归档测试导入了 Qwen2.5 1.5B 推理组件，并在受限语法约束下运行了一次本地补全。测试命令（`typologue-app: README.md#linux-local-inference-companion`）

本节的 Flutter 截图采用 1320 × 960 像素与 450 × 830 像素尺寸。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 校验导入 | [宽屏](web-model-review-wide.png)与[竖屏](web-model-review-portrait.png) | [宽屏](flutter-model-import-wide.png)与[竖屏](flutter-model-import-portrait.png) |
| 模型详情 | [设为下次启动使用，宽屏](web-model-next-launch-wide.png)与[竖屏](web-model-next-launch-portrait.png) | [运行中，宽屏](flutter-model-active-wide.png)与[竖屏](flutter-model-active-portrait.png) |
| 确认卸载 | [宽屏](web-model-remove-wide.png)与[竖屏](web-model-remove-portrait.png) | [宽屏](flutter-model-uninstall-wide.png)与[竖屏](flutter-model-uninstall-portrait.png) |

### Windows 与 macOS 推理组件宿主环境

Wine 10 下的 Windows x86-64 引擎导入了一个 507,955,200 字节的 TAR 包，内含固定版本的原生 llama.cpp 推理程序与 Qwen2.5-0.5B Q4_K_M 权重。Unicode 路径档案保留了原始归档，并报告了 507,938,935 字节的已安装大小（其中推理程序占 16,523,422 字节）。新启动的进程打开所选版本并调用其推理程序生成了文本。取消选择该模型时界面提示需要重启，引擎则在版本运行期间阻止了卸载操作；下一次启动进程后成功将其移除并回收了负载空间。预览校验拒绝了 ARM64 推理程序、macOS 声明文件以及被截断的推理程序。可移植托管推理组件测试也在 Wine 下使用真实归档通过，并生成了受语法约束的响应 `ready`。原生 Windows 资源选择器与重启按钮仍需在真实 Windows 桌面环境下测试。构建与导入说明（`typologue-app: README.md#windows-and-macos-local-inference-companions`）

Apple Silicon macOS Tauri 壳层与守护进程已针对 macOS 11.3 SDK 完成交叉链接。固定版本的 ARM64 llama.cpp 推理程序也已完成交叉链接，并与真实的 Qwen2.5-0.5B 权重打包。校验逻辑接受了打包好的 Mach-O 推理程序，并拒绝了 Intel macOS 与 ARM64 Windows 格式的文件。可移植回归测试同样使用受限大小的归档成员覆盖了两种 Windows 架构与两种 macOS 架构。macOS 文件选择器、已安装模型的启动与移除仍需在 macOS 运行时环境中验证。

## 语言专属显示与输入

两个 Linux 前端均加载了扁平结构草稿偏好设置，并迁移了日语读音、输入方式控件以及英语音标开关。原生检查在已保存的严格输入方案下保留了一个未打完的日语单词，修改了英语设置，并在同一光标位置重新打开了该日语练习尝试。随后它在 VOA 课文《Welcome!》的同一打字断点处隐藏并恢复了 `meet` 的 Skywind ECDICT 音标。可移植备份回归测试同时验证了旧版负载以及包含附加档案字段的往返恢复。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 英语单词卡 | [隐藏音标](web-english-ipa-hidden-wide.png)与[显示音标](web-english-ipa-restored-wide.png) | [隐藏音标](flutter-english-ipa-hidden-wide.png)与[显示音标](flutter-english-ipa-restored-wide.png) |

### 离线音标字形

在禁用外部 DNS 解析的环境下，两个已编译前端均加载了随包分发的字体，并在常规精读与专注模式查词中渲染了《白鲸》里 `call` 的 ECDICT 音标。Chromium 报告 Web 端字形确实来自打包字体。Flutter 端截图也展示了此前缺失的倒转 alpha 字形。学习者在输入 `ca` 后于“设置”中关闭音标显示，并在恢复同一会话与输入方案后继续输入了 `l`。该字体字符映射表覆盖了固定版 ECDICT 源文件中所检拉丁、希腊与西里尔区块内的全部 86 个可打印音标及标点码位。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 常规精读 | [宽屏](web-offline-ipa-study-wide.png)与[竖屏](web-offline-ipa-study-portrait.png) | [宽屏](flutter-offline-ipa-study-wide.png)与[竖屏](flutter-offline-ipa-study-portrait.png) |
| 专注模式查词 | [宽屏](web-offline-ipa-focus-wide.png)与[竖屏](web-offline-ipa-focus-portrait.png) | [宽屏](flutter-offline-ipa-focus-wide.png)与[竖屏](flutter-offline-ipa-focus-portrait.png) |

### 导入日语文本的形态学分词

基于 `018cc70` 的两个 Linux x86-64 桌面软件包内置了入门包修订版 10。应用在仅启用回环网络接口的条件下粘贴并导入了漱石《我是猫》的前三句。精读界面将 生れ 标注为读音 うまれ，并将 は 标注为 `ha (wa)`。两个前端都在输入到 猫 的部分按键 `n` 时，于 1320 像素切换至 450 像素宽度后保持了该状态，并在重启后继续输入了 `eko`。存储的分词配置标识为 `local-typing-ipadic-6.2.0-v1`。[出版方原文](https://www.aozora.gr.jp/cards/000148/card789.html) · [Lindera 发布页](https://github.com/lindera/lindera/releases/tag/v6.2.0)

引擎测试安装了编译后的入门包归档以及包含相同经校验 IPADIC 资产的交换包归档。测试验证了切换语言包会保留旧版未完成断点，新接受的输入在加载旧版语言包后仍保持稳定，且备份校验器能够接受新的分词结果。固定负载校验拒绝了被修改的词典元数据，即使该文件与语言包清单中新计算的校验和一致。该词典在较早期的文本中仍存在读音歧义；两个受测分词器版本均误读了《我是猫》后文中的惯用词 大人気ない。打包与测试命令（`typologue-resources: README.md#prepare-the-packs`）

| 界面 | Web | Flutter |
| --- | --- | --- |
| 练习中的导入课文 | [宽屏](web-ipadic-study-wide.png)与[竖屏](web-ipadic-study-portrait.png) | [宽屏](flutter-ipadic-study-wide.png)与[竖屏](flutter-ipadic-study-portrait.png) |
| 重启后继续练习 | [竖屏](web-ipadic-resume-portrait.png) | [竖屏](flutter-ipadic-resume-portrait.png) |

### 新导入日语文本中的外来词假名

Linux `--katakana-compounds` 检查使用入门包修订版 28 在 Web 与 Flutter 中打开了一篇新导入的日语文章。两者在竖屏与宽屏下均展示了 ファイル 中 `fairu` 的部分按键 `f`，并在重启后重新打开相同的分词结果、输入方案、会话与部分按键。继续输入完该段后，应用正确接受了 スタッフ 中的促音双写辅音以及 パーティー 中的拗音复合音节，随后以零错误打开了回顾界面。

本地阅读器回归测试验证了保留原始文本跨度的完整音拍、由振假名承载的词读音、针对 ティ 的严格 `ti` 路径与宽容 `thi` 路径，以及跨重开保留的部分按键 `th`。一项升级检查使用旧版打包好的 Web 应用在 ファイル 处保存了 `fux`；更新后的应用重新打开同一配置档案并完成了原先存储的 `fuxairu` 方案，而同一档案中另行新导入的文章则使用了 `fairu`。[输入规则](../../design/architecture/domain-schema.md#32-reading-alignment-and-japanese-input)

| 前端 | 宽屏 | 竖屏 |
| --- | --- | --- |
| Web | [复合假名输入](web-katakana-compounds-wide.png) | [复合假名输入](web-katakana-compounds-portrait.png) |
| Flutter | [复合假名输入](flutter-katakana-compounds-wide.png) | [复合假名输入](flutter-katakana-compounds-portrait.png) |

### 日语词典原形与活用变形

基于 `ee9ca64` 的两个 Linux x86-64 桌面软件包内置了入门包修订版 10，并在仅启用回环网络接口的条件下运行。在练习漱石《我是猫》时，选择 生れた 中的 生れ 会打开动词 生れる 及其读音 うまれる。单词详情列出了文章中的活用形与词典原形两处出现位置，且两处共用同一个收藏状态。选择第一处出现位置时，原文句子中的 生れ 会高亮显示；返回练习则保留打字断点，并接受原本的 `umare` 按键序列。[出版方原文](https://www.aozora.gr.jp/cards/000148/card789.html)

真实语言包引擎回归测试将 来て 中的 来 解析为词典原形 来る（读音 くる）。测试还验证了重新打开以早期 IPADIC 配置保存的版本时，仍能提供词典原形并保留已保存的练习方案与断点。在对 生れ 与 来 进行的 600 次带英语及简体中文参考语言的热查询中，离线 Linux 引擎耗时中位数为 1.08 ms，第 95 百分位数为 1.29 ms，最大值为 1.53 ms。打包与测试命令（`typologue-resources: README.md#prepare-the-packs`）

| 界面 | Web | Flutter |
| --- | --- | --- |
| 练习中的活用词 | [宽屏](web-ipadic-lexical-study-wide.png) | [宽屏](flutter-ipadic-lexical-study-wide.png) |
| 含两处出现位置的单词详情 | [宽屏](web-ipadic-lexical-detail-wide.png)与[竖屏](web-ipadic-lexical-detail-portrait.png) | [宽屏](flutter-ipadic-lexical-detail-wide.png)与[竖屏](flutter-ipadic-lexical-detail-portrait.png) |
| 原句 | [竖屏](web-ipadic-lexical-original-portrait.png) | [竖屏](flutter-ipadic-lexical-original-portrait.png) |

### 词形与固定打字提示

两次 Linux `--word-metadata` 测试均使用了入门包修订版 19。单词 生れる 保留了其词典读音 うまれる 以及 Tomoshi 词性与版本信息，并在导入的《我是猫》开篇中展示了带读音的原文实证词形 生れ。当前的输入法（IME）练习在“单词详情”与“语言要素”中将 生れ 显示为已接受的输入；而从已归档的严格直输练习中打开同一单词时，则显示为 `umare`。从该归档练习中收藏此词后，“收藏”保留了归档时的打字提示，且两份练习断点均完好保留。Rust 测试还校验了方案与锚点标识，并验证了从可移植备份中恢复已保存的提示与笔记。

当前与归档的单词详情视图在两种布局下均将释义置于原文实证词形之前。收藏与笔记按钮宽度相等，间距为 12 px，最小高度为 44 px；按钮行在宽屏下横跨 690 px 的释义栏，在竖屏下则适配可用列宽。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 当前日语输入法练习 | [宽屏](web-word-occurrence-ime-wide.png)与[竖屏](web-word-occurrence-ime-portrait.png) | [宽屏](flutter-word-occurrence-ime-wide.png)与[竖屏](flutter-word-occurrence-ime-portrait.png) |
| 归档的直输练习 | [宽屏](web-word-occurrence-archive-wide.png)与[竖屏](web-word-occurrence-archive-portrait.png) | [宽屏](flutter-word-occurrence-archive-wide.png)与[竖屏](flutter-word-occurrence-archive-portrait.png) |

### 公开版日语与韩语语法

基于 `5e82b00` 的两个 Linux x86-64 软件包在仅启用回环网络接口的条件下搭配入门包修订版 11 运行。常规精读在 やはり誰も来てくれない。 中展示出三项重叠的语法构式。学习者在视口尺寸变化以及往返专注模式后仍能保持未完成输入，完成两段导入节选，并打开语法列表。回顾与详情界面展示了目录版本及词条定位标识，原句视图则高亮显示所选片段。[青空文库原文](https://www.aozora.gr.jp/cards/000148/card789.html)

两个客户端均从韩国基础词典导出数据中识别出了 했습니다 里的格式体过去时，而在同一导入文章中，现在时 있습니다 未命中已发布的过去时规则。交换包归档回归测试还验证了格式体 겠습니다 词条，并确认无效定位标识会保持先前的版本处于选中状态。编译后的归档回归测试验证了已保存打字方案保持不变、内置《我是猫》片段保留其原始输入单元，以及已收藏语法项重新打开时仍带有其原文出处。[韩语导出数据](https://krdict.korean.go.kr/download/downloadPopup) · 打包与测试命令（`typologue-resources: README.md#prepare-the-packs`）

| 界面 | Web | Flutter |
| --- | --- | --- |
| 练习中的日语语法 | [宽屏](web-published-grammar-study-wide.png)与[竖屏](web-published-grammar-study-portrait.png) | [宽屏](flutter-published-grammar-study-wide.png)与[竖屏](flutter-published-grammar-study-portrait.png) |
| 日语语法回顾 | [宽屏](web-published-grammar-review-wide.png)与[竖屏](web-published-grammar-review-portrait.png) | [宽屏](flutter-published-grammar-review-wide.png)与[竖屏](flutter-published-grammar-review-portrait.png) |
| 日语原句片段 | [竖屏](web-published-grammar-source-portrait.png) | [竖屏](flutter-published-grammar-source-portrait.png) |
| 韩语语法详情 | [竖屏](web-published-grammar-korean-detail-portrait.png) | [竖屏](flutter-published-grammar-korean-detail-portrait.png) |

### 课程等级与考试级别

基于 `b4223ea` 的两个 Linux x86-64 软件包在仅启用回环网络接口的条件下使用了入门包修订版 12。在导入的《我是猫》节选中，“基础”分级标签归属于 猫 的动物词义，而表示乐器的同形异义词则保留各自释义。原有的内置课程也在显式关联的编撰释义上显示了“基础”分级。单词回顾将“语境阅读”等级与动词筛选组合，检索出了 生れる；将同一等级与名词组合时，则返回空列表且两个筛选控件仍可操作。语法回顾将“语境阅读”与第三句组合，显示出 〜てくれる 与 〜ない／〜ぬ。详情视图展示了课程版本与词条定位标识。[青空文库原文](https://www.aozora.gr.jp/cards/000148/card789.html) · 打包与测试命令（`typologue-resources: README.md#prepare-the-packs`）

在内置的韩语对话中，课程的“基础”级别与《韩国语基础词典》的“初级”分级同时应用于 도서관。交换包归档回归测试确认，两个使用相同级别 ID 的测试考试来源保留了各自的版本与状态，且重复目标会在选中前失败。两个打包客户端还使用合成测试目录，在带有这两个状态的考试级别筛选器上进行了验证。编译后的入门包与扩展包均通过了精确词义与已保存来源检查，包括使用早期语言包重新打开已保存的语法条目。在对所测日语和韩语词条进行的 900 次仅限回环网络的热查询中，修订版 12 守护进程返回的中位数耗时为 0.79 ms，第 95 百分位数为 1.14 ms，最大值为 1.30 ms。[《韩国语基础词典》导出数据](https://krdict.korean.go.kr/download/downloadPopup)

| 界面 | Web | Flutter |
| --- | --- | --- |
| 按级别与词性筛选的日语单词回顾 | [宽屏](web-curriculum-word-review-wide.png)与[竖屏](web-curriculum-word-review-portrait.png) | [宽屏](flutter-curriculum-word-review-wide.png)与[竖屏](flutter-curriculum-word-review-portrait.png) |
| 按级别与句子筛选的语法回顾 | [宽屏](web-curriculum-grammar-review-wide.png)与[竖屏](web-curriculum-grammar-review-portrait.png) | [宽屏](flutter-curriculum-grammar-review-wide.png)与[竖屏](flutter-curriculum-grammar-review-portrait.png) |
| 日语单词详情 | [竖屏](web-curriculum-word-detail-portrait.png) | [竖屏](flutter-curriculum-word-detail-portrait.png) |
| 韩语单词详情 | [竖屏](web-curriculum-korean-detail-portrait.png) | [竖屏](flutter-curriculum-korean-detail-portrait.png) |

#### 公开版 JLPT 词汇分级估算

搭配语言包修订版 22，Linux `--element-filters` 检查在内置《我是猫》课程中选择了“估算 JLPT N5”与名词分组，匹配结果包括 名前 与 猫。详情面板保留了独立的 Typologue 课程归属，并展示 OpenJLPT 版本及 CSV 行号。引擎回归测试检查了 猫 通过两种词典参考语言及其关联编撰释义均获得相同的考试分级归属。[OpenJLPT 词汇数据源](https://github.com/evanclan/OpenJLPT/blob/0d1d3410bec90bd4098a7c72de820543cb4f707c/README.md)

两种规模的语言包均覆盖全部五个级别。每条存储的映射均与固定版本 CSV 及已索引 JMdict 词形进行了比对。入门包包含 3,326 条归属记录，扩展包包含 8,123 条。Rust 测试验证了附着在 私 的 あたし 与 わたくし 两种读音上的不同 OpenJLPT 级别，并在重启后验证了已收藏单词上的筛选功能。两次语言包构建均在比对各自课程数据后复用了既有朗读录音。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 带有 OpenJLPT 级别的日语名词 | [宽屏](web-jlpt-n5-elements-wide.png)与[竖屏](web-jlpt-n5-elements-portrait.png) | [宽屏](flutter-jlpt-n5-elements-wide.png)与[竖屏](flutter-jlpt-n5-elements-portrait.png) |

### 已索引语法表达

基于 `8cb1812` 的两个 Linux x86-64 软件包在仅启用回环网络接口的条件下搭配入门包修订版 13 运行。精读与语法回顾在导入的《我是猫》节选中匹配到了 もし 与 に違いない。原句视图高亮显示了所选表达，返回精读后仍保留未完成输入，随后学习者使用已保存的输入单元完成了整段练习。回顾界面显示了原始目录版本与定位标识。[青空文库原文](https://www.aozora.gr.jp/cards/000148/card789.html)

在导入的《韩国语基础词典》例句中，两个客户端均匹配到了 할 수 없다 与 예방할 수 있습니다。原文定位包含前面的动词，并保留了原始拼写与空格。两个客户端均通过两套式（Dubeolsik）击键（包括使用 Shift 输入紧音辅音）完成了该片段。只读语境卡片暴露了与基础卡片相同的依据与原文单元。编译后的入门包与扩展包归档回归测试还验证了 もしや 不会误匹配 もし、在目录引入前已保存的文章仍保留其打字方案与光标，且已收藏语法项能够解析到其精确原句。交换包回归测试拒绝了同一词条内包含重复别名的归档，阻止其被选为新版本。[《韩国语基础词典》导出数据](https://krdict.korean.go.kr/download/downloadPopup) · 打包与测试命令（`typologue-resources: README.md#prepare-the-packs`）

在仅限回环网络的守护进程测试中，本地 Qwen3 4B 推理组件在 44.31 秒内为 もし 生成了一条简体中文语境说明。该说明保留了目录依据与单元跨度，且在守护进程重启后通过只读请求仍可取回。在同一宿主机上，Qwen2.5 1.5B 对同一原句的处理触及 60 秒上限，但失败请求依然返回了带来源依据的基础解释与锚点。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 练习中的日语表达 | [宽屏](web-grammar-alias-ja-study-wide.png) | [宽屏](flutter-grammar-alias-ja-study-wide.png) |
| 日语原句 | [竖屏](web-grammar-alias-ja-source-portrait.png) | [竖屏](flutter-grammar-alias-ja-source-portrait.png) |
| 韩语语法回顾 | [竖屏](web-grammar-alias-ko-review-portrait.png) | [竖屏](flutter-grammar-alias-ko-review-portrait.png) |
| 韩语原句 | [竖屏](web-grammar-alias-ko-source-portrait.png) | [竖屏](flutter-grammar-alias-ko-source-portrait.png) |

### 韩语补助构式

修订版 31 入门包与扩展包通过了清单大小与 SHA-256 校验，以及 SQLite 完整性与外键检查。相较于修订版 30，仅变更了韩语表达目录与课程内容；构建过程验证了相同的课程记录，并复用了经过校验和验证的录音。

离线守护进程使用修订版 30 入门包导入了韩语例句，输入了首个单词的一部分，并将既有的能力构式保存至“收藏”。使用修订版 31 重新打开同一配置档案后，输入方案、未完成断点及已收藏的能力卡片均完好保留，同时该片段还新获得了四项构式，包括相互重叠的 `인정하고 싶지` 与 `싶지 않았다`。两种语言包规模上的回归测试均检查了全部四处原文跨度与课程分级归属，确保能产性构式不出现在固定表达筛选器中，并在保存至“收藏”后能够以各自精确的出现位置打开两项否定对照。韩语目录与来源（`typologue-resources: language-packs/definitions/ko/curriculum/korean-expressions.json`）

两个原生 Linux 前端在 1320 × 880 与 430 × 920 像素尺寸下均展示了重叠匹配项。“语言要素”以简体中文展示了两项否定用法对照，每一项对照均可打开各自说明并高亮精确的原文出现位置 `먹지 못했다` 或 `참견하지 마세요`。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 否定用法对照 | [宽屏](web-korean-aux-negation-links-wide.png)与[竖屏](web-korean-aux-negation-links-portrait.png) | [宽屏](flutter-korean-aux-negation-links-wide.png)与[竖屏](flutter-korean-aux-negation-links-portrait.png) |
| 禁止构式原文出现位置 | [宽屏](web-korean-aux-prohibition-source-wide.png)与[竖屏](web-korean-aux-prohibition-source-portrait.png) | [宽屏](flutter-korean-aux-prohibition-source-wide.png)与[竖屏](flutter-korean-aux-prohibition-source-portrait.png) |

## 参考语言优先级

两个 Linux 前端均持久化了相互独立的日语与韩语优先级配置、显式置空选择以及继承全局顺序的状态。选择器会排除当前学习语言，且最多解析出两种参考语言。移除英语后，日语档案中剩余的中文选项自动递补为首选，而其他无关档案中的未分配槽位保持不变；重新添加英语后，既有的覆盖设置依然保留。调整参考语言顺序并在重启后，界面以新顺序展示了同一批缓存概览译文，且摘要与两条译文共仅触发了三次初始提供方调用。

在两个 Linux 前端上，全局列表在宽屏下支持鼠标拖拽，在 450 像素宽度下支持触摸拖拽。暂存的顺序会立即更新继承顺序的优先级；点击“取消”会放弃更改，点击“保存”则在重开后保持更改，同时保留自定义的韩语参考语言组合。上移与下移控件也始终可供键盘与指针操作。

在 Chromium 中，已编译的 Web 与 Flutter 编辑器迁移了早期的母语、附加语言及摘要翻译字段。在编辑器打开期间，第二个客户端修改了共享的反馈偏好设置；旧编辑器提交保存时显示了冲突提示并保留了草稿。第二次保存从全局顺序中移除了中文，并将英语保存为日语的覆盖语言，同时保留了另一客户端对反馈设置的修改。重新加载后，双语选段预览从已保存的配置档案请求了英语译文，而引擎则拒绝了已移除的中文请求。Rust 测试还验证了显式置空覆盖、继承顺序以及可移植恢复后的偏好版本号。

Web 与 Flutter 构建均在学习语言弹窗与参考语言槽位弹窗中显示了当前选项。将“设置”档案切换为英语会显示音标控件，而“练习”仍保持日语；参考语言槽位选择器排除了日语以及另一槽位已选的英语。选择“不使用”并保存后，仅保留英语作为唯一参考语言。“添加参考语言”弹窗同时按显示名称与母语名称匹配韩语，点击“取消”会放弃候选项。在从日语切换至英语再切回日语后，每日学习目标恢复了日语草稿；更改导入或订阅源语言时，各自编辑器中已粘贴的文本、已选文件、URL 与来源名称也均得以保留。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 学习语言选择器 | [宽屏](web-learning-language-wide.png)与[竖屏](web-learning-language-portrait.png) | [宽屏](flutter-learning-language-wide.png)与[竖屏](flutter-learning-language-portrait.png) |
| 参考语言槽位选择器 | [宽屏](web-reference-picker-wide.png)与[竖屏](web-reference-picker-portrait.png) | [宽屏](flutter-reference-picker-wide.png)与[竖屏](flutter-reference-picker-portrait.png) |
| 添加参考语言 | [宽屏](web-add-reference-wide.png)与[竖屏](web-add-reference-portrait.png) | [宽屏](flutter-add-reference-wide.png)与[竖屏](flutter-add-reference-portrait.png) |
| 全局拖拽排序 | [宽屏](web-reference-drag-wide.png)与[竖屏](web-reference-drag-portrait.png) | [宽屏](flutter-reference-drag-wide.png)与[竖屏](flutter-reference-drag-compact.png) |
| 韩语优先级 | [竖屏](web-korean-independent-portrait.png) | [竖屏](flutter-korean-independent-portrait.png) |
| 移除共享语言后的日语档案 | [宽屏](web-shared-removal-japanese.png) | [宽屏](flutter-shared-removal-japanese.png) |
| 参考语言保存冲突 | [宽屏](web-reference-conflict-wide.png)与[竖屏](web-reference-conflict-portrait.png) | [宽屏](flutter-reference-conflict-wide.png)与[竖屏](flutter-reference-conflict-portrait.png) |
## 完整原著作品

| 界面 | Web | Flutter |
| --- | --- | --- |
| 《我是猫》预览 | [宽屏](web-soseki-i-am-a-cat-preview-wide.png)和[竖屏](web-soseki-i-am-a-cat-preview-portrait.png) | [宽屏](flutter-soseki-i-am-a-cat-preview-wide.png)和[竖屏](flutter-soseki-i-am-a-cat-preview-portrait.png) |
| “继续学习”中的《我是猫》 | [宽屏](web-soseki-i-am-a-cat-continue-wide.png)和[竖屏](web-soseki-i-am-a-cat-continue-portrait.png) | [宽屏](flutter-soseki-i-am-a-cat-continue-wide.png)和[竖屏](flutter-soseki-i-am-a-cat-continue-portrait.png) |
| 线框图中的《我是猫》58 字范围 | [宽屏](web-soseki-i-am-a-cat-design-range-wide.png) | [宽屏](flutter-soseki-i-am-a-cat-design-range-wide.png) |
| 《我是猫》内联选择手柄 | [宽屏](web-portion-handles-wide.png)和[竖屏](web-portion-handles-portrait.png) | [宽屏](flutter-portion-handles-wide.png)和[竖屏](flutter-portion-handles-portrait.png) |
| 恢复边界建议 | [宽屏](web-portion-recommendation-wide.png)和[竖屏](web-portion-recommendation-portrait.png) | [宽屏](flutter-portion-recommendation-wide.png)和[竖屏](flutter-portion-recommendation-portrait.png) |
| 《我是猫》双语预览 | [宽屏](web-portion-bilingual-wide.png)和[竖屏](web-portion-bilingual-portrait.png) | [宽屏](flutter-portion-bilingual-wide.png)和[竖屏](flutter-portion-bilingual-portrait.png) |
| 预览参考语言选择器 | [宽屏](web-portion-reference-wide.png)和[竖屏](web-portion-reference-portrait.png) | [宽屏](flutter-portion-reference-wide.png)和[竖屏](flutter-portion-reference-portrait.png) |
| 《我是猫》13 句概览 | [宽屏](web-long-portion-overview-wide.png)和[竖屏入口](web-long-portion-overview-portrait.png) | [宽屏](flutter-long-portion-overview-wide.png)和[竖屏入口](flutter-long-portion-overview-portrait.png) |
| 《猫事务所》预览 | [宽屏](web-miyazawa-the-cat-office-preview-wide.png)和[竖屏](web-miyazawa-the-cat-office-preview-portrait.png) | [宽屏](flutter-miyazawa-the-cat-office-preview-wide.png)和[竖屏](flutter-miyazawa-the-cat-office-preview-portrait.png) |
| 《猫事务所》练习 | [宽屏](web-miyazawa-the-cat-office-study-wide.png) | [宽屏](flutter-miyazawa-the-cat-office-study-wide.png) |
| 《猫事务所》下一片段 | [宽屏](web-miyazawa-the-cat-office-next-wide.png) | [宽屏](flutter-miyazawa-the-cat-office-next-wide.png) |

原生 `--long-works` 运行在每部完整作品的一个片段中输入了一部分内容后暂停。两个前端在竖屏模式下直接从“继续学习”进入“学习”界面，在宽屏模式下从“发现”中已保存的作品进入“学习”界面。两次返回后，原始会话、部分输入以及选段确认顺序均保持不变。完成该选段后，其续练入口被移除，并提供了第一个尚未覆盖的句子。从下一个预览返回时，恢复了先前的完成视图。核心回归测试还在编辑已导入的文章后重新打开数据库，并使用原版本的已保存会话。在 Chromium 中通过环回启动器运行时，两个前端均从“继续学习”以固化的输入计划和部分作答进入了较早版本。

位于 `7254d71` 的两个 Linux 安装包均使用本地 Qwen3 4B 伴随程序为《我是猫》前 13 句生成了概览。模型运行期间，打字提交了一个部分输入的单词。在 1320 和 450 像素宽度下，从段落底部打开概览时，标题显示在顶部。返回后恢复了之前的滚动位置，打字也在同一光标处继续。[调度、限制与依据](../../design/subsystems/local-analysis.md#4-scheduling-and-lifecycle)

[应用草案契约与验证](../../design/architecture/runtime-and-language-packs.md#verification)

### 返回较早的未完成片段

在 Linux Chromium 中，两个已编译前端均在暂停《我是猫》第一句的练习并完成较后片段后，恢复了第一句的练习。“继续学习”同时显示了较早片段与较后的已完成记录。打开续练入口恢复了原始会话、输入计划与部分输入 `wag`。下一个按键推动了该单词的输入。随后在“发现”中打开整部作品也回到了同一未完成会话。引擎回归测试针对历史导入版本在数据库重新打开前后重复了这一流程，检查了显式选择的较早片段可以恢复，并确认“选择下一段”仍预览最早的未读范围。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 较早片段与较后完成记录 | [宽屏](web-earlier-unfinished-continue-wide.png)和[竖屏](web-earlier-unfinished-continue-portrait.png) | [宽屏](flutter-earlier-unfinished-continue-wide.png)和[竖屏](flutter-earlier-unfinished-continue-portrait.png) |
| 恢复后的部分输入 | [宽屏](web-earlier-unfinished-study-wide.png)和[竖屏](web-earlier-unfinished-study-portrait.png) | [宽屏](flutter-earlier-unfinished-study-wide.png)和[竖屏](flutter-earlier-unfinished-study-portrait.png) |

### 在首次按键前继续整篇文章

在 Linux Chromium 中，两个已编译前端分别为同一导入版本在版本 0 保存的整篇文章会话和单句片段显示了独立的续练入口。在编辑创建新版本后，整篇文章入口直接打开“学习”界面并定位到《白鲸》原两句摘录的第一句。其前两个按键更新了带有固化输入计划的原始会话。该片段保留了其检查点。引擎回归测试还验证了没有任何已保存片段的较早整篇文章版本在重新打开数据库后仍保留在练习库中。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 独立的整篇文章与片段续练入口 | [宽屏](web-zero-session-continue-wide.png)和[竖屏](web-zero-session-continue-portrait.png) | [宽屏](flutter-zero-session-continue-wide.png)和[竖屏](flutter-zero-session-continue-portrait.png) |
| 恢复后的整篇文章练习 | [宽屏](web-zero-session-study-wide.png)和[竖屏](web-zero-session-study-portrait.png) | [宽屏](flutter-zero-session-study-wide.png)和[竖屏](flutter-zero-session-study-portrait.png) |

### 确认前刷新片段

Linux Chromium 检查使用了第 19 版入门语言包和共享同一本地配置的两个标签页。编辑器将《我是猫》的开头草案扩展为两句。另一个标签页通过跳过完成了这一完全相同的范围。在两个前端和两种布局下，第一次确认刷新了覆盖进度并保留了两句草案，随后将键盘焦点返回到“开始学习”。已保存的练习记录保持为当前状态。第二次确认从该范围的第一句开始了新一轮练习，并将已完成的尝试归档。竖屏检查保留了双语视图。Web 检查和 Flutter 宽屏检查还测量了同一原句在刷新前后的偏移量。核心回归测试检查了更改起止点会使令牌失效，且被拒绝的请求不会改动作品进度。

在 Chromium 的 1320 和 430 像素宽度下，当一次重新输入将其中一句从跳过改为完整输入、而总经过句数仍保持为 2 时，两个已编译前端也拒绝了先前的预览。双语视图和编辑后的起止点保持不变，键盘焦点返回到“开始学习”。下一次确认打开了这一精确范围。Web 运行将原句行保持在表格内的同一偏移位置，并将完整提示滚入视野。引擎检查在重新打开配置文件后读取合并的整篇文章与片段覆盖进度（包括一段未读间隔和结尾标记），并恢复原有的独立会话。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 刷新后的草案 | [宽屏](web-portion-refresh-wide.png) · [竖屏](web-portion-refresh-portrait.png) | [宽屏](flutter-portion-refresh-wide.png) · [竖屏](flutter-portion-refresh-portrait.png) |
| 刷新后的打字覆盖进度 | [宽屏](web-portion-coverage-refresh-wide.png) · [竖屏](web-portion-coverage-refresh-portrait.png) | [宽屏](flutter-portion-coverage-refresh-wide.png) · [竖屏](flutter-portion-coverage-refresh-portrait.png) |

在 Chromium 中，两个已编译前端为《我是猫》获取了确定性分段建议，并在学习者移动首句时获得了新的建议。另一个客户端通过跳过完成了第一句。随后的边界编辑使较早的建议过期、刷新了覆盖进度，并保留了学习者请求的第三至第九句。在“开始学习”接受带有这些精确起止点的刷新后建议之前，编辑器不会改动任何练习会话。引擎测试还检查了翻页保留建议 ID、无效或过时编辑不会创建会话，以及模型建议可以返回一个独立的已校验建议。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 进度变更后的边界编辑 | [宽屏](web-portion-revise-refresh-wide.png) · [竖屏](web-portion-revise-refresh-portrait.png) | [宽屏](flutter-portion-revise-refresh-wide.png) · [竖屏](flutter-portion-revise-refresh-portrait.png) |

### 应用延迟到达的边界建议

Chromium 暂存了来自确定性本地提供方的就绪建议，直到另一个客户端完成《我是猫》的第一句。两个已编译前端随后通过实时引擎重新应用该建议。引擎拒绝了过期建议，保留了可见的起止点并刷新了覆盖进度。随后，“恢复建议”使用了新的进度，从第二句开始构建草案。另一次运行在就绪回复到达前移动了起点手柄。延迟到达的回复保留了已编辑的范围，而“恢复建议”按请求应用了仍然有效的建议。两个流程均在 1320 和 430 像素下进行了检查，且均未在编辑器中启动练习会话。

原生 `--boundary` 运行也暂存了引擎的已校验范围回复。按下并释放起点手柄而不移动时，在回复到达后仍保留了显示的起止点。“恢复建议”随后应用了已校验的范围。两个客户端均在 1320 和 430 像素下通过测试。Web 客户端在自动应用建议时还保留了焦点以及学习者尚未提交的目标值。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 延迟建议到达后刷新的覆盖进度 | [宽屏](web-portion-stale-recommendation-wide.png)和[竖屏](web-portion-stale-recommendation-portrait.png) | [宽屏](flutter-portion-stale-recommendation-wide.png)和[竖屏](flutter-portion-stale-recommendation-portrait.png) |

### 内置作品版本

第 17 版语言包编译器逐字节复现了初始版本。修订后的作品保留了原文、句界、章节边界以及作者注音。编译器恢复了《我是猫》中此前被跳过的 182 个汉字以及《猫事务所》中 1 个汉字的打字输入。在后者中，包含 込 的旧单元没有按键，而当前单元 し込ん 在保留 射（さ）的同时使用 `shikonn`。语料来源（`typologue-resources: language-packs/definitions/ja/corpus/README.md`）

原生 `--bundled-work-revisions` 运行从“发现”打开了当前的《猫事务所》预览，随后在“我的练习”中显示了较早版本。从竖屏列表进入时，它恢复了完全一致的较早会话、计划与部分输入单词，并接受了下一个按键。当前版本同一句的新片段接受了修复后的拼写。Rust 备份回归测试在升级语言包前打开第一版本的片段，并将两个特定于版本的计划恢复到全新配置文件中。

两个客户端在竖屏和宽屏下均从较早的单句片段打开了原句。测试暂存了上下文回复，直到初始高亮句子可见并获得焦点。释放回复后，系统带入了该版本的相邻句子并使聚焦句子保持可见。返回后恢复了“学习”操作并保留了部分输入。备份回归测试还检查了在恢复前后打开已保存原句时是否具有相同的邻句和精确的词跨度。

| 较早版本 | Web | Flutter |
| --- | --- | --- |
| 继续学习 | [竖屏](web-bundled-work-revision-portrait.png)、[宽屏](web-bundled-work-revision-wide.png) | [竖屏](flutter-bundled-work-revision-portrait.png)、[宽屏](flutter-bundled-work-revision-wide.png) |
| 片段之外带有上下文的原句 | [竖屏](web-bundled-portion-source-portrait.png)、[宽屏](web-bundled-portion-source-wide.png) | [竖屏](flutter-bundled-portion-source-portrait.png)、[宽屏](flutter-bundled-portion-source-wide.png) |

#### 完整作品中的已审校读音

第 28 版构建将作品第 1 版和第 2 版与上一发行版进行了比对，验证了记录完全一致。作品第 3 版保留了每个句子的原文与排版，并为《我是猫》中剩余的 80 个汉字与叠字符号以及《猫事务所》中剩余的 1 个叠字符号补全了按键。引擎在升级前打开了第 2 版片段，升级后恢复了其已保存的计划与部分输入单词，并以零错误完成了对应的第 3 版句子。测试使用了 上（うえ）和 応々（おうおう）。已审校读音与依据（`typologue-resources: README.md#reviewed-aozora-work-readings`）

两个原生 Linux 客户端均从“发现”预览了当前作品版本，并从“我的练习”恢复了较早片段。`--bundled-work-revisions` 检查恢复了《我是猫》的第 3 版句子，输入 `u`，并在调整窗口大小期间保持假名和剩余的 `e` 可见。输入 `e` 后光标无误地前进到了 今（いま）。扩展语言包携带了相同的作品载荷，且两个修订读音均通过 Linux 守护进程加载。测试归档在验证短课文完全一致后复用了第 27 版经校验和验证的录音。

| 当前读音 | Web | Flutter |
| --- | --- | --- |
| 输入 `u` 后的 上 | [竖屏](web-reviewed-work-reading-portrait.png)、[宽屏](web-reviewed-work-reading-wide.png) | [竖屏](flutter-reviewed-work-reading-portrait.png)、[宽屏](flutter-reviewed-work-reading-wide.png) |

### 后台段落分析

`--passage-analysis` 原生运行在《我是猫》的五句片段上使用了确定性本地提供方。两个客户端均在超出即时前瞻范围后准备了译文和语境分析结果。离开页面时扫描停止，同时正在处理的结果完成提交。恢复后保留了部分输入的文字，并准备了直至已确认边界为止的其余句子。在“回顾”中直接打开一个独立的已完成摘录时，系统为选定的参考语言补齐了缺失结果，并保留了已保存的完成检查点。引擎回归测试还验证了前台优先级、重启后缓存复用，以及清除文章缓存后的自动抑制。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 恢复“学习”并展示已准备好的语法 | [宽屏](web-passage-analysis-wide.png) | [宽屏](flutter-passage-analysis-wide.png) |
| 带后台结果的已完成语法回顾 | [竖屏](web-passage-analysis-review-portrait.png) | [竖屏](flutter-passage-analysis-review-portrait.png) |

### 选段连续滚动

原生 `--portion-scroll` 测试在两个前端中双向跨过重叠的原句窗口移动。它在测量可见原句时暂存每条回复，然后验证同一句子与其先前偏移量的差值保持在 3 个 CSS 像素以内。已确认的草案范围与现有练习记录保持不变。竖屏双语滚动将每批请求控制在 8 个可见原句以内。即使随后才收到原句响应，返回操作依然回到了“我的练习”。

在 1320 和 430 像素宽度下，两个原生客户端在反复向前和向后翻页过程中均保持了键盘焦点。到达开头窗口时，焦点移动到“往后浏览”。在学习者跳转到第二章之前，第二个客户端完成了第一句。原句表在第二章的第一句处打开。第一次确认使用了原草案 ID，刷新了进度，并将焦点返回到“开始学习”。下一次确认使用了刷新后的草案，并以原有起止点打开了“学习”界面。

在两种布局下，滚动回复被暂存期间通过键盘返回，均精准回到了“我的练习”中对应的作品条目。“发现”页面则从宽屏预览和竖屏卡片分别打开了同一作品。通过键盘进入时焦点落在“返回”上，离开后恢复了来源控件且未创建会话。在 Web 端，测试还在打开编辑器前滚动了宽屏“发现”预览，并验证了返回后的精确偏移量和所选作品。

| 前端 | 宽屏 | 竖屏 |
| --- | --- | --- |
| Web | [原文](web-portion-scroll-wide.png) | [双语预览](web-portion-scroll-portrait.png) |
| Flutter | [原文](flutter-portion-scroll-wide.png) | [双语预览](flutter-portion-scroll-portrait.png) |

### 选段预览中的翻译请求

在 Chromium 中，两个已编译前端均通过本地守护进程请求了《我是猫》精确解析结果的译文。一条被暂存的中文响应在学习者切换到英文后到达，而预览显示了英文结果。请求优先处理选区内的可见行。浏览到下一个原句窗口时最多请求 8 个可见行，并保留了草案范围。切换到单语视图会释放翻译视图。引擎回归测试使用包含共享句子的两个视图，验证替换或释放其中一个视图会重置其事件游标、取消其独占排队任务，同时仍将共享结果投递给另一个视图。

| 前端 | 宽屏 | 竖屏 |
| --- | --- | --- |
| Web | [英文预览](web-portion-translation-view-wide.png) | [英文预览](web-portion-translation-view-portrait.png) |
| Flutter | [英文预览](flutter-portion-translation-view-wide.png) | [英文预览](flutter-portion-translation-view-portrait.png) |

### 从选段预览配置参考语言与翻译资源

原生 `--portion-setup` 测试在未启用参考语言的情况下打开《我是猫》，将范围延长了一句，并滚动了原文。键盘操作打开了“参考语言”且焦点落在“返回”上。保存中文后返回到已延长的范围，并将焦点移至双语选项。第一个可见原句的位置变化保持在 3 个 CSS 像素以内。

测试随后模拟了译文不可用的情况并打开本地“资源”页面。返回后回到了同一范围和原句位置，预览重新请求了译文，且每批最多包含 8 个句子索引。该配置测试未创建任何练习记录。独立的 `--bilingual` 测试则使用确定性本地提供方测试了可用译文。

| 前端 | 参考语言设置入口 | 翻译资源入口 |
| --- | --- | --- |
| Web | [宽屏](web-portion-reference-setup-wide.png) · [竖屏](web-portion-reference-setup-portrait.png) | [宽屏](web-portion-translation-setup-wide.png) · [竖屏](web-portion-translation-setup-portrait.png) |
| Flutter | [宽屏](flutter-portion-reference-setup-wide.png) · [竖屏](flutter-portion-reference-setup-portrait.png) | [宽屏](flutter-portion-translation-setup-wide.png) · [竖屏](flutter-portion-translation-setup-portrait.png) |

### 选段语言控件

在已编译的 Web 与 Flutter Chromium 客户端中，“单语”和“双语”共用同一控件组。在 1320 像素宽度下它位于作品标题旁，在 430 和 320 像素宽度下位于标题下方。两种模式均具备至少 44 像素的点击目标。独立的参考语言选择器在可键盘聚焦的控件上具有本地化名称，并显示已选语言和 Material 展开箭头。

真实的 r33 守护进程和确定性翻译测试固件渲染了《我是猫》开头几行对齐的中文和英文译文。在两种布局和两个客户端中，键盘激活均将焦点保留在所选模式上，打开参考语言选择器后按 Escape 关闭，并返回到仅看日语原文的阅读模式。桥接跟踪记录了中文和英文各自独立的活动视图及其释放过程。截图与运行脚本保存在 `app/.artifacts/portion-language-modes-r33-20261209/`。

### 选段重规划期间的键盘焦点

Web 端的规划偏好设置现已改用共享开关，并在异步预览后恢复焦点。Chromium 在已编译客户端中暂存了真实的 r33 `previewStudyPortion` 回复。在 1320 × 880 和 430 × 820 分辨率下，按空格键为《我是猫》的 240 字草案选中“略多”规则，并将范围从 9 句扩展至 10 句。再次按空格键恢复为 9 句，且焦点仍保留在同一开关上。较早的 Web 构建在每次渲染时都会丢失焦点。当测试在下一个真实结果被暂存期间主动将焦点移至“返回”时，释放结果后焦点仍保持在“返回”上。截图与验证证据保存在 `app/.artifacts/portion-planning-focus-r33-20261209/`。

原生 WebKitGTK 在 RC7 安装包中复现了上述两次丢焦点操作，随后在基于 `f4e85589f220b2fd4e209d76df877343e885f9c8` 的独立干净 Debian 构建中通过了这两项测试。第三个被暂存的结果保留了用户主动按 Tab 移至“返回”的焦点。两种宽度均确认了精确的原文范围，且预览未创建练习会话。该诊断安装包的 SHA-256 为 `f50c95aae1f7fa152676a73d1134772fb52f93a0e43db668fcb428c8c3337635`。归档文件、脚本与证据保存在 `app/.artifacts/native-portion-discover-r33-20261209/`。

### 启用资源后返回双语选段

原生 `--portion-activation` 回归测试通过文件选择器安装了一个托管翻译测试固件。宽屏运行从导入结果页启用该资源。竖屏运行则从已完成片段打开下一范围，并从已安装版本详情页启用第二个翻译方向。测试在 WebDriver 关闭并使用同一配置文件重启应用前观测到启用命令。它检查引擎是否打开了所选版本，以及其确定性运行器是否返回了新近可用的译文。

两个前端在较后的原句窗口中重新打开已编辑的范围，并保留参考语言，同时使可见原句位置保持在 3 个 CSS 像素以内。从重新打开的竖屏预览返回时，恢复了原先的完成页面及完全一致的已保存检查点。预览未创建练习记录。在一次性返回路径被消耗后，随后的启动会打开“我的练习”。

| 前端 | 宽屏 | 竖屏 |
| --- | --- | --- |
| Web | [恢复后的中文预览](web-portion-translation-restored-wide.png) | [恢复后的英文预览](web-portion-translation-restored-portrait.png) |
| Flutter | [恢复后的中文预览](flutter-portion-translation-restored-wide.png) | [恢复后的英文预览](flutter-portion-translation-restored-portrait.png) |

### 完整输入与经过的句子

原生 `--portion-coverage` 测试在两种布局下恢复了《我是猫》的第一句。它输入了第一个单元，用键盘跳过 `は`，并完成了其余单元。完成页摘录和课文回顾均标记了该精确单元，同时原句保持完整。下一个草案从第 2 句开始，且在两种预览模式下均报告 1 句已学习、0 句完整输入。启动新一轮替代练习后，已归档回顾保留了第一轮的标记，两个检查点也各自保持独立身份。

同一测试随后完成了第 3 句，并使第 5 句处于未完成状态。常规作品入口仍定位到第 5 句。从原完成页通过键盘打开 `选择下一段` 时仅选中了第 2 句，且焦点落在“返回”上。通过键盘返回后，恢复了完成按钮及其 2 像素以内的位置。两种布局均保留了已保存的会话与检查点。Rust 原型回归测试还使用两部内置长篇作品，检查了两种目标放置偏好以及跨越已覆盖句子的显式选择。

原生运行通过键盘从完成面板以及“我的练习”中第一句的已完成片段行分别进入了课文回顾。在这两种情况下，返回操作均回到了对应的“查看回顾”按钮。当第 1 句和第 3 句同时列出时，测试在打开第 1 句前先滚动了列表，并验证了返回后在两种布局下均能将其聚焦行恢复到 2 像素以内。往返操作后，已保存的会话和检查点完全一致。

引擎回归测试从备份恢复了已保存进度，保留了完整输入、曾跳过和自动略过等不同状态，并在某个曾跳过的句子于重叠片段中被完整输入后提升了其状态。缺少尝试记录依据的旧版存储在保留相同经过句总数的同时，将输入记录不详的句子单独列出。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 片段完成 | [宽屏](web-portion-coverage-completion-wide.png)和[竖屏](web-portion-coverage-completion-portrait.png) | [宽屏](flutter-portion-coverage-completion-wide.png)和[竖屏](flutter-portion-coverage-completion-portrait.png) |
| 段落回顾 | [宽屏](web-portion-coverage-review-wide.png)和[竖屏](web-portion-coverage-review-portrait.png) | [宽屏](flutter-portion-coverage-review-wide.png)和[竖屏](flutter-portion-coverage-review-portrait.png) |
| 下一片段 | [宽屏](web-portion-coverage-next-wide.png)和[竖屏](web-portion-coverage-next-portrait.png) | [宽屏](flutter-portion-coverage-next-wide.png)和[竖屏](flutter-portion-coverage-next-portrait.png) |
| 双语下一片段 | [宽屏](web-portion-coverage-bilingual-wide.png)和[竖屏](web-portion-coverage-bilingual-portrait.png) | [宽屏](flutter-portion-coverage-bilingual-wide.png)和[竖屏](flutter-portion-coverage-bilingual-portrait.png) |
| 已覆盖文本前的下一未读范围 | [宽屏](web-portion-next-unread-wide.png)和[竖屏](web-portion-next-unread-portrait.png) | [宽屏](flutter-portion-next-unread-wide.png)和[竖屏](flutter-portion-next-unread-portrait.png) |
| 从回顾返回后聚焦已完成片段 | [宽屏](web-portion-review-return-wide.png)和[竖屏](web-portion-review-return-portrait.png) | [宽屏](flutter-portion-review-return-wide.png)和[竖屏](flutter-portion-review-return-portrait.png) |
| 已归档段落 | [宽屏](web-portion-coverage-archive-wide.png)和[竖屏](web-portion-coverage-archive-portrait.png) | [宽屏](flutter-portion-coverage-archive-wide.png)和[竖屏](flutter-portion-coverage-archive-portrait.png) |

### 重访已学完作品

原生 `--portion-revisit` 测试使用了《我是猫》的前八句。在已学习 8 句、完整输入 7 句的状态下，已学完的编辑器在最初被跳过的那一句处打开。选中该句并返回完成页时，已保存的检查点和确认顺序保持不变。在双语模式下再次选中该句时，打开了一个可编辑的单句草案。确认草案后，针对同一固化范围开启了新一轮练习，并将原会话保留在归档中。输入该句后，完整输入句数上升至 8 句。

Flutter 测试对比了两种布局下切换到双语模式前后的第一个原句。无论是空草案还是已选草案，其文本均保持在面板内，且距离可见面板边缘的偏移量保持在 2 像素以内。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 已学完作品 | [宽屏](web-portion-revisit-preview-wide.png)和[竖屏](web-portion-revisit-preview-portrait.png) | [宽屏](flutter-portion-revisit-preview-wide.png)和[竖屏](flutter-portion-revisit-preview-portrait.png) |
| 已选单语草案 | [宽屏](web-portion-revisit-selected-wide.png)和[竖屏](web-portion-revisit-selected-portrait.png) | [宽屏](flutter-portion-revisit-selected-wide.png)和[竖屏](flutter-portion-revisit-selected-portrait.png) |
| 已学完双语预览 | [宽屏](web-portion-revisit-bilingual-preview-wide.png)和[竖屏](web-portion-revisit-bilingual-preview-portrait.png) | [宽屏](flutter-portion-revisit-bilingual-preview-wide.png)和[竖屏](flutter-portion-revisit-bilingual-preview-portrait.png) |
| 已选双语草案 | [宽屏](web-portion-revisit-bilingual-selected-wide.png)和[竖屏](web-portion-revisit-bilingual-selected-portrait.png) | [宽屏](flutter-portion-revisit-bilingual-selected-wide.png)和[竖屏](flutter-portion-revisit-bilingual-selected-portrait.png) |

## 每日学习量、发现与存储

两个前端均通过“发现”筛选器选中了 BBC News World，并显示了其配置的难度与发布日期。切换到 Wikipedia Featured 后显示了对应日期，打开所选条目时保存了带署名来源的摘录。[Web 竖屏](web-wiki-filter-portrait.png) · [Flutter 竖屏](flutter-wiki-filter-portrait.png)

原生 `--planning` 运行测试了两个前端。它读取基准预估，修改数值并验证新的预估结果和按语言保存的目标；打开粘贴文本和本地文件表单，通过常规学习界面输入粘贴的文章，核对存储分类总计，并在检查“发现”搜索前编辑资讯来源。引擎测试还覆盖了 UTF-8 文本与 Markdown 导入、重启后的个人学习节奏以及已缓存资讯预览的复用。真实 HTTPS 检查导入了一篇公开文章，并从六个已配置的资讯来源获取了条目。在该次运行中，NHK Easy 接口返回 HTTP 401，VOA 来源在 TLS 端点处失败。

在 Chromium 的 360 和 1320 像素宽度下，两个已编译前端将旧版日语目标迁移到了共享配置中。取消操作保留了已保存的数量。将单位改为词数、设为 145 并开启“略多”偏好后，预估用时随之更新，且在保存后持久化了全部三个数值。重新加载后恢复了编辑器数值，打开《我是猫》时也使用了已保存的目标来规划下一片段。引擎测试验证了分语言默认值、固化草案、可移植备份，以及恢复后拒绝过时的旧版数值。

在 Chromium 的 430 和 1320 像素宽度下，切换语言时小数值输入仍保持显示为无效状态，且取消后已保存的数量保持不变。已被取代的预估请求所产生的延迟结果与错误不会覆盖当前显示的预估。当前预估会标明是否使用了学习者已保存的节奏。在离开页面后才完成的保存操作不会打断新打开的语言编辑器。保存和取消均将键盘焦点恢复到原先的“设置”行。计划冒烟测试的本地 GTK 部分也测试了无效输入、重新计算的用时，以及片段规划器对已保存目标的使用。

在 Chromium 中，两个已编译前端均从“存储”打开了“其他本地数据”。在 360 和 1320 像素宽度下，总占用量及全部三项估算数据均显示在各自标签旁，并共用右对齐的数值列。360 像素的英文界面运行在标签换行时仍保持数值可见。返回操作回到了“存储”页面。

在 430 和 1320 像素宽度下，两个已编译前端均从“设置”和“资源”打开了“存储管理”。通过键盘返回时恢复了来源控件，包括所选文章行、文章缓存标题操作、“其他本地数据”行，以及从录音集指向所属语言包的链接。一次模拟的存储清单刷新更新了聚焦文章的占用大小并移除了前一条目，同时将焦点保持在同一文章上。从清单中移除所选文章后，详情页显示其不可用状态，并在文章行消失后将焦点移至“返回”。原生缓存操作运行还检查了从概览和文章详情的键盘返回，并测试了精简、清除与重新解析。[文章缓存操作](#article-cache-actions)

| 视图 | Web | Flutter |
| --- | --- | --- |
| 每日学习量 | [宽屏](web-daily-wide.png)和[竖屏](web-daily-portrait.png) | [宽屏](flutter-daily-wide.png)和[竖屏](flutter-daily-portrait.png) |
| 粘贴文章，竖屏 | [截图](web-import-paste-portrait.png) | [截图](flutter-import-paste-portrait.png) |
| 本地文章文件，竖屏 | [截图](web-import-file-portrait.png) | [截图](flutter-import-file-portrait.png) |
| 存储，宽屏 | [截图](web-storage-wide.png) | [截图](flutter-storage-wide.png) |
| 存储，竖屏 | [截图](web-storage-portrait.png) | [截图](flutter-storage-portrait.png) |
| 其他本地数据 | [宽屏](web-storage-other-wide.png)和[竖屏](web-storage-other-portrait.png) | [宽屏](flutter-storage-other-wide.png)和[竖屏](flutter-storage-other-portrait.png) |

## 文章导入编辑器

原生 `--article-import-navigation` 检查在 430 和 1320 像素宽度下覆盖了粘贴、本地文件和网址三种模式。切换模式或学习语言会保留已粘贴的标题和正文。系统选择器取消事件和被拒绝的替换文件操作会保留原有效文件处于选中状态，并将焦点留在“选择文件”上。受控网址获取失败会保留输入地址，并将焦点返回到“获取课文”以便重试。“返回”和“取消”会恢复原来的“发现”操作按钮或带有筛选条件与滚动位置的搜索框。宽屏资讯测试固件在导入失败后会返回到同一个预览操作。保存粘贴的文章会打开其概览，返回后练习会话和“发现”筛选条件均保持不变。

网址重试测试固件首先返回临时网络故障，随后返回访问受限。两个前端在第二次结果中均显示本地化的访问限制提示与发布方链接，并保留输入地址和重试按钮焦点。宽屏资讯测试固件测试了对应的发布方条款提示信息，并返回到同一个已缓存标题操作。

| 表单状态 | Web | Flutter |
| --- | --- | --- |
| 保留的文本草稿 | [宽屏](web-article-import-text-wide.png)和[竖屏](web-article-import-text-portrait.png) | [宽屏](flutter-article-import-text-wide.png)和[竖屏](flutter-article-import-text-portrait.png) |
| 拒绝替换后保留的先前文件 | [宽屏](web-article-import-file-wide.png)和[竖屏](web-article-import-file-portrait.png) | [宽屏](flutter-article-import-file-wide.png)和[竖屏](flutter-article-import-file-portrait.png) |
| 发布方限制访问 | [宽屏](web-article-import-url-wide.png)和[竖屏](web-article-import-url-portrait.png) | [宽屏](flutter-article-import-url-wide.png)和[竖屏](flutter-article-import-url-portrait.png) |

### 指针点击获取失败与键盘重试

原生 RC4 Flutter 安装包在通过指针点击触发网址获取失败后，未能重新将焦点置于“获取课文”上。在手动输入地址返回 503 或已缓存资讯条目返回 403 后，按 Enter 键均未发起新的请求。两个已编译客户端在 1320 × 880 和 430 × 820 下通过真实的 Linux 守护进程和受控 HTTPS 传输重放了这些失败场景。Flutter 修复后，按 Enter 键会立即在这两种情况下重试。按 Escape 键可恢复精确输入的地址或原本的资讯入口，发布方提示也保留了其外部链接。失败的请求未创建任何练习会话。

完整的 Web 文章导航冒烟测试通过了两种布局，完整的 Flutter 冒烟测试通过了宽屏。更广泛的 Flutter 竖屏测试框架在准备其合成的“发现”搜索草案时仍会超时，这与修改前一致。独立的竖屏运行使用了真实按键，并覆盖了重试与返回两条路径。

## 宽屏“发现”预览

两个 Linux 前端均预览了带有编辑译文的精确内置短课文，以及带有各自开头与字句统计的夏目漱石完整作品。测试从各自面板打开了课文概览和作品片段编辑器，清除了被搜索结果隐藏的选区，并验证了竖屏模式下的直接打开。资讯预览显示了已缓存的标题和发布元数据。Web 冒烟测试随后显式打开了发布方摘录。[Wikipedia 资讯预览](web-discovery-feed-preview-wide.png)

| 界面 | Web | Flutter |
| --- | --- | --- |
| 短课文 | [宽屏](web-discovery-lesson-preview-wide.png) | [宽屏](flutter-discovery-lesson-preview-wide.png) |
| 完整作品 | [宽屏](web-discovery-work-preview-wide.png) | [宽屏](flutter-discovery-work-preview-wide.png) |

### 公开资讯文章离线阅读

2026 年 12 月 8 日，原生引擎刷新了 33 条 BBC World 头条，并将一篇最新文章保存为跨 23 个段落的 26 个句子。学习正文排除了标题、图片说明和相关主题。保存的版本保留了作者署名、原文链接、发布日期以及来自资讯源的 B2–C1 分级标识。[BBC World 资讯列表](https://operations.bbc.co.uk/platform/feeds/UkNews.htm) · [示例文章](https://www.bbc.co.uk/news/articles/cmp3e89w1k08o)

当该文章标题仍留在资讯缓存中时，两个 Linux 前端为其已保存版本显示了单个学习条目。搜索并选择 BBC World 后该条目依然保留。宽屏模式显示了其精确版本号、句数和用时预估。竖屏模式在离线状态下重新打开该文章进行片段规划与学习，两个前端均在此显示了专用翻译模型出处。Web 运行还验证了输入后立即点击来源筛选器会打开筛选面板并保留查询文本。

在仅环回接口可用的环境下，第 13 版扩展语言包提供了带索引的 ECDICT 词典查询。基于 CPU 的 CTranslate2 转换版英中 OPUS-MT 模型在本地翻译了全部 26 个句子。引擎无误记录了全部 3,854 次计划按键，并生成了包含 550 个词典义项条目及其文中出现位置的回顾视图。在重命名并停用该资讯源后，重新打开已保存文章仍返回相同的版本号和原始来源详情。引擎重启后恢复了已完成的检查点和已缓存译文。[OPUS-MT 英中模型](https://huggingface.co/Helsinki-NLP/opus-mt-en-zh)

北京时间 12 月 10 日 01:00，完全一致的 RC10 Web 归档守护进程刷新了 36 条 BBC World 预览，并配合已发布的扩展 r35 语言包与第一条资讯条目调用了 `importArticle`。保存的 `en-zh-CN` 版本记录了原始与最终 HTTPS 网址、BBC 来源与条目标识符、发布日期以及 B2–C1 难度。两次 `unshare -Urn` 运行均验证环回接口是其唯一网络接口。第一次重新打开固化版本并无误完成了全部 15 个句子和 2,398 次计划按键。第二次确认了精确的原正文摘要、输入计划标识符及已完成检查点。本次运行直接使用了发行版守护进程。其驱动脚本、署名信息与检查点均保存在 `app/.artifacts/public-live-rc10-20261210/`。[BBC 文章](https://www.bbc.co.uk/news/articles/c54gn4yvp32jo)

NHK 官方主 RSS 接口返回了 7 条最新日语新闻标题。其中一篇链接的 News Web 文章提示读者先确认发布方使用条款。引擎在保存版本前返回了 `article_access_required`。两个客户端均显示了本地化提示信息与发布方链接，且未向练习库添加条目。旧版 NHK Easy JSON 接口返回 HTTP 401，默认来源处于停用状态。[NHK 主 RSS](https://www.nhk.or.jp/rss/news/cat0.xml)

#### Atom 备用链接与作用域限定的 XML Base

较早的已编译 Web 客户端在资讯源提供 `xml:base` 时缓存了错误的相对链接。RC5 之后的守护进程使用重定向后的下载网址，应用 feed、entry 和 link 作用域，并保留发布方条目 ID。受控 Chromium 测试固件以正确的正文与来源网址打开了结果文章。格式错误的作用域仍允许使用绝对备用链接。作为私有地址的第一条链接被跳过，而有效的第二条备用链接采用了现有的 HTTP 转 HTTPS 规范化。仅包含私有网址的条目被忽略，测试固件也未记录任何对该地址的请求。

随后的一次刷新将该来源轮换为零条预览。重新加载后，已保存的条目仍可从同一来源筛选下打开，版本完全一致且未发起任何额外网络请求。针对性的 Rust 测试套件通过了全部 59 项文章测试，另有 15 项可选开启的测试被跳过。[Atom XML Base](https://www.rfc-editor.org/rfc/rfc4287.html#section-2)

#### 较早缓存读取挂起时刷新

在两个较早版本的前端中，从所选资讯文章返回后立即刷新，可能会导致延迟到达的缓存列表覆盖屏幕上的较新结果。SQLite 缓存仍保留了当前结果。一项独立的 Flutter 检查显示，刷新空资讯源会隐藏所选预览，而当该条目重新出现时旧的选中项会自动重新打开。

两个重新构建的 Chromium 客户端暂存了来自真实 r33 守护进程的 `listFeedArticles` 响应，应用了一次成功刷新，随后释放被暂存的响应。新标题保持可见，原有的日语配置与来源选择保持激活状态。SQLite 保留了新快照。当来源变为空时，两个客户端也清除了所选预览，并在标题重新返回时保持其关闭状态。

#### 已被取代的“发现”缓存读取失败

若较早的 `listFeedArticles` 调用在刷新完成后投递失败，RC6 前端会报告操作失败。Chromium 首先从真实 r33 守护进程读取旧载荷，正常刷新测试固件来源，随后拒绝投递被暂存的缓存回复。两个重新构建的客户端均保留了替换后的标题和所选日语来源，且未显示过时错误。单独拒绝当前仍然有效的缓存回复时，则会正常显示错误并保留现有列表行。两项测试均使用了已编译界面、受控 Atom 来源和真实引擎；`app/.artifacts/discover-cache-error-r33-20261209/` 包含这四次运行、跟踪记录与截图。

#### 切换“发现”语言后的资讯错误

较早的 Web 客户端在学习者切换到英语“发现”后，仍会报告来自旧日语来源列表或刷新请求的失败。在 Chromium 的 430 和 1320 像素宽度下，测试暂存了真实响应，使用了真实的学习语言选择器，随后在英语标题出现后拒绝投递该响应。修正后的 Web 客户端保留了英语标题并忽略了过时的日语失败信息。两种宽度仍会报告当前英语列表和刷新操作各自的错误，并保留可见记录。真实 r33 引擎使用了仅限环回接口的受控 Atom 来源。日志与运行脚本保存在 `app/.artifacts/discover-language-errors-r33-20261209/`。

同宿主机的 RC7 原生 Web 安装包在两种宽度下均复现了这两项过时错误。`f4e8558` 原生 WebKitGTK 诊断构建忽略了过时投递，保留了所选英语来源，并继续显示当前英语操作的错误。首次对照组运行使用了较早的来源归属断言并在交互前停止。修正后的重跑及两种诊断布局均已通过。安装包、报告、运行脚本与跟踪记录保存在 `app/.artifacts/native-portion-discover-r33-20261209/`。

#### RC6 Web 安装包中“发现”冷启动输入网址

在 430 和 1320 像素宽度下，原生 RC6 Web 安装包在“发现”初始加载期间可能会替换部分输入地址。一次确定性 WebKitGTK 运行暂存了真实的 `listFeedArticles` 回复，同时通过 WebDriver 键盘操作输入 `https:`。释放回复前输入框选区为 `[6, 6]`，重新渲染后变为 `[0, 6]`。继续输入替换了该前缀。在初始来源列表就绪后，原生针对性 403 和 503 重试测试在两个前端和两种宽度下均已通过。跟踪记录、回归步骤与截图保存在 `app/.artifacts/candidates/0.1.5-rc.6/linux/verification/native-cold-discover-url.md`。

在 Chromium 的两种宽度下，较早草案会将插入符或反向选区重置为 `[0, 0]`。修正后的 Web 客户端在替换输入框后保持了焦点，并保留了 `[6, 6]` 及反向选区 `[4, 6]`。在全部四次运行中，继续通过键盘输入完成了完整地址并打开了匹配的网址导入编辑器。运行脚本与截图保存在 `app/.artifacts/discover-search-caret-r33-20261209/`。

来自 `851a6b31660eb0b06f419362730b1f8df5f4b4b4` 的原生诊断 Debian 安装包在 1320 × 880 和 430 × 820 的 WebKitGTK 中复现了修正后的行为。它向受控发布方发送了一个完整地址，并保留了精确获取的正文与来源信息。两种宽度还均通过了冷启动输入网址、403 与 503 重试以及按 Escape 返回且未产生练习会话的测试。其 SHA-256 为 `99fe4ecb77fe46d06f273267f42ebb56e5e49ece8d8c76a602e67322de6dcfd9`。诊断安装包、JSON 数据和运行脚本位于同一证据目录的 `native/` 子目录中。构建和解压临时文件约占用 3.1 GiB，并在验证后回收。

#### Atom 发布日期

受控 Atom 条目声明了 10 月 6 日的更新时间，其后为 10 月 3 日的发布日期。较早的守护进程在“发现”中显示 10 月 6 日并将其存入导入版本。本草案显示并存储 10 月 3 日，对仅提供更新时间的条目使用更新时间，并在离线重新打开已保存版本后保留原始发布出处。12 项针对性资讯源测试全部通过，包括两种元素顺序以及无效发布字段的情况。[Atom 发布与更新字段](https://www.rfc-editor.org/rfc/rfc4287.html#section-4.2.9)

| 发布方条款提示 | Web | Flutter |
| --- | --- | --- |
| 宽屏 | [截图](web-import-publisher-wide.png) | [截图](flutter-import-publisher-wide.png) |
| 竖屏 | [截图](web-import-publisher-portrait.png) | [截图](flutter-import-publisher-portrait.png) |

### 日语与韩语“发现”资讯来源

2026 年 12 月 8 日，Linux 守护进程刷新了 10 条日语维基百科条目、30 条韩语维基百科特色条目以及 20 条 KBS WORLD Radio 韩语条目。英语维基百科的刷新与导入也已通过。日语摘录保留了发布方日期，韩语百科导言保留了贡献者署名与文章链接。KBS 资讯源显示了发布日期并解码了标题标点，其保存的正文排除了独立的图片署名与推荐区域。[日语维基百科订阅源](https://ja.wikipedia.org/w/api.php?action=featuredfeed&feed=featured&feedformat=atom) · [韩语维基百科特色条目](https://ko.wikipedia.org/wiki/위키백과:알찬_글) · [KBS WORLD Radio 订阅源目录](https://world.kbs.co.kr/service/about_rss.htm?lang=k)

Web 和 Flutter 在“发现”中选中了每个来源，执行刷新并打开了第一条结果。重新加载前端后，两个构建均在禁用外部网络获取的情况下从同一来源打开了完全一致的已保存版本。公开发布的预览在可用时保留了日期。韩语特色条目分类显示了来源与标题，不附带发布日期。

| 来源 | Web | Flutter |
| --- | --- | --- |
| 日语维基百科 | [竖屏](web-discover-wikipedia-ja-portrait.png) | [竖屏](flutter-discover-wikipedia-ja-portrait.png) |
| 韩语维基百科 | [宽屏](web-discover-wikipedia-ko-wide.png) | [宽屏](flutter-discover-wikipedia-ko-wide.png) |
| KBS WORLD Radio | [宽屏](web-discover-kbs-wide.png) | [竖屏](flutter-discover-kbs-portrait.png) |

### 移除与恢复离线文章副本

Rust 回归测试在确定性公开文章记录上测试了离线副本操作。移除操作会拒绝存在未完成练习或保留有句子笔记的文章，并使粘贴的文章继续可用。允许的移除操作会删除本地存储的正文及其派生分析并推进缓存代次。发布方无响应时，已保存的来源信息仍保留以供重试。若下载内容匹配则恢复原版本，若内容已变更则追加新版本并保持旧正文不可用。导出与恢复可移植备份会保留两种版本状态。该测试在获取后替换了下载内容。

原生 `--offline-article-copies` 运行针对《白鲸》和《泰皮》的确定性 HTTPS 响应使用了常规的导入与恢复操作。键盘进入时焦点落在“取消”上。取消会返回到“管理离线副本”，确认则将焦点移至“下载离线副本”且不会请求发布方。当同一标题再次出现时，已移除的结果仍保留其来源。下载失败会保留原版本以供重试。内容匹配的响应会恢复原版本，内容变更的响应则在“发现”中打开较新版本。《泰皮》保留了其练习会话并显示受保护状态。

测试固件资讯源刷新向原生传输层返回了 HTTP 401。该来源报告 `public_access_denied`，其已保存预览仍留在结果中。文章下载随后分别返回 HTTP 503 和 HTTP 403。两个客户端均随 403 提示一起显示发布方链接，并在成功恢复前保留已移除版本的可恢复入口。Rust 测试针对桌面响应读取器和原始移动端 HTTP 读取器测试了重定向后的访问拒绝场景。

在 Chromium 中，两个前端在“自定义导入”下均将《白鲸》保持在一个较新导入与一个较旧导入之间。该列表位置在移除、下载失败、同版本恢复、重新加载以及恢复为第 2 版后均保持不变。移除所选文章关闭了宽屏预览。恢复同一版本后预览仍保持关闭，且练习列表保持为空。

| 状态 | Web | Flutter |
| --- | --- | --- |
| 确认移除 | [宽屏](web-offline-copy-confirm-wide.png)和[竖屏](web-offline-copy-confirm-portrait.png) | [宽屏](flutter-offline-copy-confirm-wide.png)和[竖屏](flutter-offline-copy-confirm-portrait.png) |
| 移除后在原位置等待下载 | [宽屏](web-offline-copy-removed-wide.png)和[竖屏](web-offline-copy-removed-portrait.png) | [宽屏](flutter-offline-copy-removed-wide.png)和[竖屏](flutter-offline-copy-removed-portrait.png) |
| 发布方拒绝下载 | [宽屏](web-offline-copy-access-denied-wide.png)和[竖屏](web-offline-copy-access-denied-portrait.png) | [宽屏](flutter-offline-copy-access-denied-wide.png)和[竖屏](flutter-offline-copy-access-denied-portrait.png) |

### 在“发现”中重新打开已保存的公开网址

Linux Chromium 在每个已编译前端中均使用了指向《白鲸》摘录的受控 HTTPS 重定向。取消操作保留了输入地址与原来源筛选条件。导入操作保存了请求地址与解析后地址。从概览返回后保留了搜索文本并显示了已保存文章。两种地址形式及其片段标识符均匹配该版本。在首次导入后禁用网络获取时，提交已保存地址会直接打开概览，重复导入则返回同一版本，且未产生额外网络请求或练习会话。移除之后，同一搜索结果提供了“下载离线副本”操作。Rust 回归测试还验证了规范化主机名、默认 HTTPS 端口以及已移除记录上两个地址的保留。

| 状态 | Web | Flutter |
| --- | --- | --- |
| 搜索框包含网址时的已保存结果 | [宽屏](web-discover-saved-url-wide.png)和[竖屏](web-discover-saved-url-portrait.png) | [宽屏](flutter-discover-saved-url-wide.png)和[竖屏](flutter-discover-saved-url-portrait.png) |
| 搜索框包含网址时的已移除结果 | [宽屏](web-discover-removed-url-wide.png)和[竖屏](web-discover-removed-url-portrait.png) | [宽屏](flutter-discover-removed-url-wide.png)和[竖屏](flutter-discover-removed-url-portrait.png) |

### 公开 HTML 语义地标

2026 年 12 月 8 日，Linux 守护进程从公开 HTTPS 网址导入了 GNU 项目的《出售自由软件》。该页面通过 `div` 地标声明了正文区域。保存的版本包含 29 个文本块和 67 个句子，保留了从首个标题到最后一句的正文，并排除了网站的语言列表和页脚导航。在 `curl` 不可用时，第二个守护进程恢复了同一保存正文、来源网址、输入计划以及部分输入的按键。HTML 回归测试还覆盖了嵌套的 `articleBody` 标记、行内链接、连续换行以及带锚点的日语读音。[在线示例](https://www.gnu.org/philosophy/selling.html)

### 公开 HTML 标题与作者署名

原生 Linux `--structured-article` 冒烟测试从确定性 HTTPS 测试固件导入了《白鲸》的开头。页面实体在 JSON-LD 图中通过引用标识了文章及其作者，同时还包含对另一部作品的推荐。较早构建使用了通用文档标题和空作者署名。当前两个前端均保存了《白鲸》、Herman Melville 以及精确的开头正文，随后在禁用发布方获取的情况下重新启动。在 1320 和 430 像素宽度下，“发现”和课文概览均显示了已保存的标题与作者。获取次数保持为 1，练习会话列表保持为空。Rust 回归测试还覆盖了显式 HTML 元数据优先级以及歧义或无关文章节点。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 发现 | [宽屏](web-structured-article-discover-wide.png)和[竖屏](web-structured-article-discover-portrait.png) | [宽屏](flutter-structured-article-discover-wide.png)和[竖屏](flutter-structured-article-discover-portrait.png) |
| 课文概览 | [宽屏](web-structured-article-overview-wide.png)和[竖屏](web-structured-article-overview-portrait.png) | [宽屏](flutter-structured-article-overview-wide.png)和[竖屏](flutter-structured-article-overview-portrait.png) |

## 资源归档迁移

Linux 原生选择器在两个前端中选中了一个本地入门版发行包。运行过程先取消了第一次通过校验的预览，随后在竖屏模式下重新选择并安装了该文件。存储清单中新增了已安装版本，源归档文件依然可用。Rust 测试覆盖了预览后的校验和失败、意外路径、取消、重放以及活动版本发现。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 归档审查，宽屏 | [截图](web-pack-import-wide.png) | [截图](flutter-pack-import-wide.png) |
| 归档审查，竖屏 | [截图](web-pack-import-portrait.png) | [截图](flutter-pack-import-portrait.png) |
| 安装结果，竖屏 | [截图](web-pack-result-portrait.png) | [截图](flutter-pack-result-portrait.png) |

## 词典交换包

基于 `9565427` 构建的两个 Linux 安装包通过原生选择器打开了同一份 20,480 字节的韩语交换归档，编译了其中 15 条真实的 KRDict 查询记录，并报告已安装版本占用 31,910 字节。已安装清单保留了原归档的 SHA-256，并为生成的数据库记录了独立的校验和。应用内重启激活了该编译版本。在“单词详情”中，韩语对话里代表图书馆的单词在词典署名和释义旁显示了 `krdict-entry:40295:1`。

两个前端均保留了默认原文件副本，保留了在审查后发生变更的归档，并在用户选择启用导入后清理时将未变更的测试副本移至回收站。导入进度界面的检查暂存了提交调用以测试取消操作。Rust 回归测试另外在发布前取消了一次正在进行的准备任务，并确认暂存阶段没有替换当前选中的版本。

Web 安装包运行还编译了经验证入门包中的全部 47,379 条韩语查询记录，包含 4,597 组不同的词头与读音对。12,267,520 字节的交换归档生成了 9,956,538 字节的安装结果，最初预估范围为 4,735,436 至 61,426,791 字节。SQLite 使用了依次包含目标语言、参考语言、检索键，以及词形与依据键的复合查询索引。预览截图使用了下文所述的按页实测估算。[交换格式与大小契约](../../design/architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats)

| 视图 | Web | Flutter |
| --- | --- | --- |
| 交换包审查 | [宽屏](web-exchange-preview-wide.png)和[竖屏](web-exchange-preview-portrait.png) | [宽屏](flutter-exchange-preview-wide.png)和[竖屏](flutter-exchange-preview-portrait.png) |
| 取消构建 | [宽屏](web-exchange-building-wide.png) | [宽屏](flutter-exchange-building-wide.png) |
| 安装结果 | [宽屏](web-exchange-installed-wide.png)和[竖屏](web-exchange-installed-portrait.png) | [宽屏](flutter-exchange-installed-wide.png)和[竖屏](flutter-exchange-installed-portrait.png) |
| 审查后源文件已变更 | [宽屏](web-exchange-changed-source-wide.png) | [宽屏](flutter-exchange-changed-source-wide.png) |
| 启用移至回收站结果 | [竖屏](web-exchange-approved-trash-portrait.png) | [竖屏](flutter-exchange-approved-trash-portrait.png) |
| 重启后的词典来源定位符 | [宽屏](web-exchange-locator-wide.png)和[竖屏](web-exchange-locator-portrait.png) | [宽屏](flutter-exchange-locator-wide.png)和[竖屏](flutter-exchange-locator-portrait.png) |
## 资源导入估算与恢复

韩语基础版与扩展版归档包使用了原始 KRDict 词条行与原始入门对话。基础版归档包采用内存分页测量方式；扩展版归档包采用有界采样窗口，其已安装数据库保留了 22 条包含制表符的出版方释义。

| 归档包 | 查询行数 | 预计安装字节数 | 实测安装字节数 |
| --- | ---: | ---: | ---: |
| 韩语基础版 | 47,379 | 9,955,297 至 9,960,551 | 9,956,538 |
| 韩语扩展版 | 390,210 | 78,456,802 至 135,998,571 | 91,258,046 |

从 `ed043b7` 构建的两个 Linux 安装包提交了一次选中“移至回收站”的韩语交换归档包导入，以及一次采用默认保留源文件设置的本地 Qwen2.5-1.5B 伴随模型导入。测试拦截了每次成功的 IPC 响应并关闭应用。重新打开同一配置文件后，系统恢复了相应结果，包括实测字节数和原始文件处理结果。此时已导入的版本处于运行中，结果页面提供了“完成”操作。重放原始令牌返回了完全一致的回执。点击“完成”清除了前端交接状态，而引擎仍保留了该回执。回归测试还覆盖了写入选择前中断、调用“移至回收站”期间中断，以及后续资源操作后的重放场景。

| 恢复结果 | Web | Flutter |
| --- | --- | --- |
| 词典交换归档包 | [宽屏](web-exchange-restored-wide.png)与[竖屏](web-exchange-restored-portrait.png) | [宽屏](flutter-exchange-restored-wide.png)与[竖屏](flutter-exchange-restored-portrait.png) |
| 托管推理伴随组件 | [宽屏](web-exchange-model-restored-wide.png)与[竖屏](web-exchange-model-restored-portrait.png) | [宽屏](flutter-exchange-model-restored-wide.png)与[竖屏](flutter-exchange-model-restored-portrait.png) |

## 收藏与学习笔记

Linux 上的 `--personal` 运行从课文回顾打开语言要素，保存了一个单词和一条笔记，随后返回到精确的原句，并确认取消收藏后笔记依然可用。核心测试涵盖跨两篇课文共享的词典义项、清除缓存并重启后关联到特定出现位置的笔记，以及通过备份与恢复保留笔记的行为。

配合基础版语言包修订版 17，两个 Linux 前端均通过键盘打开已保存的原句，并将焦点返回至同一垂直位置的原句行。在往返浏览之后，笔记编辑器仍保存相同的草稿与原句关联。针对原句不可用的测试夹具验证了焦点停留在状态提示上、保留摘录可见，以及焦点返回到已保存原句行。`--studied-elements` 和 `--related-expressions` 运行还验证了从跨篇出现位置及相关结构的原句通过键盘返回的行为。

两个 Linux `--studied-elements` 运行在 `そこ` 尚无原句之前从“相关表达”将其收藏，并添加了一条条目级笔记。随后在“收藏”中重新打开该词，确认取消收藏后笔记仍被保留，并验证此时尚未提供关联到原句的选项。便携备份测试恢复了快照与笔记，清除了缓存的解析数据，并在已安装词典中移除该精确实时义项的情况下重新打开该已保存条目。另一项回归测试验证了后续学习中出现该词时会使用相同的条目 ID，并支持添加关联到该次出现位置的笔记。

`--personal` 运行通过键盘从单词详情页打开“编辑笔记”，并将焦点置于编辑器中的“返回”按钮。宽屏下的“返回”与竖屏下的“取消”均会回到可见的“编辑笔记”操作项，且不会创建笔记。经由原句及其课文概览往返浏览后再保存，焦点会恢复到“编辑笔记”，同时保留草稿文本及其原句关联。

Linux 运行还在两种布局下从“收藏”重新打开一条已有笔记。焦点会落在“返回”上，取消草稿编辑后则会回到此前阅读位置处同一条笔记的“编辑”操作项。竖屏下的“取消”和“保存笔记”按钮保持等宽。一例已保存原句测试夹具将原句标记为不可用；此时编辑器省略原句操作项，并在保存编辑后的文本时保持原有的关联不变。当删除“笔记”列表中的最后一条笔记使其清空时，焦点会恢复到“笔记”标签页。

两个已编译的浏览器前端也配合基础版修订版 31 通过了完整的 `--personal` 工作流。在 390 × 740 像素视口下，滚动使整个等宽操作栏完整显露在底部导航栏上方。当该操作行部分位于滚动边界之下时，Flutter 语义树仅报告控件的可见部分；冒烟检查在使其完整显露后测量各控件尺寸，随后验证笔记的原句往返跳转与返回焦点。

两个前端均在首条笔记处于打开状态时立即取消收藏。编辑器保留当前草稿，并从其固定版本打开原句。在竖屏布局中，测试先恢复收藏、再次取消收藏，然后取消草稿。在宽屏布局中，测试在“笔记”下保存该笔记，并保留相同的出现位置关联。引擎测试验证了重复请求处理、重启后的持久化，以及在取消编辑和备份恢复时清除临时编辑器上下文的行为。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 语言要素 | [宽屏](web-personal-elements-wide.png)与[竖屏](web-personal-elements-portrait.png) | [宽屏](flutter-personal-elements-wide.png)与[竖屏](flutter-personal-elements-portrait.png) |
| 笔记编辑器 | [宽屏](web-personal-note-wide.png)与[竖屏](web-personal-note-portrait.png) | [宽屏](flutter-personal-note-wide.png)与[竖屏](flutter-personal-note-portrait.png) |
| 焦点恢复至“编辑笔记” | [宽屏](web-personal-note-return-wide.png)与[竖屏](web-personal-note-return-portrait.png) | [宽屏](flutter-personal-note-return-wide.png)与[竖屏](flutter-personal-note-return-portrait.png) |
| 焦点恢复至“收藏”中的已有笔记 | [宽屏](web-personal-favorite-note-return-wide.png)与[竖屏](web-personal-favorite-note-return-portrait.png) | [宽屏](flutter-personal-favorite-note-return-wide.png)与[竖屏](flutter-personal-favorite-note-return-portrait.png) |
| 取消收藏后的首条笔记草稿 | [宽屏](web-personal-unfavorited-note-wide.png)与[竖屏](web-personal-unfavorited-note-portrait.png) | [宽屏](flutter-personal-unfavorited-note-wide.png)与[竖屏](flutter-personal-unfavorited-note-portrait.png) |
| 收藏 | [宽屏](web-personal-favorites-wide.png)与[竖屏](web-personal-favorites-portrait.png) | [宽屏](flutter-personal-favorites-wide.png)与[竖屏](flutter-personal-favorites-portrait.png) |
| 已保存原句中的键盘焦点 | [宽屏](web-personal-source-keyboard-wide.png)与[竖屏](web-personal-source-keyboard-portrait.png) | [宽屏](flutter-personal-source-keyboard-wide.png)与[竖屏](flutter-personal-source-keyboard-portrait.png) |
| 从已保存原句进入课文概览 | [宽屏](web-personal-overview-wide.png)与[竖屏](web-personal-overview-portrait.png) | [宽屏](flutter-personal-overview-wide.png)与[竖屏](flutter-personal-overview-portrait.png) |
| 在出现原句前保存的词典单词 | [宽屏](web-saved-catalog-word-wide.png)与[竖屏](web-saved-catalog-word-portrait.png) | [宽屏](flutter-saved-catalog-word-wide.png)与[竖屏](flutter-saved-catalog-word-portrait.png) |

`--personal` 运行还分别从已保存原句和笔记草稿重新打开“课文概览”。概览显示完整的固定版本课文及其可用摘要。“返回”操作会停止课文朗读录音播放，并将焦点和滚动位置恢复到原句操作项。将本地文章编辑为新版本后，已保存的链接仍指向早先的文本，且打开该概览前后的练习会话列表完全一致。在 `--summary-translation-retry` 中，精简缓存后可从已保存原句的概览直接准备英文译文，同时已校验的摘要保持可见。

已保存原句视图显示了署名的作者和出版方，并在 `吾輩は猫である。` 中高亮强调 `猫`。相关表达检查在 `鳥です。` 中解析出了 `です` 跨度。备份测试验证了所捕获的署名信息在归档恢复以及原句不可用情况下依然保留，且较早的锚点记录能够从匹配的保留版本中恢复署名信息。

### 已保存原句的音频播放生命周期

两个确切的 RC10 Chrome 归档构建均从《我是猫》打开一条已保存的句子，开始播放其真实的 2.13 秒音频片段，并通过键盘返回至同一原句触发器。两个前端在“返回”后媒体时钟仍在继续推进。将两个重新构建的 UI 与未更改的 RC10 守护进程及基础版 r35 配对后，两者均在 430 像素和 1,320 像素宽度下于音频结束前暂停了播放；所有四项运行均返回到原句触发器，并保持练习检查点完全一致。更广泛的 Web `--personal` 重放也通过了这项新的已保存原句播放断言。原生桌面外壳验证仍有待完成。

若引擎的固定音频响应在原句页面被替换为“概览”之后才到达，Flutter 基线版本同样会触发播放。重放测试拦截了真实的概览与媒体响应，先交付概览响应，随后释放音频响应。修改后的 Flutter UI 在页面切换后未创建任何音频元素，且检查点保持完全一致。媒体事件日志、捕获帧、原句检查点及受控请求驱动器见 `app/.artifacts/speaker-parity-rc10-20261210/`。

### Flutter 个人笔记与原句返回几何定位

确切的 RC10 Chrome Flutter 构建在从“概览”返回后将焦点交还给同一原句操作项，而在两条紧凑布局路径上，报告的垂直边界位置分别从 450 变为 316、从 361 变为 316。每次往返前后的截图均逐字节一致；浏览器文档滚动位置、视口及所选原句均未发生变化。冒烟测试在紧凑布局的 Flutter 浏览器版本上比对渲染视口，并保留键盘焦点与检查点断言；先前的坐标断言仍覆盖原生版与宽屏布局。紧凑布局轨迹与截图（`app/.artifacts/rc10-flutter-personal-source-return-20261210/`）

在宽屏 Flutter“收藏”中，当滚动条到达 45 / 45 像素极限位置时，1,320 × 680 内容视口仍使一条已保存笔记附带可见的编辑按钮。先前的驱动脚本要求该笔记中心位置高于 600 像素，尽管其可触及的最小中心位置为 615 像素；真实滚轮事件与原始合成事件均到达同一位置。当前驱动脚本直接检查实际笔记及其可见的相邻按钮。确切的 RC10 Flutter 浏览器版和 Debian 版运行均重新打开了原始笔记，在取消时将焦点恢复到“编辑”，并保留了已保存文本。结合原始 RC10 UI 的一次 Chrome 运行触发了新的已保存原句音频断言，并复现了已知的播放缺陷；首次组合草案运行还触发了另一项单独的“笔记”保存焦点超时问题。宽屏几何定位对比（`app/.artifacts/rc10-flutter-personal-note-triage-20261210/geometry-comparison.json`）

### Flutter 笔记早期按键输入

在确切的 RC10 Flutter Chrome 归档构建中，一次可信指针点击与双键连击抵达了已连接的“个人笔记”多行输入框。在编辑策略挂载并写入先前的空值之前，该输入框已包含 `Ke`；随后的真实按键进入控制器，最终被截断的笔记保留在其原始原句锚点下。一次未插桩的 RC11 原生 Flutter 个人笔记运行同样丢失了首条笔记的前缀。确切基线与原生轨迹（`app/.artifacts/rc10-flutter-first-note-keys-20261210/`）

重新构建的 Flutter UI 仅针对当前激活且已识别的个人笔记输入框保留候选文本。若 Flutter 已完成控制器同步，则按常规编辑路径继续；若同一输入框在其控制器与编辑器代际仍完全一致时发生了回滚，UI 会恢复所捕获的编辑内容与选区。延迟回调绑定到其原始候选状态，而输入法组合、撤销和重做则继续由浏览器编辑序列控制。430 像素和 1,320 像素的 Chrome 运行均观测到并恢复了这一精确回滚，保存了完整的 44 个原始字符与原句锚点。完整的宽屏“个人”流程通过了同一组注入连击测试。真实有头界面按键、Unicode 剪贴板输入、日语输入法、选区替换、取消与重新挂载，以及带 emoji 的 4,000 字符边界测试全部通过。Flutter 静态分析通过。原生发布版与全响应式个人笔记回归仍有待验证。验证报告（`app/.artifacts/rc10-flutter-first-note-keys-20261210/VERIFICATION.md`）

### 收藏单词筛选

原生 `--favorite-word-filters` 运行从 Tomoshi 中收藏了 `猫`、`名前` 和 `食べる`。名词筛选保留了前两个词并将键盘焦点维持在筛选器上；动词筛选显示了 `食べる`。回到“单词”标签页时，名词筛选仍保持选中状态，同时该动词的笔记在“笔记”标签页中可见。筛选前后已保存记录完全一致。Rust 回归测试在两个筛选分页中找到了 43 条名词快照（即便未筛选的第一页中不包含任何名词）；该测试还包含一条位于“全部”下的历史快照，并检查另一分类维度上的标签不会匹配名词筛选条件。

| Web | Flutter |
| --- | --- |
| [宽屏](web-favorite-word-filter-wide.png)与[竖屏](web-favorite-word-filter-portrait.png) | [宽屏](flutter-favorite-word-filter-wide.png)与[竖屏](flutter-favorite-word-filter-portrait.png) |

## 已学课文与词句出现位置

Rust 回归测试在一整篇文章及一个重叠片段中索引了 44 处不同匹配。翻阅更多分页以及重新打开配置文件均会复用该紧凑索引；执行“精简”操作会保留相同的匹配；执行“清除”操作则会丢弃单词与语法观测记录，同时保留已收藏卡片及其原始锚点。浏览“收藏”时已清除的原句保持缺席状态；打开重叠片段的单词列表会恢复其中的两处匹配并报告部分覆盖；打开整篇文章则会恢复其余单词链接。测试检查了索引的预计占用空间，以及便携备份中保留的记录与清除策略。另一项测试验证了清理代际会拒绝仍在途中的索引发布。

`--studied-elements` 运行从来源段落切换至“已学课文”，找到了《猫事务所》中的一行内容，然后返回到段落回顾。“收藏”为已保存的词典条目列出了同一来源；测试检查了“词义待确认”标签，并打开了原句。Rust 测试还验证了分页的单词与语法链接、重叠范围去重以及未变更的收藏版本。

配合基础版语言包修订版 17，原生 Web 和 Flutter 运行清除了《猫事务所》的两个已学片段，并在“语言要素”中显示部分覆盖提示。恢复这些片段后，“收藏”的“其他已学课文”第一页会显示另一篇课文。清除该课文并选择“显示更多原句”后，第一页会替换为指向《猫事务所》的可用链接以及部分覆盖提示；已收藏卡片及其原始锚点保留原有数值。Rust 测试还检查了过期偏移量或来自其他类型的偏移量会触发重置，以及被动的首页请求会让已清除课文保持不可用状态。

Linux 运行在“课文解读”中关闭了“跨篇复习”。“收藏”仍显示已保存的原句和笔记，重新打开该开关后，先前保留的链接会再次显示。Rust 回归测试验证了已禁用该功能的配置文件可以浏览原文章而不重新填充已清除的观测记录，先前已索引的行仍然可复用，且该设置可在重启及便携恢复后保留。

两个 Linux 前端均使用语言包修订版 13 运行了相同检查。名词分组包含链接到 `猫` 的编校释义；指示词分组在《我是猫》开篇中为空。切换至“已学课文”时保持该分组选中状态，并显示来自《猫事务所》的 `ここ` 的精确 Tomoshi 地点义项。打开其原句并返回后会恢复该分组。Rust 分类测试检查了编校释义会从其精确关联的义项继承名词归属。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 已学课文范围 | [宽屏](web-studied-elements-wide.png)与[竖屏](web-studied-elements-portrait.png) | [宽屏](flutter-studied-elements-wide.png)与[竖屏](flutter-studied-elements-portrait.png) |
| 指示词单词分组 | [宽屏](web-element-word-group-wide.png)与[竖屏](web-element-word-group-portrait.png) | [宽屏](flutter-element-word-group-wide.png)与[竖屏](flutter-element-word-group-portrait.png) |
| “收藏”中的其他已学来源 | [宽屏](web-studied-occurrences-wide.png)与[竖屏](web-studied-occurrences-portrait.png) | [宽屏](flutter-studied-occurrences-wide.png)与[竖屏](flutter-studied-occurrences-portrait.png) |
| “语言要素”中的部分覆盖提示 | [宽屏](web-studied-elements-partial-wide.png)与[竖屏](web-studied-elements-partial-portrait.png) | [宽屏](flutter-studied-elements-partial-wide.png)与[竖屏](flutter-studied-elements-partial-portrait.png) |
| 刷新“收藏”后的部分覆盖提示 | [宽屏](web-studied-occurrences-partial-wide.png)与[竖屏](web-studied-occurrences-partial-portrait.png) | [宽屏](flutter-studied-occurrences-partial-wide.png)与[竖屏](flutter-studied-occurrences-partial-portrait.png) |
| 关闭“跨篇复习”开关 | [宽屏](web-cross-article-review-off-wide.png)与[竖屏](web-cross-article-review-off-portrait.png) | [宽屏](flutter-cross-article-review-off-wide.png)与[竖屏](flutter-cross-article-review-off-portrait.png) |

## 语言要素筛选

配合基础版语言包修订版 14，Linux Web 和 Flutter `--element-filters` 运行在《我是猫》开篇中将名词分组与 Foundations 级别组合筛选。在单词和语法之间切换时，各自独立的 Foundations 和 Reading in context 选择保持不变。同一动词性名词筛选在开篇中无匹配结果，而在《猫事务所》的一个已学片段中找到了 `勉強` 的 Tomoshi 学习义项。地点表达分组找到了 `どこ` 的地点疑问义项。固定表达筛选在《猫事务所》的已证实出处中找到了 `それでも`，而将其与 Reading in context 组合筛选则返回空列表。来源处的练习检查点保持完好。

按读音排序会将 `名前` 排在 `猫` 之前，同时名词和 Foundations 筛选条件保持选中。打开原句并返回后仍保留该排序。单词和语法排序控件在切换标签页和课文范围时各自保持其选中状态。测试跨多页组装已学单词结果，并验证具有相同固定原句目标的单一全局排序。Rust 测试还涵盖规范化假名与大小写、稳定平局排序以及语法点的原始索引。

基础版修订版 19 运行验证了两种布局下自适应内容宽度的范围按钮，以及宽屏下对齐的分组、级别与排序控件。固定表达筛选仅找到单一结果 `それでも`：宽屏下其结果行位于释义旁；竖屏下释义紧接筛选器之后显示。竖屏名词示例将两条匹配结果均保留在释义上方。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 按读音排序的名词 | [宽屏](web-element-order-wide.png)与[竖屏](web-element-order-portrait.png) | [宽屏](flutter-element-order-wide.png)与[竖屏](flutter-element-order-portrait.png) |
| 已学课文中的动词性名词 | [宽屏](web-element-filters-wide.png)与[竖屏](web-element-filters-portrait.png) | [宽屏](flutter-element-filters-wide.png)与[竖屏](flutter-element-filters-portrait.png) |
| 已学课文中的固定表达 | [宽屏](web-element-expressions-wide.png)与[竖屏](web-element-expressions-portrait.png) | [宽屏](flutter-element-expressions-wide.png)与[竖屏](flutter-element-expressions-portrait.png) |

### 已安装语言包支持的单词分组

Linux Web 和 Flutter `--word-group-options` 运行加载了基础版与扩展版修订版 27 以及基础版修订版 26。英语—中文轨道显示“名词”“动词”和“形容词”。在 VOA 第 2 课摘录中，“名词”包含 `friend`，“动词”包含 `go`，并在切换范围后从已学的第 1 课摘录中补充了 `meet`。返回原文章后仍保持“动词”选中。引擎在空结果和过期分页重置时仍返回相同的选项列表。英语—中文基础版修订版 4 仅显示“全部单词”，同时保持词典列表可用。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 跨已学课文的动词筛选，基础版修订版 27 | [宽屏](web-word-group-options-wide.png)与[竖屏](web-word-group-options-portrait.png) | [宽屏](flutter-word-group-options-wide.png)与[竖屏](flutter-word-group-options-portrait.png) |
| 全部单词，基础版修订版 4 | [宽屏](web-word-group-options-legacy-wide.png)与[竖屏](web-word-group-options-legacy-portrait.png) | [宽屏](flutter-word-group-options-legacy-wide.png)与[竖屏](flutter-word-group-options-legacy-portrait.png) |

## 相关表达

### 关系图

配合基础版修订版 17，Linux Web 和 Flutter `--studied-elements` 运行将 `ここ` 的 Irodori 指示词关系从“列表”切换为“关系图”。两个分支均显示其关系类型。打开 `そこ` 显示精确的词典义项与版本。沿着相关义项 `あそこ` 继续追踪并打开其在《猫事务所》中的出现位置后，“返回”会恢复关系图以及原有的指示词筛选条件；切回“列表”则会恢复带有完整释义的列表行。测试运行还针对“收藏”中已保存的词典目录义项打开了关系图。[关系图线框图](../../design/wireframes/preview.html#relationship-graph)

配合基础版修订版 19，两个 `--studied-elements` 运行均通过键盘从 `ここ` 关系图中打开 `そこ`，焦点落在“返回”上。将所链接的详情页切换为“列表”后返回，原页面仍保持“关系图”选中。两种布局下，“返回”都会将焦点定位到先前页面位置的同一节点，且在竖屏下恢复非零的结果列表滚动偏移量。在宽屏下打开并在窄化窗口后返回，竖屏视图中仍能显现同一获焦节点。

`--related-expressions` 运行将 `です` 切换为“关系图”，并通过键盘沿其谓语对照分支进入。所选节点会打开对应的语法出处与原句，并将焦点置于“返回”上。返回后焦点与滚动位置均恢复到该节点；再返回上一级则恢复原有的“列表”选中状态；从该列表重新打开 `です` 时初始仍为“列表”视图。“本地模型建议”操作项保留在独立区块中。双分支布局可适配所测的 390 px 与 1320 px 宽度。

| 关系图 | Web | Flutter |
| --- | --- | --- |
| 单词关系 | [宽屏](web-word-relation-graph-wide.png)与[竖屏](web-word-relation-graph-portrait.png) | [宽屏](flutter-word-relation-graph-wide.png)与[竖屏](flutter-word-relation-graph-portrait.png) |
| 返回单词关系图后的焦点 | [宽屏](web-word-relation-return-wide.png)、[竖屏](web-word-relation-return-portrait.png)与[调整尺寸后](web-word-relation-return-resized.png) | [宽屏](flutter-word-relation-return-wide.png)、[竖屏](flutter-word-relation-return-portrait.png)与[调整尺寸后](flutter-word-relation-return-resized.png) |
| 语法关系 | [宽屏](web-grammar-relation-graph-wide.png)与[竖屏](web-grammar-relation-graph-portrait.png) | [宽屏](flutter-grammar-relation-graph-wide.png)与[竖屏](flutter-grammar-relation-graph-portrait.png) |

### 出版教材中的日语请求动作对照

出版方的《Irodori》入门第 10 课语法注释将礼貌请求 `〜てください` 与随意升调问句 `〜てくれる？` 进行对比。该草案在现有的 `requestContrast` 关系类型下包含了双向限定链接。精确的出版方、目录版本与条目定位信息随每次响应一并传递。两个真实的 r33 版本均解析出原始句子 `手伝ってください。` 和 `窓を閉めてくれる？`，并分别在 `[0,3)` 处高亮 `手伝ってください`、在 `[2,5)` 处高亮 `閉めてくれる`。打开任意一处原句均完整保留了原版本与检查点。[日本国际交流基金会来源](https://www.irodori.jpf.go.jp/assets/data/starter/pdf/X_L10.pdf#page=19)

RC7 编译前端在 Chromium 中对接新版守护进程。两者均在 1,320 × 880 的“列表”视图和 390 × 740 的“关系图”视图中双向沿该关系跳转。从随意请求页“返回”后，Flutter 竖屏运行通过 Tab 到达反向关系项，并按 Enter 打开了精确的礼貌请求。两者均保留了检查点。响应证据、截图、早期测试夹具尝试与浏览器运行器位于 `app/.artifacts/irodori-request-relationship-r33/`。

### 出版词典义项链接

修订版 15 基础版包含新增的 760 条 JMdict 义项链接和 203 条韩国语基础词典义项链接。扩展版韩语源扫描解析出了所有四种已发布的拟声拟态变体类型的示例。已编译语言包测试检查了日语反义词、韩语缩略形，以及 真直 的参照读音 まなお。修订版 14 回归测试依然能解析其原有的拼写变体、韩语活用形式以及早期义项链接。[JMdict 字段定义](https://www.edrdg.org/jmdict/jmdict_dtd_h.html) · [固定版本的韩语导出数据](https://krdict.korean.go.kr/dicBatchDownload?seq=223)

Linux Web 和 Flutter `--extended-lexical` 运行从《猫事务所》中 `あそこ` 的地点义项打开了 `どこ`，并从韩国语基础词典示例中由 `나이` 打开了 `연세`。每个目标页均显示其原始关系、版本和字段位置。所链接的单词在竖屏和宽屏下均打开且焦点落在“返回”上。通过键盘“返回”会恢复同一链接及其阅读位置，已保存的练习检查点保持完好。[青空文库原文](https://www.aozora.gr.jp/cards/000081/card464.html)

| 视图 | Web | Flutter |
| --- | --- | --- |
| JMdict 词典参照词 | [宽屏](web-lexical-ja-relation-wide.png)与[竖屏](web-lexical-ja-relation-portrait.png) | [宽屏](flutter-lexical-ja-relation-wide.png)与[竖屏](flutter-lexical-ja-relation-portrait.png) |
| 韩语敬语形式 | [宽屏](web-lexical-ko-relation-wide.png)与[竖屏](web-lexical-ko-relation-portrait.png) | [宽屏](flutter-lexical-ko-relation-wide.png)与[竖屏](flutter-lexical-ko-relation-portrait.png) |

### 语法与指示词

`--related-expressions` 运行在完成一篇导入段落后，沿已审阅的关系从 `である` 跳转至 `です`。相关卡片同时显示两个目录来源，并打开精确原句 `鳥です。`。运行随后沿第二个链接跳转至 `ます`，再返回至起始语法卡片。Rust 覆盖测试检查了仅含目录信息的卡片、韩语关系本地化，以及具有独立身份的同形拼写标注。

配合基础版修订版 17，两个 Linux 前端仅在触发“查找建议”后才请求本地语法对照。确定性测试提供方选择了 `ます`，同时已发布的 `です` 关系保持可见。建议行打开了 `走ります。` 中高亮的语法，“返回”则回到该建议项。测试提供方仅接收符合条件的已证实候选。Rust 回归测试会拒绝越界结果、接受有界重试、在重启后复用结果，并在“精简”操作时淘汰该结果，同时保留已发布的关系。

使用 Qwen3 4B 与现有 llama.cpp AVX2 伴随程序在双 CPU 线程下的离线守护进程运行，在 9.7 秒内返回了韩语正式系词与疑问词尾的用法对照，并在 11.2 秒内返回了日语主题助词与系词的用法对照。返回的候选打开了精确原句 `무엇을 읽습니까?` 和 `吾輩は猫である。`。这些运行验证了两个测试夹具的依据与导航功能；评估期间通用 CPU 伴随程序在日语测试夹具上达到了推理超时上限。

Linux Web 和 Flutter `--studied-elements` 运行还从 `ここ` 依次跳转至 `そこ` 和 `あそこ`。它们验证了精确的本地化义项、《Irodori》课程出处、可用的离线发音、另一已学片段中的原句，以及返回至已筛选列表。Rust 测试验证了两部参考词典中的全部三组指示词家族、对旧版词典表的兼容性检查，以及已证实词典单词的共享收藏身份。[《Irodori》地点指示词](https://www.irodori.jpf.go.jp/assets/data/Grammar_all.pdf#page=23)

| 视图 | Web | Flutter |
| --- | --- | --- |
| 相关表达列表 | [宽屏](web-related-list-wide.png) | [宽屏](flutter-related-list-wide.png) |
| 相关结构与出处信息 | [宽屏](web-related-construction-wide.png)与[竖屏](web-related-construction-portrait.png) | [宽屏](flutter-related-construction-wide.png)与[竖屏](flutter-related-construction-portrait.png) |
| 本地语法建议 | [宽屏](web-grammar-suggestions-wide.png)与[竖屏](web-grammar-suggestions-portrait.png) | [宽屏](flutter-grammar-suggestions-wide.png)与[竖屏](flutter-grammar-suggestions-portrait.png) |
| 相关单词与出处信息 | [宽屏](web-related-word-wide.png)与[竖屏](web-related-word-portrait.png) | [宽屏](flutter-related-word-wide.png)与[竖屏](flutter-related-word-portrait.png) |

修订版 16 的 `--published-related-expressions` 运行检查固定表达筛选，沿日语“索取物品”跳转至“请求动作”，并沿韩语能力表达跳转至其否定对应形式，随后在原版本中打开精确原句。两个应用均显示结构与关系出处。“返回”通过所引用的关系回到原要素。Rust 覆盖测试检查了该请求关系的稳定收藏身份、双向链接以及原句选择。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 固定表达 | [宽屏](web-published-fixed-expressions-wide.png)与[竖屏](web-published-fixed-expressions-portrait.png) | [宽屏](flutter-published-fixed-expressions-wide.png)与[竖屏](flutter-published-fixed-expressions-portrait.png) |
| 日语请求动作 | [宽屏](web-published-ja-request-wide.png)与[竖屏](web-published-ja-request-portrait.png) | [宽屏](flutter-published-ja-request-wide.png)与[竖屏](flutter-published-ja-request-portrait.png) |
| 日语原句 | [宽屏](web-published-ja-request-source-wide.png)与[竖屏](web-published-ja-request-source-portrait.png) | [宽屏](flutter-published-ja-request-source-wide.png)与[竖屏](flutter-published-ja-request-source-portrait.png) |
| 韩语不能表达 | [宽屏](web-published-ko-ability-wide.png)与[竖屏](web-published-ko-ability-portrait.png) | [宽屏](flutter-published-ko-ability-wide.png)与[竖屏](flutter-published-ko-ability-portrait.png) |
| 韩语原句 | [宽屏](web-published-ko-ability-source-wide.png)与[竖屏](web-published-ko-ability-source-portrait.png) | [宽屏](flutter-published-ko-ability-source-wide.png)与[竖屏](flutter-published-ko-ability-source-portrait.png) |

## 错词练习

`--mistakes` 运行先打开空的错词练习，随后输入一个错误按键、重练整篇课文，再从归档的观测记录重新打开错词练习。在两种宽度下，选择来源均直接打开被观测到的句子及其邻句。按 Esc 和“返回”均保留了草稿答案与提示。该运行验证了错误回答与正确回答两种情况，且练习检查点与近期活动记录保持不变。

在干净重练后，“我的练习”显示了完成日期。全语种错词练习包含来自两篇不同课文的单词，而从已完成课文的回顾中重新进入则仅提供该篇课文的早期错词。另一次 Chromium 运行禁用了原生 dialog API，以测试旧版 WebView 使用的来源面板与焦点恢复机制。[WebKit dialog 可用性](https://webkit.org/blog/12445/new-webkit-features-in-safari-15-4/)

原生回归测试还从《猫事务所》首个内置版本的单句片段中打开了一条错词。两个客户端在竖屏和宽屏下均显示该版本中的前句和后句，按 Esc 可将键盘焦点恢复到原句行；请求不可用的版本则显示保留摘录。备份回归测试在恢复练习记录后仍能解析相同的上下文。

从“我的练习”“课文回顾”和“本段已完成”通过键盘进入错词练习时，在练习加载前焦点即置于“返回”按钮。返回后会将焦点恢复至此前滚动位置处的起始操作项。在原句对话框中，底部“返回”按钮在请求解析期间保持聚焦，且在正文滚动时保持可见。这些检查在两个原生客户端的 390 像素与 1320 像素宽度下运行。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 错词与输入提示 | [宽屏](web-mistakes-wide.png)与[竖屏](web-mistakes-portrait.png) | [宽屏](flutter-mistakes-wide.png)与[竖屏](flutter-mistakes-portrait.png) |
| 被观测原句 | [宽屏](web-mistake-source-wide.png)与[竖屏](web-mistake-source-portrait.png) | [宽屏](flutter-mistake-source-wide.png)与[竖屏](flutter-mistake-source-portrait.png) |
| 被观测原句及超出所选片段的邻句 | [宽屏](web-mistake-portion-source-wide.png)与[竖屏](web-mistake-portion-source-portrait.png) | [宽屏](flutter-mistake-portion-source-wide.png)与[竖屏](flutter-mistake-portion-source-portrait.png) |

## 输入与解析设置

两个 Linux 客户端均验证了已提交的日语输入法输入、偏好设置变更后继续先前固定的尝试、独立的解析可见性开关，以及粘贴导入后带有 Shift 组合的韩语两套式输入。日语检查向应用发送组合输入事件；韩语检查则通过 WebDriver 输入按键。

在 Chromium 中，两个响应式前端均在“设置”之上打开了日语输入方式选择器，并用 Esc 关闭。选择“日语输入法”后，原有的罗马音直输练习仍保留其已保存的 `wag` 前缀；新开始《Irodori》问候课则采用了新的日语输入法计划。

Chromium 在两种布局下的检查均从“课文解读”依次进入“参考语言”和“资源”，并在起始行恢复了键盘焦点。将参考语言编辑器改为英语时，“设置”仍保持韩语，包括取消操作后以及保存英语覆盖设置后均如此。“资源”通过“存储管理”返回到了正确的调用方。竖屏“设置”视图在从“课文解读”返回后保持了滚动位置。从日语片段打开参考语言编辑器时，编辑器选中了日语，而“设置”中仍保持选中韩语。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 日语输入方式选择器 | [竖屏](web-japanese-input-portrait.png)、[宽屏](web-japanese-input-wide.png) | [竖屏](flutter-japanese-input-portrait.png)、[宽屏](flutter-japanese-input-wide.png) |
| 解析设置 | [竖屏](web-analysis-settings-portrait.png)、[宽屏](web-analysis-settings-wide.png) | [竖屏](flutter-analysis-settings-portrait.png)、[宽屏](flutter-analysis-settings-wide.png) |
| 韩语练习 | [竖屏](web-korean-study-portrait.png)、[宽屏](web-korean-study-wide.png) | [竖屏](flutter-korean-study-portrait.png)、[宽屏](flutter-korean-study-wide.png) |

## 课文版本与练习历史

`--article-revisions` 检查导入一段课文、提交部分单词输入、保存编辑后的新版本，并从“我的练习”继续原有的旧版本。两个客户端均显示近期练习日期并区分出旧版本。随后该检查完成旧版本练习，并验证进入“查看回顾”再返回后的键盘焦点与滚动位置。Rust 检查了版本冲突、重放以及便携恢复后的两个版本。

原生测试还拦截了来自旧版本的查词请求，直至学习者在相同句子和单词位置开始当前版本练习。当被拦截的响应到达时，学习面板中仍保持显示新版本的释义。两个客户端均在竖屏和宽屏下重复了该检查。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 课文版本编辑器 | [竖屏](web-article-revision-portrait.png)、[宽屏](web-article-revision-wide.png) | [竖屏](flutter-article-revision-portrait.png)、[宽屏](flutter-article-revision-wide.png) |
| 练习历史 | [竖屏](web-practice-history-portrait.png)、[宽屏](web-practice-history-wide.png) | [竖屏](flutter-practice-history-portrait.png)、[宽屏](flutter-practice-history-wide.png) |

### 文件编辑原文保真度

在 0.1.5 候选版之后，两个已编译前端均在 Chromium 中通过真实本地守护进程配合基础版发布版本 31 打开了 EPUB 编辑器。保存未修改的标题和正文时，守护进程返回了原版本，保留相同的部分输入 `r`、正文、署名信息以及章节路径。Rust 测试还验证了粘贴文本、TXT 和 Markdown 的规范化无变更保存、并发变更与重放请求，以及保留原始固定单元和全新检查点的仅改标题 EPUB 版本。

在经过编辑的日语测试夹具中，引擎将两处未修改唯一行的读音迁移至其新的字节偏移量，同时丢弃了已修改行以及存在歧义的重复行上的读音。便携恢复复现了原始版本与编辑版本，并拒绝了章节路径不匹配的后续版本。另一项恢复测试覆盖了将已编辑文件版本记录为本地文本的旧归档格式。[版本契约](../../design/architecture/engine-protocol.md#2-article-lookup-and-resource-operations) · [备份存储](../../design/architecture/storage-and-backup.md#2-article-and-parse-records)

### 从已完成课文回顾返回

在两种宽度下的 Linux Chromium 中，同一导入《白鲸》摘录的已完成版本在“我的练习”中并列显示。滚动列表后，通过键盘进入旧版本会打开其原始单句段落，且焦点落在“返回”上；激活“返回”则会回到先前偏移量处旧版本的“查看回顾”按钮。单独完成的片段依然返回其各自所在行。整个回顾过程中两处整篇课文的检查点均保持不变。

原生 `--article-revisions` 运行在 450 像素与 1320 像素宽度的 Web 和 Flutter 上重复了该回顾往返流程。它们通过课文标题与旧版本标识定位获焦操作项、滚动获焦行、检查原句与“返回”焦点，并验证返回后同一行保持在先前位置 2 像素误差范围内。Linux 测试在调整窗口尺寸后于发送按键前恢复窗口焦点；一旦窗口获得焦点，原生 Flutter 诊断测试中的正向和反向遍历均可到达旧版本回顾。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 旧版本回顾中焦点落在“返回” | [宽屏](web-lesson-review-entry-wide.png)与[竖屏](web-lesson-review-entry-portrait.png) | [宽屏](flutter-lesson-review-entry-wide.png)与[竖屏](flutter-lesson-review-entry-portrait.png) |
| 返回后旧版本获得焦点 | [宽屏](web-lesson-review-return-wide.png)与[竖屏](web-lesson-review-return-portrait.png) | [宽屏](flutter-lesson-review-return-wide.png)与[竖屏](flutter-lesson-review-return-portrait.png) |

## 练习继续与保存恢复

来自 `251eab5` 的两个 Linux 安装包通过真实原生 IPC 执行输入，并拦截首条已提交的响应。客户端使用相同的会话 ID、序号、变更 ID、按键和用时重新发送请求；记录到的响应与原响应一致，计入 1 次正确按键。并发保存竞争迫使过期客户端重新打开课文；当并发重启替换了会话后，携带旧 ID 发送的被拦截按键遭到拒绝，队列中的第二个按键也被丢弃。

同一本地配置文件在另一个独立应用进程中从部分输入的 `d` 处继续练习，保留 5 次正确输入、1 次错误以及原会话 ID。最新输入响应在重启后依然有效。从“课文练习完成”页重练会分配新的 ID，重试该重练请求仍只留下一条历史尝试。两个安装包还通过了 `--article-revisions`。Rust 覆盖测试验证了恢复后的备份同时保留了原版本与编辑版本，以及原会话已保存的确认回执。

相同的前端构建在 Chrome 和 Firefox 中完成了本地浏览器模式测试。回环测试在引擎提交后丢弃首次成功的 HTTP 响应；重复请求恢复了相同的检查点，刷新标签页后仍保留部分输入的单词与会话 ID。

日志启动回归测试在回滚模式的学习数据库上持有写入锁。首次向 WAL 模式转换时报告数据库忙，锁释放后同一连接成功启用了 WAL。在同样持有写入锁的情况下，Linux 守护进程打开了该配置文件并在锁释放后返回了完好的检查点。并发守护进程回归测试在两个进程中打开同一个全新共享配置文件，向双方发送相同的打字变更请求，且双方均收到包含 1 次正确按键的相同确认回执；重新启动后恢复了该回执并拒绝了过期的写入者。另外 12 个全新配置文件通过了双进程启动与重复输入场景测试。

### 批量练习保存

来自 `d350d32` 的两个 Linux 安装包将一段 7 次按键的日语连续输入分两批保存，其中 5 次输入被接受，2 次错误归入当前单词。丢弃真实原生响应后，重试发送了相同的计划 ID、游标、增量与变更 ID，并收到原有确认回执。批量请求携带的是经评估的状态变更，而非原始按键事件。

“跳过单词”会等待挂起的批次提交后再影响后续输入；下一句则会开启独立批次。在新进程中重新打开后保留了部分输入的 `s`、会话与计划 ID 以及最近一次确认回执。“返回我的练习”会等待待处理的部分输入 `d` 完成保存。跨句边界延迟响应时，后续输入的有效用时仍正确归入后一句。两个安装包均通过了快捷键以及日语输入法和韩语两套式输入检查。

两个已编译界面在 Chrome 和 Firefox 中通过本地 HTTP 桥接重复了丢弃响应测试。Rust 回归测试验证了拒绝非法的游标和计划声明、规范化 UTF-8 输入法边界、重启与备份重放，以及编辑后源版本的独立计划。

| 练习状态 | Web | Flutter |
| --- | --- | --- |
| 批量恢复后的部分输入 | [宽屏](web-practice-save-recovery-wide.png) | [宽屏](flutter-practice-save-recovery-wide.png) |
| 原生重启后的部分输入 | [竖屏](web-practice-session-resumed-portrait.png) | [竖屏](flutter-practice-session-resumed-portrait.png) |

### 命名会话与精确继续

来自 `673d01e` 的 Web 和 Flutter Linux 安装包在打开新课文时调用 `beginPractice`，在重启后打开“继续学习”时调用 `resumePractice`。两个界面在新应用进程中均保留了相同的会话与计划 ID 以及部分输入 `ne` 游标。“重练课文”会创建一次新的运行记录，将已完成的游标保留在原 ID 下，并拒绝来自过期版本的替换请求。在每个原生前端中还测试了丢弃并重放已提交的重启确认回执；重试后运行计数与当前运行 ID 保持不变。

原生生命周期检查将同一篇文章分三次会话分页学习，筛选已完成与已放弃的运行，在编辑后继续旧文本，并从共同的课文解析中区分两个已接受范围。备份回归测试恢复了命名启动回执与一条空的已归档运行记录。另一项历史格式回归检查了规范化后继续游标与会话摘要的一致性。Chrome 和 Firefox 在丢失回环响应后验证了精确的创建重放，并在刷新后按 ID 打开了同一会话。

| 练习状态 | Web | Flutter |
| --- | --- | --- |
| 新接受的命名片段 | [宽屏](web-named-portion-wide.png) | [宽屏](flutter-named-portion-wide.png) |
| 进程重启后的命名会话 | [竖屏](web-named-session-portrait.png) | [竖屏](flutter-named-session-portrait.png) |

### 暂停练习与精确续接

来自 `fad6533` 的两个 Linux 0.1.4 安装包在处理“返回”前会先保存缓冲的罗马音按键。当暂停确认回执丢失时，两个前端均重放相同的变更并恢复已保存的版本，同时不会重复计入用时。“我的练习”在新应用进程中提供“继续”操作。“继续”恢复了相同的版本、计划、会话 ID 与部分输入 `ne` 游标，且切换过程用时为零。在没有缓冲按键的情况下第二次暂停时保存了剩余有效用时；离开已完成的回顾页面则保留已完成状态。

测试还隐藏并恢复了真实的 X11 窗口。窗口恢复后输入的第一个有效按键重新激活了同一会话，且未将窗口隐藏期间计入用时。另一项运行在隐藏应用前先将焦点移至另一个可见窗口，从而排除了失焦时间；它成功恢复了状态不确定的暂停投递，同时保留了新入队的按键。Chrome 和 Firefox 使用两个已编译前端在丢弃回环响应及两次操作之间刷新页面的情况下验证了精确的暂停与继续重放。守护进程测试涵盖已暂停状态筛选、进程重启后的精确变更重放，以及已暂停状态的备份恢复。

#### 页面跳转期间的延迟打字确认

`--overview-entry` 回归测试打开固定的日语段落，从 `wa` 处继续，并在输入 `a` 及选择“设置”的同时拦截首次成功的 `wag` 保存响应。两个原始 RC4 前端在 1 秒后离开学习页，此时仅提交了 `wag`、计入 3 次正确输入且会话仍处于活跃状态；重新构建的客户端在 1.25 秒拦截期间始终留在学习页。释放响应后，引擎依次记录 `wag`、`waga`，随后记录仅更新状态的暂停请求。该检查确认了连续递增的版本号、每次打字保存计入 1 次正确输入、未变的会话与计划 ID、0 次新增错误，以及精确暂停于 `waga` 的检查点。

两个重新构建的前端在 Chromium 中配合 RC4 守护进程与基础版 r33 通过了完整的概览流程。延迟保存回归测试采用宽屏导航；同一套完整流程也检查了现有的竖屏与短篇概览布局。Web 运行使用 Chromium 的 `--hide-scrollbars` 选项以适配既有的紧凑操作栏宽度断言。物理设备导航与操作系统挂起仍需单独验证。

| 练习状态 | Web | Flutter |
| --- | --- | --- |
| 点击“返回”后的“我的练习” | [宽屏](web-practice-paused-wide.png) | [宽屏](flutter-practice-paused-wide.png) |
| 在新应用进程中点击“继续”后的部分输入 | [竖屏](web-practice-continued-portrait.png) | [竖屏](flutter-practice-continued-portrait.png) |

`--long-works` 冒烟模式也通过了两个安装包测试。它在宽屏“发现”中点击“预览”，打开学习片段选择器，并验证两部青空文库作品在暂停与继续后仍保持精确打字位置。录制运行器确认已接受片段解析仅接收所选中的那一句。测试随后完成该片段，并检查覆盖率及下一起始句。

### 以往练习与精确归档回顾

来自 `0138e14` 的两个 Linux 0.1.4 安装包在重启后按 ID 打开了已完成及未完成的归档会话。测试在同篇课文的两次尝试中记录了不同的错误，保存了一个新的文本版本，并重新打开了最初的两次尝试。各自的“错词”筛选展示了对应已保存的错词，且在回顾中进行打字和快捷键操作后，当前运行仍保持相同的检查点。测试还打开了一段长文已归档片段的非零句子范围，并验证了原始标题、范围和正文段落。

在竖屏布局下，两个前端加载了包含 21 条记录的归档列表第二页，并在从回顾返回后回到先前滚动位置处已展开的列表。Flutter 向辅助技术暴露了带名称的“查看回顾”操作。补充的 Flutter 运行测试了首页为空但带有续页游标的情况，并在学习者进入当前练习后丢弃了延迟抵达的归档响应。Chrome 和 Firefox 通过回环启动器使用两个已编译前端验证了归档回顾与“返回”流程。

原生 `--word-metadata` 运行将重练已完成尝试的时间延迟到下一秒。两个前端均在归档列表及其回顾中显示了已保存的重练时间。在竖屏和宽屏下，按 Enter 打开该记录会将焦点置于回顾顶部的“返回”按钮；在“返回”上按 Enter 则会恢复同一记录的“查看回顾”按钮与滚动位置。守护进程回归测试验证了按归档时间分页、不含生命周期元数据的早期行记录，以及已完成运行的原始结束时间。

| 练习状态 | Web | Flutter |
| --- | --- | --- |
| 从回顾返回后展开的“以往练习” | [宽屏](web-archived-practice-wide.png) | [宽屏](flutter-archived-practice-wide.png) |
| 未完成归档尝试的“错词” | [宽屏](web-archived-practice-mistyped-wide.png) | [宽屏](flutter-archived-practice-mistyped-wide.png) |
| 从回顾返回后的归档第二页 | [竖屏](web-archived-practice-page-portrait.png) | [竖屏](flutter-archived-practice-page-portrait.png) |
| 回顾已完成记录后恢复的焦点 | [竖屏](web-archived-practice-keyboard-portrait.png)、[宽屏](web-archived-practice-keyboard-wide.png) | [竖屏](flutter-archived-practice-keyboard-portrait.png)、[宽屏](flutter-archived-practice-keyboard-wide.png) |

### 实时打字统计与回顾汇总

来自 `d1c992e` 的 Linux 0.1.4 安装包在首次输入前将速度与准确率显示为不可用；仅包含拒绝输入的尝试显示 0% 准确率；1 秒后保存一个有效罗马音前缀时显示 100% 准确率且速度仍为不可用；完成一个目标后则启用 CPM 显示。原生键盘测试针对已确认的输入覆盖范围检查了重试、重打、显式跳过以及自动跳过标点。

两个前端在重启后仍保留所选的 WPM 单位和统计显示开关。竖屏将统计组放置在计时器与句子进度之间；“专注模式”会隐藏该统计组并在退出时恢复。回顾页面中的六项指标分别使用已保存运行的节奏、用时、准确率、错误输入与句子进度，并结合固定版本段落的源文本计数。一条已归档的 1 分钟运行显示 2 WPM、90% 准确率、5 个源字符、3 个源单词和 1 个已完成句子；一条目标已完成但用时仅 500 毫秒的已保存运行则将节奏显示为不可用。Chrome 和 Firefox 在两个已编译前端中验证了初始状态与实测状态。补充的 Flutter 检查省略了旧格式响应中的指标字段，并验证显示为不可用值且不残留过期速率。

两个已编译前端在 Chromium 中分别从日语、英语和韩语配置文件打开了专用设置页。切换配置文件时，选择 WPM 并隐藏统计会复用共享的偏好设置；重新启用统计并在刷新后，常规精读中恢复了 WPM 显示。“专注模式”隐藏了统计组，而部分输入的日语尝试仍保留了其检查点。

| 练习状态 | Web | Flutter |
| --- | --- | --- |
| 打字统计设置 | [竖屏](web-typing-statistics-settings-portrait.png)、[宽屏](web-typing-statistics-settings-wide.png) | [竖屏](flutter-typing-statistics-settings-portrait.png)、[宽屏](flutter-typing-statistics-settings-wide.png) |
| 常规精读中的空样本状态 | [宽屏](web-metrics-empty-wide.png) | [宽屏](flutter-metrics-empty-wide.png) |
| 位于用时与句子进度之间的实时 WPM | [竖屏](web-metrics-wpm-portrait.png) | [竖屏](flutter-metrics-wpm-portrait.png) |
| 已保存 1 分钟运行的六项归档指标 | [竖屏](web-metrics-archived-portrait.png) | [竖屏](flutter-metrics-archived-portrait.png) |

## EPUB 章节导入

原生 `--epub` 检查通过每个文件输入控件先发送一个畸形归档，再发送一本 DEFLATE 压缩电子书。它验证了错误恢复、按阅读顺序选择章节、所选可读正文的提取，以及文件名与内部路径的保留。

| 视图 | Web | Flutter |
| --- | --- | --- |
| EPUB 章节选择 | [竖屏](web-epub-chapters-portrait.png)、[宽屏](web-epub-chapters-wide.png) | [竖屏](flutter-epub-chapters-portrait.png)、[宽屏](flutter-epub-chapters-wide.png) |

### EPUB 章节元数据

两个已编译前端在 Chromium 中通过真实本地 Rust 守护进程配合基础版语言包修订版 31 运行了章节导入。遭到拒绝的容器使表单保持可用状态；选择器保留了目录中刻意倒序排列的书脊顺序，显示出版标题，并发送所选的 XHTML 条目。保存的版本采用来自导航目录的章节标题和来自包元数据的作者信息，并保留了精确的可读正文与内部路径。上方截图展示了已验证的浏览器流程。

Chromium 阅读器检查涵盖了 EPUB 3 导航、EPUB 2 NCX、无效的可选导航、含歧义的片段标题、百分号编码路径以及创作者角色。Rust 往返测试在重新打开及将备份恢复到新配置文件后保留了 EPUB 的标题、署名信息、原文注音、固定计划和部分日语输入。[协议](../../design/architecture/engine-protocol.md#2-article-lookup-and-resource-operations)

后续测试使用了标签源自 `alt` 和 `title` 属性的章节链接，并在两个受支持章节之间插入了一个超过 512 字节的 UTF-8 成员路径。两个已编译客户端均按书脊顺序显示了这两个作者标注的标签，将不受支持的成员排除在选择器之外，并通过真实守护进程导入了所选正文与署名信息。

### 原文注音日语读音

原生 `--authored-ruby` 检查将一段《我是猫》的 XHTML 摘录导入到每个前端中。两个客户端在竖屏与宽屏下均将 今日 显示为 こんにち、将 隣家 显示为 となり。该检查验证了提取出的正文及精确的 UTF-8 源码跨度，在 今日 上输入 `kon` 后关闭并重新打开应用，随后以原按键计划和零错误完成同一单元。另一项单独的恢复测试在新配置文件中验证了带注音的版本、计划 ID 与部分检查点。[青空文库版本](https://www.aozora.gr.jp/cards/000148/files/789_14547.html) · 备份测试（`typologue-app: src-tauri/tests/backup.rs`）

| 视图 | Web | Flutter |
| --- | --- | --- |
| 部分输入期间的导入读音 | [竖屏](web-authored-ruby-portrait.png)、[宽屏](web-authored-ruby-wide.png) | [竖屏](flutter-authored-ruby-portrait.png)、[宽屏](flutter-authored-ruby-wide.png) |

### 按读音匹配日语词典义项

配合语言包修订版 24，同一 EPUB 摘录为 今日（こんにち）解析出 JMdict 中的两个义项，简体中文参考语言则解析出对应的两个 Tomoshi 义项。每条结果均携带词典源的原始义项序号以及针对该拼写与读音的 OpenJLPT N3 级别估计。两个客户端在“常规精读”中均显示了这两项义项及其出处估计，同时还能恢复原有的部分输入并无错完成该词。[青空文库版本](https://www.aozora.gr.jp/cards/000148/files/789_14547.html) [JMdict 读音与义项限制](https://www.edrdg.org/jmdict/jmdict_dtd_h.html)

基础版与扩展版语言包均通过了 SQLite 完整性检查。基础版包含 2,318 对 JMdict 与 2,280 对 Tomoshi 的义项与拼写替代读音；扩展版分别包含 18,699 对与 18,110 对。两个语言包在验证内置课程完全一致后均复用了现有的 WAV 音频文件。原生检查涵盖了基础版下的竖屏与宽屏以及扩展版下的宽屏。Web 和 Flutter 也配合基础版修订版 19 通过了单词元数据冒烟检查。

一次串行 Linux 守护进程检查在两种参考语言下将 今日（きょう）解析为带有 N5 估计的单一义项，将 今日（こんにち）解析为带有 N3 估计的两个义项。测试在一轮预热遍历后对 8 轮随机打乱顺序的遍历进行了计时，请求覆盖每个不同已索引拼写形式及对照轨道的一个内置课程地址加上四条特定读音请求。基础版 984 次查询的最大耗时为 2.655 ms；扩展版 1,008 次查询的最大耗时为 3.212 ms。[守护进程计时方法](../phase2-dictionary-linux.md#reproduce)

| 视图 | Web | Flutter |
| --- | --- | --- |
| 常规精读中的义项与考试级别估计 | [竖屏](web-japanese-reading-senses-portrait.png)、[宽屏](web-japanese-reading-senses-wide.png) | [竖屏](flutter-japanese-reading-senses-portrait.png)、[宽屏](flutter-japanese-reading-senses-wide.png) |

### 按需日语输入提示

两个 Linux 前端均使用基础版语言包修订版 17。在 `--authored-ruby` 运行中，两个行内注音选项均处于关闭状态。在两种宽度下，“常规精读”与“专注模式查词”均针对 今日 显示 こんにち 以及固定的 `konnnichi` 输入提示。打开并关闭查词面板后，部分输入检查点保持完好。当学习者输入 `konnnit` 时，提示切换为 `konnniti`，最后输入 `i` 即以零错误完成该词。`--input-profile` 运行仅关闭了行内罗马音，并验证在默认偏好改为“罗马音直接输入”后，单词面板仍保留 吾輩 的日语输入法输入方案。单独的 `--focus-mode` 运行检查了重试、关闭查词、单词音频播放以及返回“常规精读”。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 常规精读单词面板 | [竖屏](web-word-input-study-portrait.png)、[宽屏](web-word-input-study-wide.png) | [竖屏](flutter-word-input-study-portrait.png)、[宽屏](flutter-word-input-study-wide.png) |
| 专注模式查词 | [竖屏](web-word-input-focus-portrait.png)、[宽屏](web-word-input-focus-wide.png) | [竖屏](flutter-word-input-focus-portrait.png)、[宽屏](flutter-word-input-focus-wide.png) |
### 可选归档清理

两个 Linux 客户端都通过原生文件选择器打开了一个临时测试归档包。启用清理选项后取消操作会保留该文件。确认完成校验的安装后，符合条件的原文件被移至桌面回收站并显示清理结果状态。普通导入则会保留该文件。一项 Web 原生检查还在预览确认后替换了所选路径上的文件，并验证了安装顺利完成且替换后的文件与原归档包均得以保留。

与 macOS 共用该清理路径后，两个 Linux 前端分别使用已修改的归档包和未修改的归档包重复执行了韩语对话导入测试。已修改的归档包保留在原位，而经过校验的归档包则逐字节无误地进入了隔离的回收站。macOS 绑定通过了 arm64 Rust 壳层的交叉检查。原生桥接代码在 arm64 和 x86_64 上均完成编译与链接。macOS 上的交互式文件选择器与访达废纸篓检查仍待完成。[macOS 废纸篓 API](https://developer.apple.com/documentation/foundation/filemanager/trashitem%28at%3Aresultingitemurl%3A%29?language=objc)

在加入 Windows 支持后，两个 Linux 前端复现了上述原文件处理结果。Windows x64 壳层与测试源码通过了交叉检查。Windows 测试涵盖了不带回收标志的回收回调、符合条件的源文件，以及大小和时间戳相同但文件 ID 不同的替换文件场景。Windows 宿主机检查仍需覆盖原生文件选择器，并确认资源管理器可以还原已回收的测试归档包，以及不支持回收站的卷会保留源文件。[Windows 回收操作标志](https://learn.microsoft.com/en-us/windows/win32/api/shobjidl_core/nf-shobjidl_core-ifileoperation-setoperationflags) · [Windows 文件标识](https://learn.microsoft.com/en-us/windows/win32/api/winbase/ns-winbase-file_id_info)

| 视图 | Web | Flutter |
| --- | --- | --- |
| 清理选项 | [竖屏](web-pack-trash-review-portrait.png)、[宽屏](web-pack-trash-review-wide.png) | [竖屏](flutter-pack-trash-review-portrait.png)、[宽屏](flutter-pack-trash-review-wide.png) |
| 清理结果 | [竖屏](web-pack-trash-result-portrait.png) | [竖屏](flutter-pack-trash-result-portrait.png) |

## 词典分类

两个 Linux 前端打开了第 5 版入门语言包，完成了一篇导入的日语课文，并组合使用了“名词”和“人名”筛选条件。所选词义及其关联的原句在两种布局下均保持可用。单词详情展示了分类标签、Tomoshi 来源及其导出版本。Rust 回归测试验证了可选分类信息仍准确附着在对应的来源与词义上，同时保留了旧版查词行为。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 分类筛选 | [宽屏](web-classification-wide.png)与[竖屏](web-classification-portrait.png) | [宽屏](flutter-classification-wide.png)与[竖屏](flutter-classification-portrait.png) |
| 单词来源与版本 | [竖屏](web-classification-evidence.png) | [竖屏](flutter-classification-evidence.png) |

### 英语词义分类与词形变化

原生 `--english-dictionary` 测试使用了 VOA Learning English 第 1 级第 2 课中的两行对话。两个基于第 20 版语言包的客户端都在回顾筛选中显示了名词 `friend`，并在单词详情中显示了其引用词形 `friends`。引擎测试验证了 `go` 的独立名词与动词词义、精确的“语言要素”筛选、不区分大小写的词形匹配以及 `went` 的来源定位信息。收藏 `friend` 后保留了 ECDICT 版本与原始 `n.` 标签。名词和动词收藏筛选分别返回了对应的词条归属，且练习检查点保持完全一致。内置对话来源（`typologue-resources: README.md#beginner-english-dialogues`）· [固定的 ECDICT 格式](https://raw.githubusercontent.com/skywind3000/ECDICT/39cfb9672c0906b63569e0453c2e6abfb9ab182a/README.md)

重建后的入门包保留了第 19 版中的所有 150 个 ECDICT 词条、词目、读音和释义，为其中 122 个词条标注了分类，并为 40 个词条附加了词形集合。完整编译器输出为 829,079 个英语词义中的 211,558 个标注了分类，并为 35,243 个词义附加了词形集合。两个 SQLite 文件均通过了 `quick_check`。宽屏原生检查还在完整词典和语料库与通用第 20 版入门包负载合并的情况下运行通过。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 英语名词筛选 | [宽屏](web-english-nouns-wide.png)与[竖屏](web-english-nouns-portrait.png) | [宽屏](flutter-english-nouns-wide.png)与[竖屏](flutter-english-nouns-portrait.png) |
| 英语词形变化与来源 | [宽屏](web-english-inflection-wide.png)与[竖屏](web-english-inflection-portrait.png) | [宽屏](flutter-english-inflection-wide.png)与[竖屏](flutter-english-inflection-portrait.png) |

### 英语考试等级估算

在第 21 版语言包中，原生 `--english-dictionary` 检查在“单词回顾”和“语言要素”中组合使用了名词与 IELTS 筛选条件。原始 VOA 课文选段在这两个筛选条件组合下都能筛出 `go` 的名词词义。“收藏”页按相同考试等级筛选已保存的词义，并展示 ECDICT 版本以及原始的 `tag=ielts (go)` 来源定位。引擎检查覆盖了两种“语言要素”范围，验证了名词和动词词义共享词目的考试等级归属，并确认当请求相同标签但不同状态时不会返回匹配项。使用第 19 版语言包时，“收藏”页仍可正常加载并筛选单词。VOA 对话来源（`typologue-resources: README.md#beginner-english-dialogues`）

入门包包含 62 个 ECDICT 词目的 146 条考试等级归属。扩展词典包含 14,942 个词目的 38,855 条考试等级归属，涵盖了全部 8 种已发布的标签类型。两张数据表均与固定的 CSV 一致，且两个 SQLite 数据库均通过了 `quick_check`。除入门包的两种布局外，两个原生前端在加载扩展包时也通过了宽屏检查。在比对课文数据一致后，扩展包构建复用了入门包构建生成的合成语音负载。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 单词回顾 | [宽屏](web-english-exam-review-wide.png)与[竖屏](web-english-exam-review-portrait.png) | [宽屏](flutter-english-exam-review-wide.png)与[竖屏](flutter-english-exam-review-portrait.png) |
| 语言要素 | [宽屏](web-english-exam-elements-wide.png)与[竖屏](web-english-exam-elements-portrait.png) | [宽屏](flutter-english-exam-elements-wide.png)与[竖屏](flutter-english-exam-elements-portrait.png) |
| 收藏 | [宽屏](web-english-exam-favorites-wide.png)与[竖屏](web-english-exam-favorites-portrait.png) | [宽屏](flutter-english-exam-favorites-wide.png)与[竖屏](flutter-english-exam-favorites-portrait.png) |

### 美式英语发音

两个原生 Linux 客户端均在单词详情中为 `friend` 显示原有的 ECDICT 读音与词形变化，并单独展示一张 CMUdict 卡片。已收藏的 `go` 词义也显示了其 CMUdict 来源引用。`--english-dictionary` 引擎检查保留了 `your` 的两个已发布变体，将 `Go` 和 `go` 匹配到同一拼写依据，并测试了未匹配的种子拼写与不存在的词义。VOA 对话来源（`typologue-resources: README.md#beginner-english-dialogues`）· [CMUdict](https://github.com/cmusphinx/cmudict)

入门包包含 77 个词目的 105 条发音记录。扩展包包含 83,509 个词目的 90,594 条发音记录。两个数据库均通过了 SQLite 的 `quick_check`，且每条存储的音素序列和行号均与固定来源一致。两个客户端还通过了基于扩展包的宽屏检查以及基于第 19 版语言包的单词元数据检查。两次语言包构建在比对课文数据一致后均复用了现有朗读录音。

| 界面 | Web | Flutter |
| --- | --- | --- |
| 单词详情发音 | [宽屏](web-cmudict-detail-wide.png)与[竖屏](web-cmudict-detail-portrait.png) | [宽屏](flutter-cmudict-detail-wide.png)与[竖屏](flutter-cmudict-detail-portrait.png) |
| 已收藏单词发音 | [宽屏](web-cmudict-favorite-wide.png)与[竖屏](web-cmudict-favorite-portrait.png) | [宽屏](flutter-cmudict-favorite-wide.png)与[竖屏](flutter-cmudict-favorite-portrait.png) |

### Princeton WordNet 英文释义与词汇关系

在第 25 版语言包中，原生 `--wordnet` 检查从 VOA 第 2 课打开了 `friend`。两个前端均显示了原有的 ECDICT 释义以及 5 条独立来源的英文释义。打开第一条 WordNet 词义会显示来源键 `friend%1:18:00::`。点击跳转至 `friendship` 会精确解析目标词条并引用 `data.noun 10132360 pointer 3`。该检查随后逐级返回两层单词详情，分别保存独立的 ECDICT 与 WordNet 收藏项，并验证原有的练习检查点保持不变。引擎断言还检查了 `here`/`there` 的精确反义关系以及 `hello`/`hullo` 的同义词集归属。VOA 对话来源（`typologue-resources: README.md#beginner-english-dialogues`）[WordNet 文件与关系格式](https://wordnet.princeton.edu/documentation/wndb5wn)

入门包包含 1,188 条 WordNet 词义。扩展包包含全部 207,235 个已发布的词义键。两个语言包均通过了 SQLite 完整性与外键检查，并附带了发布方的 3.1 版许可声明。编译器在比对课文数据并校验现有 WAV 与 MP3 校验和后复用了已有录音。入门包检查在竖屏和宽屏下运行；扩展包检查在宽屏下运行。两个原生构建还通过了从应用安装包内加载第 25 版语言包的检查。

内置的 SQLite 3.50.2 查询规划器对英文释义查询使用复合拼写索引，对词汇关联查询使用源词义键。一次 Linux 守护进程运行对每个语言包分别计时了 160 次覆盖释义、不规则变化词形和精确邻接词的热请求。入门包的中位数为 1.483 ms，p95 为 2.467 ms，最大值为 5.039 ms。扩展包的中位数为 1.504 ms，p95 为 2.434 ms，最大值为 5.768 ms。原生单词元数据检查也通过了第 19 版入门包的测试。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 英文释义 | [竖屏](web-wordnet-definitions-portrait.png)、[宽屏](web-wordnet-definitions-wide.png) | [竖屏](flutter-wordnet-definitions-portrait.png)、[宽屏](flutter-wordnet-definitions-wide.png) |
| WordNet 词义与派生词 | [竖屏](web-wordnet-sense-portrait.png)、[宽屏](web-wordnet-sense-wide.png) | [竖屏](flutter-wordnet-sense-portrait.png)、[宽屏](flutter-wordnet-sense-wide.png) |

## 韩语词典查询

`--krdict` 检查使用第 6 版入门包打开了一个粘贴导入的韩语句子。两个 Linux 前端在宽屏下均显示了来源的简体中文释义。切换参考语言后保留了已保存的输入状态，并在竖屏下显示了带有来源和版本的英文释义。核心测试还验证了日语释义、发布方标注的读音，以及书写形式与活用形式之间稳定的词义标识。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 简体中文参考 | [宽屏](web-krdict-wide.png) | [宽屏](flutter-krdict-wide.png) |
| 英文参考 | [竖屏](web-krdict-portrait.png) | [竖屏](flutter-krdict-portrait.png) |

## 内置韩语对话

原生 `--korean-pilot` 检查在两个客户端中从韩语练习库打开了原始入门对话。该检查验证了三份参考译文，并在宽屏与竖屏下通过键盘输入完成了全部四句对话。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 韩语对话练习 | [竖屏](web-korean-pilot-portrait.png)、[宽屏](web-korean-pilot-wide.png) | [竖屏](flutter-korean-pilot-portrait.png)、[宽屏](flutter-korean-pilot-wide.png) |

## 内置英语对话

Linux 回环检查在 Web 和 Flutter 中从课程来源筛选打开了第 18 版语言包中的两篇 VOA 对话。课文概览在竖屏和宽屏下均展示了开头的说话人轮次。两段发布方录音均能在浏览器中开始播放，返回“发现”页后播放停止。引擎回归测试验证了 17 句与 23 句的句子记录、原始 MP3 字节、合成单句 WAV、公寓编号输入按键，以及切换语言包后原有的练习检查点。验证命令与来源审阅（`typologue-resources: README.md#beginner-english-dialogues`）

| 视图 | Web | Flutter |
| --- | --- | --- |
| 对话概览 | [竖屏](web-voa-dialogue-portrait.png)、[宽屏](web-voa-dialogue-wide.png) | [竖屏](flutter-voa-dialogue-portrait.png)、[宽屏](flutter-voa-dialogue-wide.png) |

Qwen2.5 0.5B 准确复述了两条人工编写的语法笔记。在分别导入的两段七句选段上，第一段的摘要仅保留了一句问候且中文译文未通过校验，另一段则未生成通过校验的摘要。在此次 Linux CPU 测试中，Qwen3 4B 在首个导入的十句选段上发生超时。内置参考译文与这些模型生成输出是分开审阅的。

对于第 3 课，第 29 版入门包和扩展包均通过了清单哈希与 SQLite 检查。原有的 7 课与第 28 版完全一致，其 241 个语音文件也与上一版语言包哈希相符。引擎按发布方的原始 MP3 播放了第 3 课课文，并返回了其合成单句音频片段。一个测试档案在第 28 版下完成了第 2 课，并在第 29 版下恢复了该完成状态。在第 3 课中输入第一个电话号码、保留部分后缀后重启并继续输入，均恢复了相同的输入计划与检查点。原文脚本、录音核查与引擎测试（`typologue-resources: README.md#beginner-english-dialogues`）

完整的 49 句课文显示了其人工编写的摘要与中文参考译文。整课篇幅超出了四分块的生成概览预算。在一个全新的 Linux 守护进程档案中，使用双 AVX2 CPU 线程的 Qwen3 4B 在 63.8 秒内为单独导入的打错电话对话片段生成了摘要和译文。其引用的 5 行原句涵盖了询问、更正和 Anna 的回应。英文和中文摘要均保留了两个电话号码，且重启后返回了相同的缓存结果。另一项独立的单句导入测试为更正句生成了可用的中文译文。对原课文的语境分析为 `wrong` 选择了恰当词义并说明了其形容词用法，但错误地将 `you` 识别为指代说话人。[概览预算](../../design/subsystems/local-analysis.md#4-scheduling-and-lifecycle)

后续测试将打错电话的句子发送至同一 Qwen3 4B 运行时。两个版本的提示词均产生了同类人称错误。引擎保留了精确的 ECDICT 词义 `you:1` 并过滤掉了该生成笔记，同时发布了 `number` 的语境笔记，其中准确说明了其指代电话号码。重启后从磁盘读取了相同的过滤结果。另一项回归测试向早期缓存中预置了一条错误的代词笔记和一条有效的动词笔记，分别验证了新一轮生成期间的缓存读取、生成后的存储结果，以及不触发新模型请求的重新打开过程。原生 Web 和 Flutter 语境词义检查在两种布局的精读页与单词详情中均验证了一条有效的动词笔记。[语境卡片绑定](../../design/architecture/engine-protocol.md#51-draft-contextual-card-binding)

对于第 4 课，第 30 版入门包和扩展包均通过了负载哈希与 SQLite 检查。此前的 8 课及全部 436 个原有语音文件均与第 29 版一致。两个新包均包含相同的 37 个练习句子与原始 MP3。一个离线档案在第 29 版上完成了第 3 课，在第 30 版上打开了第 4 课，并在再次重启后恢复了第 4 课的部分输入。同一档案中已完成的课程及早期选段仍可正常访问。缺失、嵌套或自引用的“发现”分组均在加载语言包前被拒绝。来源与录音核查（`typologue-resources: README.md#beginner-english-dialogues`）

双线程 Qwen3 4B AVX2 运行在离线状态下用时 163.2 秒处理了完整的内置对话。它为四个原文分块保存了笔记，合并了三条笔记，并提交了最终的英文摘要和简体中文译文。输出保留了 Anna 抵达 D.C. 和邀请喝咖啡的情节，但遗漏了寻找钢笔的核心情节，且未为城市规模引用原句。中文译文将刚到 D.C. 转述为第一次来这里。最终结果、引用句序号和输入检查点在重新打开后均得以保留。编撰资料与模型生成输出分别接受了审阅。

英文摘要汇总的后续测试在空缓存状态下对第 4 课运行同一模型，用时 77.4 秒。该次运行保留了以找笔收尾的对话结局，保存了四条原文笔记，并在最终步骤读取了原始对话语句。英文摘要和简体中文译文均表明 Anna 确认自己有笔并提议去喝咖啡。两条引用指向已发布对话中的第 36 句和第 37 句。重新打开后返回了相同的文本、引用与译文，以及相同的输入检查点。[英文概览与依据规则](../../design/subsystems/local-analysis.md#4-scheduling-and-lifecycle)

### 精读与回顾中的说话人轮次

原生 Linux `--dialogue-turns` 检查在 430 和 1320 像素宽度下打开了 VOA 第 1 课。Pete 的第一个发言轮次跨越两句话。在“常规精读”、“专注模式”以及完成后的课文回顾中，Anna 的名字均显示在其回复之前。当前句检查器与高亮的原句中也各自显示了 Anna 的名字。该检查以零错误输入完整篇对话，并验证打开和关闭原句视图后检查点保持不变，同时验证了 Web 端课文在两种布局下均能在可用宽度内正常换行。

引擎回归测试验证了课文、收藏集和错词原句响应中记录的说话人以及高亮片段。发布方的原始录音仍以同一份 MP3 文件形式提供。引擎测试与录音出处（`typologue-resources: README.md#beginner-english-dialogues`）

| 视图 | Web | Flutter |
| --- | --- | --- |
| 常规精读 | [竖屏](web-dialogue-study-portrait.png)、[宽屏](web-dialogue-study-wide.png) | [竖屏](flutter-dialogue-study-portrait.png)、[宽屏](flutter-dialogue-study-wide.png) |
| 专注模式 | [竖屏](web-dialogue-focus-portrait.png)、[宽屏](web-dialogue-focus-wide.png) | [竖屏](flutter-dialogue-focus-portrait.png)、[宽屏](flutter-dialogue-focus-wide.png) |
| 高亮原句 | [竖屏](web-dialogue-source-portrait.png)、[宽屏](web-dialogue-source-wide.png) | [竖屏](flutter-dialogue-source-portrait.png)、[宽屏](flutter-dialogue-source-wide.png) |
| 完成课文回顾 | [竖屏](web-dialogue-review-portrait.png)、[宽屏](web-dialogue-review-wide.png) | [竖屏](flutter-dialogue-review-portrait.png)、[宽屏](flutter-dialogue-review-wide.png) |

### 基于 r33 的 VOA 第 5 课

分别构建的入门版与扩展版 r33 通过了全部 779 项和 780 项负载检查。引擎回归测试通过了两个版本的语言包。全部五份发布方 MP3 均与随附字节完全一致，单句合成朗读保留了其独立的 WAV 来源，且新的第 5 课检查点在应用重新打开后依然保留，同时未改变此前已完成的检查点。

两个 RC3 原生安装包在各自独立的仅回环网络命名空间中通过精确的 r33 入门包覆盖参数运行。“发现”页按顺序列出了连续五课以及早先的选段。在宽屏与竖屏视图中从第 4 课打开第 5 课后，练习会话列表和先前检查点均未发生改变。点击“返回”将焦点恢复到了打开操作按钮。开始第 5 课创建了一个可接受键盘输入的独立会话。两个原生引擎均返回了精确的 970,963 字节发布方 MP3。各客户端中的原生 WebKitGTK 播放器触发了 `playing` 事件、推进了播放进度，并在离开概览页时暂停播放。

课程与来源条款将材料标识为 VOA Learning English。发布音频的独立试听审校与学习者评估仍待进行。[课文文本](https://learningenglish.voanews.com/a/lets-learn-english-lesson-5-where-are-you/3168971.html) · [VOA 录音](https://learningenglish.voanews.com/a/3215124.html) · [复用条款](https://learningenglish.voanews.com/p/6861.html)

| 客户端 | 发现 | 宽屏下一课 | 竖屏下一课 |
| --- | --- | --- | --- |
| Web | [课程顺序](web-voa-course-r33-discover-wide.png) | [课文概览](web-course-next-lesson-5-wide.png) | [课文概览](web-course-next-lesson-5-portrait.png) |
| Flutter | [课程顺序](flutter-voa-course-r33-discover-wide.png) | [课文概览](flutter-course-next-lesson-5-wide.png) | [课文概览](flutter-course-next-lesson-5-portrait.png) |

### 基于 r34 的韩语练习库课程

真实的入门版与扩展版 r34 归档包通过了 779 项和 780 项负载检查以及 SQLite 快速检查。对应的 RC8 浏览器守护进程在 r33 下完成了第一课，并在两个版本的 r34 下分别重新打开了同一档案。新的课文概览保留了早先的检查点，仅在开始练习后才创建独立会话。重启后，两个已完成的检查点在 `ko-zh-CN`、`ko-en` 和 `ko-ja` 下均保持精确一致。原有课程记录、完整作品、数据库以及五份发布方 MP3 均与 r33 一致。每次全新构建都会重新生成 729 个现有合成 WAV 并更新其哈希值。

两个对应的 RC7 编译前端在 1320 × 880 和 430 × 740 分辨率下打开了真实入门版 r34。“发现”页展示了课程顺序。键盘触发打开了下一课概览，“返回”将焦点恢复到了触发操作按钮，两个独立的第二节课会话均以零错误完成了 106 次物理按键输入。三次使用 Shift 的标准韩式两套式（Dubeolsik）输入均正确识别。已安装的 Linux 语音合成了五句新增韩语句子与摘要。语言包检查与归档位于 `app/.artifacts/pack-archives/r34/`。浏览器与语音验证证据位于 `app/.artifacts/korean-course-r34-20261209/`。学习者评估仍待进行。韩语课程与条款（`typologue-resources: README.md#revision-34-korean-library-sequence`）

对应的 RC8 Debian 安装包通过原生 GTK 文件对话框选择了已发布的入门版 r34，测试范围涵盖从导入预览和更新预览中的取消与返回操作。两个客户端均完成了安装、重启，并验证了全部 779 项受管负载及目录中的新课程。回退操作切回了内置 r33，且两个客户端均在取消一次后确认卸载了未激活的 r34 版本。预置的部分韩语检查点全程保持匹配，且原归档包始终保持可用。报告与截图位于 `app/.artifacts/pack-archives/r34/native-rc8/`。

### 基于 r35 的 VOA 第 6 课

两个真实 r35 归档包分别通过了 1,008 项入门版和 1,009 项扩展版负载检查以及 SQLite 完整性检查。两者均新增了相同的 49 个 VOA 练习句子、人工编写的中文参考译文以及四处原文定位语法锚点。1,729,141 字节的源 MP3 与官方音频对象一致。原有课程、完整作品记录及五份发布方 MP3 均与 r34 一致。常规构建重新生成了此前的合成音频片段。对应的 RC9 Web 归档包守护进程使用同一档案将两个版本均从 r34 升级至 r35，并零错误重新打开了 435 次按键的第 5 课与 776 次按键的第 6 课完成记录。只读的课文概览未创建任何练习会话。原文脚本、音频片段与复用条款（`typologue-resources: README.md#revision-35-voa-location-dialogue`）

两个对应的 RC9 Debian 前端均使用已发布的入门包覆盖配置，并在标准竖屏和宽屏尺寸下通过 `--course-next-lesson` 完成了至第 6 课的流程。键盘操作“返回”将焦点恢复至原触发控件，新建会话接收了首个物理按键输入，而早先的会话记录仍保持精确。两个客户端均在私有回环命名空间中离线运行。原生 WebKitGTK 播放了固定 MP3，测得时长为 108.042 秒，推进了播放进度，并在离开概览页时暂停。校验和、守护进程及原生测试记录位于 `app/.artifacts/pack-archives/r35/` 和 `app/.artifacts/voa-lesson-6-20261210/`。独立试听与学习者审阅仍待进行。

两个 RC9 Debian 安装包还从其内置的 r34 运行时调用真实 GTK 文件选择器安装了已发布的入门版 r35。两者均测试了取消并重新打开选择器，以及普通预览和更新预览。安装并重启后，已安装清单与全部 1,008 项负载完全匹配，新课程的只读概览也已可用。两个客户端随后重启切回内置 r34，先取消卸载一次，随后仅移除了未激活的 r35 副本。原归档包保持逐字节一致，初始的 `hell` 检查点、会话及输入计划在引擎和 SQLite 中均保持精确。验证证据位于 `app/.artifacts/pack-archives/r35/native-rc9/`。

### 基于 r36 的日语咖啡馆课程

入门版和扩展版 r36 新增了相同的两篇原创日语咖啡馆对话。其中的 15 个练习句子包含店内饮用的热茶点单与外带的两杯咖啡点单。对应的 RC11 Web 守护进程打开了两个版本。在各自独立的全新档案中，守护进程保留了 3 次按键的《我是猫》部分检查点，并在两条日语路线上分别以 165 次和 145 次按键零错误完成了这两节入门课。同一档案内切换参考语言时，英文与中文路线均保留了共享进度。每节课均保持各自的独立会话。在本地模型分析运行前，四条编撰注释与精确的说话人标签即已立即可用。

两个未修改的 RC11 浏览器归档包在 430 和 1,320 像素宽度下使用了独立校验过的 r36 捆绑包与常规键盘控制。从已完成的茶水对话点击“下一课”打开了咖啡对话的课文概览。1,291,244 字节的合成 WAV 在 Chrome 中正常推进播放，点击“返回”后暂停播放并将焦点恢复至“下一课”。点击“开始练习”创建了独立会话并接收了四个真实按键 `iras`，同时茶水课程保持已完成状态。日语课程来源（`typologue-resources: language-packs/definitions/ja/curriculum/ja-cafe-dialogues.json`）· 归档清单与验证（`app/.artifacts/pack-archives/r36/VERIFICATION.md`）

两个对应的 RC11 Debian 应用也从内置 r35 调用真实 GTK 文件选择器安装了入门版 r36。在选择器、普通预览与更新预览中取消操作后，档案仍停留在 r35。重启激活 r36 后，两个安装目录树均与全部 1,073 条清单记录完全匹配。预览引擎返回的 WAV 与已安装的 1,541,804 字节及 1,291,244 字节合成文件完全一致。应用随后切回内置 r35，并在首次取消后移除了未激活的 r36 版本。暂停中的英语 `hell` 检查点、输入计划、检查点字节、练习记录与原归档包哈希均保持精确。GTK 安装与回退报告（`app/.artifacts/pack-archives/r36/native-rc11/VERIFICATION.md`）

对应的 RC11 守护进程在两篇完整对话上运行了真实的 Qwen3 4B。摘要保留了店内热茶与外带两杯冰咖啡的关键信息。茶水概览省略了明确的数量词。两份摘要均推断饮品已开始制作，而实际对话仅进展到受理点单并请顾客稍候。两份参考译文均忠实对应所生成的摘要，且重新打开时未触发新的推理。真实提示词、输出与固定证据位于 `app/.artifacts/japanese-cafe-r36-20261210/`。

### 基于 r37 的内置日语宽容罗马音规则

入门版和扩展版 r37 内嵌了 `romaji/japanese-romaji.json`（`kind: "romaji"`，5,461 字节，SHA-256 为 `ba02bb3f30105a73526121bd3d3c3855c6bc8731d6eb7e2a3f1656c797273cc8`），同时逐字节保留了 r36 入门版的全部 1,073 项负载和扩展版的全部 1,074 项负载。`app/.artifacts/pack-archives/r37/` 中的两个归档包均通过了 `sha256sum --strict --check SHA256SUMS`。对语言包内全部 563,913 个带按键日语单元的审计确认了 563,649 个符合假名条件的单元，其中假名图直接匹配率达 99.96%，且反向罗马字假名还原处理了全部 222 个 Open JTalk 与编撰读音例外情况，实现了零前缀冲突。

完整的 `npm test` 测试套件通过了 25 项 Node 测试（包括 `typologue-input-preview.js` 对黑本式/训令式/日本式/促音/语境 `n`/组合双字母及批量 `spelling` 的覆盖测试）、Rust 格式检查、全部 Rust 单元测试与集成测试（包括 `romaji::tests` 和 `embedded_japanese_romaji_pack_supports_complete_lenient_typing_and_upgrade`）、TypeScript 类型检查以及 Flutter 分析。真实离线运行的 `typologue-daemon` 验证了从 r36 到 r37 的部分检查点迁移（`いらっしゃいませ` 上的 `ira` -> `ltusyaimase`）、`japanese-cafe-tea` 的完整宽容模式通关（162 键，0 错误）、通过带 `spelling` 的批量 `savePracticeProgress` 完成 `japanese-cafe-coffee`（137 键，0 错误）、《我是猫》（`soseki-i-am-a-cat` rev 3）的 12 个句子（37 个宽容变体单元，725 键，0 错误）、一份经 IPADIC 分词的日语导入课文（`先輩`->`senpai`、`写真`->`syasinn`、`ちっちゃい`->`tittyai`、`喫茶店`->`kissatenn`、`ティッシュ`->`tissyu`、`ファッション`->`fwassyonn`、`ヴァイオリン`->`vaiorinn`，0 错误）、严格模式拒绝（`lenient: false` 省略 `romajiRules` 并对 `写真` 拒绝 `sy`），以及 `expanded-r37` 加载。

编译后的 Web 和 Flutter 浏览器前端均在无头 Chrome 158 中配合真实守护进程与 `starter-r37` 运行，通过真实键盘事件以零错误输入了三个宽容模式句子（`iraltusyaimase`、`sumimasenatatakaiotyawohitotukudasai`、`atatakaiotyadesune`，共 68 个正确按键），实现了实时输入提示动态更新（`iraltusy` -> `iraltusyaimase`），并在页面重载后精确保留了检查点。日语罗马字规则（`typologue-resources: language-packs/definitions/ja/curriculum/japanese-romaji.json`）· 第 37 版语言包（`typologue-resources: README.md#revision-37-embedded-japanese-lenient-romaji-rules`）

### 读音排版与跨前端视觉打磨

在无头 Chrome 158 中针对编译后的 Web 和 Flutter 前端，在宽屏（`1320 x 900`）与竖屏（`390 x 844`）的浅色及深色主题下进行了视觉审查，并修复了两个客户端的读音行排版、布局一致性以及组件边框统一性问题。

两个前端现在会将尾部的中日韩与拉丁标点同前方的读音词元成组（`app/web/src/reading.ts` 中的 `groupTrailingPunctuation` 与 `app/flutter/lib/reading.dart` 中的 `groupTrailingPunctuationWidgets`），以防止行首出现孤立标点；同时折叠纯假名词汇上方空白的振假名与罗马字轨道，使罗马字紧贴正文上方，并将标点基线与当前读音词元对齐至 0 px 偏差。在 Web 端（`app/web/src/style.css`）中，将 `.reading-group` 从 `inline-block` 改为 `inline-flex; align-items: flex-end;` 去除了 `.dialogue-speaker` 下方的内联网格基线撑高，在“常规精读”和“专注模式”中将说话人与罗马字之间的间距从 31-50 px 收紧至 5.81 px，同时保持 Web 按键往返耗时低于 9 ms，且在实时宽容提示切换期间实现 0 px 布局偏移。

布局与控件一致性修复还移除了两个客户端在宽屏“我的练习”上的 790 px 人为宽度上限，在 Flutter 中通过 `IntrinsicHeight` 使“发现”页卡片行高对齐，防止了 Web 端竖屏“专注模式”页眉按钮出现生硬换行，去除了 Web 设置链接行与 Flutter 个人标签页按钮上的双重边框，对齐了两个客户端的设置标签字重与内联语言/外观下拉行，并统一了 Flutter `StudyPalette` 的浅色/深色 `inputDecorationTheme`、`outlinedButtonTheme`、`switchTheme` 以及导入编辑器中的顶部对齐多行标签（`alignLabelWithHint: true`）。完整的 `npm test` 套件在 25 项 Node 测试、Rust 测试、`tsc` 和 `flutter analyze` 中均以零警告通过。

### 继续学习下一课

Linux Chromium 回环检查加载了第 19 版语言包，并在 Web 和 Flutter 中打开了已完成的 VOA 第 1 课。通过键盘触发“下一课”在两种布局下均打开了第 2 课的概览页。打开预览后完整保留了已存储的检查点。点击“返回”恢复了第 1 课的回顾页，并将键盘焦点重新置于“下一课”上。“开始练习”在宽屏下创建了全新会话，并在竖屏下恢复了部分输入的会话。在第 2 课中输入内容时，第 1 课的检查点保持完好。

原生 `--course-next-lesson` 运行使用带有 VOA 课程序列的入门包。测试先挂起第 2 课的预览请求、连续两次触发“下一课”，并在放行响应前切换至单词标签页再切回。最终仅有一个请求到达引擎，且已被覆盖的响应不会关闭当前回顾页。第二个请求允许在预览等待期间滚动页面，而“返回”操作可恢复打开概览页前的滚动位置。两个原生客户端均在底部导航栏上方显示竖屏的开始按钮，在暂停后恢复同一第 2 课会话，并验证了第 1 课的已完成检查点。

同一组运行还使用完整输入完成的第 1 课，在 430 和 1320 像素宽度下验证了回顾页布局。竖屏将“下一课”与“语言要素”并排置于两行指标之前。宽屏将“语言要素”置于标题旁，并将“下一课”置于完成状态下方，其后为单行指标。在两种布局下，使用键盘打开“语言要素”都会将焦点置于“返回”上；返回时则恢复原触发按钮与滚动位置。原生 `--portion-coverage` 运行在长篇作品完成页上验证了相同的键盘交互行为。

在第 29 版语言包中，两个原生前端均在同一个“发现”来源下按发布方顺序列出了三篇入门对话，其后紧跟早先的选段。完成第 2 课后，原有的“下一课”按钮会指向第 3 课。430 和 1320 像素运行测试从预览返回到了原触发控件，并在点击开始后切换至独立的第 3 课会话。首个按键即推进第 3 课进度，且此前已完成的两课均保留了各自保存的检查点。

在第 30 版语言包中，两个原生前端在语言包声明的“发现”分组下展示了四篇有序对话。在 430 和 1320 像素下，从已完成的第 3 课点击“下一课”会打开第 4 课自己的概览页。“返回”会将键盘焦点恢复至“下一课”。点击开始会创建独立的第 4 课会话，且其首个按键即可推进新的检查点。先前已完成的检查点在每次切换后均完整保留。

| 视图 | Web | Flutter |
| --- | --- | --- |
| 已完成课程回顾 | [竖屏](web-course-review-portrait.png)、[宽屏](web-course-review-wide.png) | [竖屏](flutter-course-review-portrait.png)、[宽屏](flutter-course-review-wide.png) |
| 下一课概览 | [竖屏](web-course-next-portrait.png)、[宽屏](web-course-next-wide.png) | [竖屏](flutter-course-next-portrait.png)、[宽屏](flutter-course-next-wide.png) |
| 发现页中的四篇课程 | [宽屏](web-voa-course-discover-wide.png) | [宽屏](flutter-voa-course-discover-wide.png) |
| 第 3 课概览 | [竖屏](web-course-next-lesson-3-portrait.png)、[宽屏](web-course-next-lesson-3-wide.png) | [竖屏](flutter-course-next-lesson-3-portrait.png)、[宽屏](flutter-course-next-lesson-3-wide.png) |
| 第 4 课概览 | [竖屏](web-course-next-lesson-4-portrait.png)、[宽屏](web-course-next-lesson-4-wide.png) | [竖屏](flutter-course-next-lesson-4-portrait.png)、[宽屏](flutter-course-next-lesson-4-wide.png) |
