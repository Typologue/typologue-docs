# 变更日志

本页汇总 Typologue 的公开版本发布、核心功能演进、语言包更新历史以及已退役的早期原型方案。各单项性能测试与历史平台构建记录归档于 [测试与验证](DEVELOPMENT_PROGRESS.md)。

## 顶部滑动打字序列条与分语种资源包架构（2026-12）

- 顶部大号滑动打字序列条：将原先正文词面下方偏小的行内按键提示升级为正文上方独立的大号等宽滑动按键序列条，覆盖 Web 与 Flutter 双前端的标准学习模式与专注模式。手机竖屏窗口上限 `6` 字母、桌面宽屏上限 `12` 字母，当前待敲字母居中高亮保持全不透明，贴近窗口截断边缘的字母柔和淡化透明，并实时响应日语宽容罗马音拼写变化。
- 按语种独立分发的语言包与可选语料包（`r38`）：正式退役早期测试阶段的跨语种捆绑 `starter` / `expanded` 包，将 `typologue-resources` 发行物按语种彻底拆分为全量语言包（`typologue-lang-ja.typopack`、`typologue-lang-en.typopack`、`typologue-lang-ko.typopack`）与可选语料包（`typologue-corpus-ja.typopack`、`typologue-corpus-en.typopack`、`typologue-corpus-ko.typopack`）。同步升级 Rust 核心引擎（`Pack::open_many`、多库 SQLite 词典与例句联合挂载、多激活包持久化），支持同时激活并叠加任意组合的分语种语言包与语料包。
- iOS 在线构建归档目标加固：修复 GitHub Actions `macos-15` 上 Xcode SDK 与已安装 iOS 运行时版本错配导致的 `xcodebuild` 退出码 70 故障，构建前自动匹配一致的 Xcode 并校验可用的 `Any iOS Device` 归档目标。

## `v0.1.0` —— 三仓独立架构与首个公开发布版（2026-12）

