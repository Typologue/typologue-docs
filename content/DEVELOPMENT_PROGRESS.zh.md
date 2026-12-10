# 功能与平台状态

本页汇总 Typologue 当前版本（`v0.1.0`）在各项核心学习功能与五大目标平台（`Linux`、`Windows`、`macOS`、`Android`、`iOS` / `iPadOS`）上的落地与测试情况，并提供各项基准评测报告与历史构建归档入口。

## 核心功能落地一览

| 功能领域 | `v0.1.0` 已具备能力 | 已完成的自动化与实机验证 |
| --- | --- | --- |
| 打字与阅读模式 | 标准学习模式与专注模式（单页洁净纸面、隐藏全部数字计数、纸面内临时查词、`Esc` 退出）、`< 9 ms` 前端即时预览、切页前排空批量保存、可选平静打字统计，以及统一的浅色/深色主题。 | Node 与 Rust 自动化测试套件、Linux 原生 WebKitGTK 与 Chrome / Firefox 端到端回归，以及 Web 与 Flutter 双端 47 屏无头 Chrome 排版几何校验。 |
| 多语种注音与输入 | 日语多层整词对齐注音、行尾标点防孤立换行、`KanjiVG` + `KANJIDIC2` 汉字拆解与音训面板、完整输入法级宽容罗马音（跨 563,649 个词单元达 `99.96%` 直接覆盖 + `222` 例自动恢复，`0` 前缀冲突）与系统输入法模式；韩语双拼（`Dubeolsik`）字母拆解；英语国际音标（`IPA`）显示。 | Rust 专项单测/集成测试，以及双前端真实浏览器键盘输入端到端测试。 |
| 内容导入、资讯与长篇名著 | 支持粘贴文本、`.txt` / `.md` 文件、多章节 `.epub` 电子书（保留章节标题、作者署名与原书 `<ruby>` 振假名）、公开 HTTPS 网页正文提取、RSS / Atom / 维基百科精选订阅、不可变编辑修订版，以及带个人耗时估算与双语预览的长文交互式分段规划。 | 挂载外部语言包全量 294 项 Rust 测试、离线订阅/EPUB 往返校验，以及 Ubuntu 22.04 动态加载器兼容检查。 |
| 外部离线资源与朗读 | 空包轻量启动（`Pack::empty`），支持 `.typopack` 语言包、GGUF 语言模型、`CTranslate2` 翻译模型与 `Sherpa-ONNX` VITS 神经语音包的 `SHA-256` 原子校验安装与多版本切换，三层离线朗读（随包录音 -> 神经语音 -> 系统离线语音），以及六分类`存储管理`。 | 多版本安装、回退与原文件清理测试（[词典查询性能测试](verification/phase2-dictionary-linux.md)：跨 9,192 次热查询耗时 `0.30–1.97 ms`）。 |
| 本地与远端模型辅助 | 按需唤醒且空闲 `60 s` 自动卸载的 `WarmServer` 本地热推理进程、逐词单 Token GBNF 选义、词典直接锁定读音、事实清单引导句译、数字/星期/物理单位译文校验、可选白名单免费公开辞典查询（`Jisho.org`、`Free Dictionary API`、`Wiktionary`、`Tatoeba`），以及支持 API 密钥与 OAuth 2.0 订阅登录、强制 JSON Schema 结构化输出和五类场景独立路由的 `OpenAI` / `Anthropic` / `Gemini` 远端配置。 | 186 次受控 CPU 对照实验（[本地小模型评测](verification/local-llm-harness-and-web-agent-eval.md)）、[离线摘要与句译测试](verification/phase3-qwen25-linux.md)、[语境词义与语法测试](verification/contextual-linux-quality.md) 及回环模拟服务协议端到端验证。 |
| 课后回顾、笔记与备份 | `课文`、`单词`、`语法`三栏回顾、专项错词重练与 `.csv` 导出、收藏夹、锚定原始文章版本的学习笔记、跨篇“语言要素”列表与关系图，以及自动隔离敏感密钥的单文件 `.zip` 便携备份与原子恢复。 | Rust 备份恢复全量往返单测，以及竖屏与宽屏双端界面巡检（[界面测试索引](verification/wireframe-evidence.md)）。 |

## 五大平台构建与验证状态

| 目标平台 | 已完成的自动化构建与测试 | 待在实体目标硬件补齐的验证 |
| --- | --- | --- |
| `Linux x86-64` | CI 自动构建 Web 与 Flutter 双端 `.deb` 安装包及便携浏览器 `.tar` 归档；绑定 Ubuntu 22.04 `glibc 2.35` 基线（核验导入符号 `<= GLIBC_2.34`）；完整通过原生 WebKitGTK、Chrome 与 Firefox 端到端交互、离线词典、`OPUS-MT`、`Sherpa-ONNX` 及 `WarmServer` `Qwen2.5-1.5B` / `Qwen3-4B` 实测（[Linux 测试记录归档](verification/draft-linux/README.md)）。 | 持续扩充更多开放授权分级读物，并继续打磨日语本地神经语音候选模型的清晰度。 |
| `Windows x86-64` | CI 自动构建 Web 与 Flutter 双端原生安装包及浏览器归档；Windows 版 `typologue-daemon`、`CTranslate2` 句译运行器与 `Sherpa-ONNX` 语音已在 Wine 环境下配合 Chrome / Firefox 验证通过。 | 在原生 Windows 实体机上实测含空格与多语种字符路径、系统 `SAPI` 语音、资源导入后移入回收站及原生文件对话框。 |
| `macOS`（`ARM64` / `x86-64`） | CI 自动构建双端 `.app` / `.dmg` 安装包及浏览器归档；原生句译与神经语音宿主桥接已完成交叉编译与 Mach-O 符号链接核验。 | 在实体 Mac 上完成签名运行验证，覆盖原生文件面板与废纸篓移入、系统内置语音合成及长时间本地模型推理表现。 |
| `Android`（`API 30+`，`ARM64`） | CI 自动构建 `arm64-v8a` 双端 APK，通过 v2 签名、Android 15+ 16 KiB ZIP 与 ELF `PT_LOAD` 页对齐以及 Flutter WebAssembly 启动探测单测；模拟器环境已验证竖屏打字、外接实体键盘自动隐藏软键盘、EPUB/资讯导入、`.typopack` 安装与 `OPUS-MT` 句译（[Android 构建记录归档](verification/android.md)）。 | 在搭载新版系统 WebView 的 ARM64 实体手机与平板上实测蓝牙/USB 键盘、系统日语输入法组字、神经语音播放及长文推理温控。 |
| `iOS` 与 `iPadOS`（`15+`，`ARM64`） | CI 自动构建双端 iOS 应用包；`ARM64` 真机与模拟器静态库已通过涵盖 `AVFAudio`、`GameController`（`GCKeyboard`）、`Network` / `Security` TLS、“文件”选择器与废纸篓协调、`CTranslate2`、`Sherpa-ONNX` 及 `llama.cpp` 的 Mach-O 链接探针校验（[iOS 构建记录归档](verification/ios.md)）。 | 通过 macOS + Xcode 签名部署至 iPhone 与 iPad 真机，实测“文件”导入与废纸篓、纯 IPv6 资讯抓取、外接键盘与输入法切换以及切后台/内存告警恢复。 |

## 专项评测与历史测试归档

- [本地小模型评测](verification/local-llm-harness-and-web-agent-eval.md)：在无独立显卡 CPU 上对 `Qwen2.5-0.5B`、`Qwen2.5-1.5B` 与 `Qwen3-4B` 开展的词义消歧、事实清单句译与白名单公开辞典查询受控对照评测。
- [词典查询性能测试](verification/phase2-dictionary-linux.md)：在 `starter` 与 `expanded` 双语言包上测得的 `< 5 ms` 冷热态 SQLite 查词延迟报告。
- [离线摘要与句译测试](verification/phase3-qwen25-linux.md)：针对离线课文摘要、对话说话人指代，以及数字、星期、速率和物理单位译文校验器的专项测试记录。
- [语境词义与语法测试](verification/contextual-linux-quality.md)：针对日、韩、英词形屈折还原、语法跨度匹配与语境说明质量的诊断测试记录。
- [界面测试索引](verification/wireframe-evidence.md)：全部竖屏与宽屏界面线框图对应的自动化冒烟测试入口与实测截图索引。
- [Linux 测试记录归档](verification/draft-linux/README.md)、[Android 构建记录归档](verification/android.md)、[iOS 构建记录归档](verification/ios.md) 与 [早期候选版检查点归档](HANDOFF.md)：按原貌保留三仓拆分前各原型版本（`v0.1.0`–`v0.1.5-rc.14`）的分阶段测试记录、截图与安装包 `SHA-256` 校验哈希。