- 在 [github.com/Typologue](https://github.com/Typologue) 组织下完成三仓开源发布：
  - `typologue-app`：基于单一 Rust 核心引擎与可选 TypeScript Web / Dart Flutter 双前端，覆盖 Windows、Linux、macOS、Android 与 iOS 五大平台（以及桌面端 `127.0.0.1` 浏览器发行包），配齐锁定工具链版本的五平台自动化构建与标签自动发版流水线。
  - `typologue-resources`：独立分发 `.typopack` 离线语言包（`starter` 入门包、`expanded` 扩展包及单语种轻量包）、由 Git LFS 托管的 `CTranslate2` INT8 `OPUS-MT` 离线句译模型归档（`ja-en`、`en-zh-CN`、`ko-en`）与 `Sherpa-ONNX` VITS 神经语音包（英语 VCTK、韩语 Mimic 3 KSS），附带自动打包流水线与 `SHA256SUMS` 校验清单。
  - `typologue-docs`：完整的中英文双语文档站点，涵盖使用说明、产品设计、技术实现与测试记录。
- 核心阅读与学习能力：
  - 标准学习模式与零数字干扰的专注模式，配备 `< 9 ms` 即时按键预览、日语多层整词对齐注音、行尾标点防孤立排版以及统一的浅色/深色主题。
  - 覆盖 563,649 个词单元的完整输入法级日语宽容罗马音匹配（`romaji/japanese-romaji.json`，支持平文式、训令式、日本式、`x-`/`l-` 小假名、促音及语境单双 `n`）、韩语双拼（`Dubeolsik`）字母拆解与英语国际音标显示。
  - 支持粘贴文本、`.txt`、`.md`、多章节 `.epub`（保留原书 `<ruby>` 振假名）、公开 HTTPS 网页正文提取及 RSS / Atom / 维基百科精选订阅，具备不可变文章修订版与长篇名著交互式分段规划。
  - 热查询 `< 5 ms` 的离线 SQLite 词典（`JMdict` / `Tomoshi`、`ECDICT` / `WordNet 3.1` / `CMUdict`、`KRDict`）、`KanjiVG` 汉字部件拆分、`KANJIDIC2` 笔画音训参考、语法与分级目录、三栏课后回顾、专项错词重练、跨篇“语言要素”与关系图、收藏笔记以及单文件 `.zip` 便携备份。

## 本地小模型稳定运行与可选白名单公开辞典查询（2026-12）

- 新增桌面端按需唤醒的本地热推理工作进程（`WarmServer` 在 `127.0.0.1` 上托管 `llama-server`，软件启动时零内存占用，空闲满 `60 s` 自动卸载回收）。
- 在 `.typopack` 语言包中内置 `harness/` 小模型规则配置：以逐词单 Token GBNF 枚举替代旧版整包 JSON（使 `Qwen2.5-1.5B` 词义消歧从 `0/14` 提升至 `13/14`、`Qwen3-4B` 达 `14/14`），由词典直接锁定假名读音与音标，引入专名与数词事实清单预注入及禁花括号修复（`Qwen2.5-1.5B` 句译达 `11/11`），并扩展数字、星期、日期及物理单位译文校验。
- 新增可选开启的白名单免费公开辞典查询（`Jisho.org`、`Free Dictionary API`、`Wiktionary` REST、`Tatoeba`；默认关闭，仅通过 HTTPS 发送生词短语本身，结果在本地 SQLite 缓存 30 天）。

## 可选第三方远端大模型与按场景路由（2026-12）

- 支持客户端直连 `OpenAI 兼容`、`Anthropic` 与 `Google Gemini` 三类协议配置，支持 API 密钥与 OAuth 2.0 订阅登录（本机回环 PKCE 与设备码模式），并将敏感密钥隔离在 `.zip` 便携备份之外。
- 对全部五类可独立分配模型的任务（`句子翻译`、`文章摘要`、`语境词汇与语法`、`结构化分句分词`、`陌生词拼写与读音`）强制启用原生 JSON Schema 结构化输出与默认思考抑制（`reasoningControl: "off"`），并提供断网或异常时自动回退本地能力的 `fallbackToLocal` 保护。

## 早期原型与语言包演进记录

- 语言包历史修订（`r1`–`r37`）：确立 Format-1 `.typopack` 清单结构，完成 `JMdict` / `Tomoshi` / `ECDICT` / `CMUdict` / `WordNet 3.1` / `KANJIDIC2` / `KRDict` 离线词典编译，陆续加入 `Lindera` IPADIC 日语分词（`r10`）、语法与阅读分级目录（`r11`–`r16`）、`OpenJLPT` 与 `ECDICT` 考试估计标签（`r21`–`r22`）、青空文库完整名著《我是猫》与《猫事务所》（`r28`）、VOA 英语 6 课原声对话系列（`r29`–`r35`）、韩语图书馆对话系列（`r34`）、配 `48 kHz` 合成音频的日语咖啡馆对话系列（`r36`）以及完整日语宽容罗马音表（`r37`）。
- 拆分前原型构建检查点（`v0.1.0`–`v0.1.5-rc.14`）：完成 Ubuntu 22.04 `glibc 2.35` 兼容链接、Android 16 KiB 页对齐、中日韩阅读排版几何校准及 47 屏无头 Chrome 视觉回归验证（原始校验哈希保留于 [早期候选版检查点归档](HANDOFF.md)）。
- 已退役的早期设计——内置入门语言包与 `.artifacts` 目录：三仓拆分前的单仓原型（`v0.1.0`–`v0.1.5-rc.14`）曾将约 `178 MB` 的入门语言包直接打进各平台安装包（`TYPOLOGUE_BUNDLE_PACK`），并将本地构建输出存放在 `app/.artifacts/`。由于捆绑语料会使每次软件更新额外膨胀 `100–180 MB`，且将代码发版与词典修订强绑定，现已改为轻量空包启动（`Pack::empty`）加按需从 `typologue-resources` 外部导入，同时将现行构建输出目录统一重命名为 `app/artifacts/`（`RC1`–`RC14` 历史归档中仍按既往记录原样保留当时的 `app/.artifacts/` 路径）。
