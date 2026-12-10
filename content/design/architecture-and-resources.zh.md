# 跨平台架构与离线资源

Typologue 由三个彼此独立的公开仓库组成——软件本体 `typologue-app`、外部离线资源 `typologue-resources` 与双语文档 `typologue-docs`。软件本体在编译与首次启动时均不依赖任何外部语料包，保持小巧体积，并在 `Windows`、`Linux`、`macOS`、`Android` 与 `iOS` 五大平台上提供一致的阅读体验。

## 共享 Rust 引擎与可选双前端架构

```text
+-----------------------------------------------------------------------------------+
|                          可选的 WEB 或 FLUTTER 响应式前端                          |
|  - 自适应外壳：手机底部导航栏（< 768 px） <-> 平板与桌面左侧导航栏（>= 768 px）   |
|  - 本地即时输入预览、中日韩多层注音排版与纯键盘焦点恢复                           |
+-----------------------------------------+-----------------------------------------+
                                          |
                                与传输层解耦的 EngineBridge
                  +-----------------------+-----------------------+
                  | 原生窗口应用模式                              | 桌面端本地浏览器模式
                  v                                               v
       [Tauri v2 进程内 IPC]                           [本地 HTTP/WS 服务 127.0.0.1]
   (Windows, Linux, macOS, Android, iOS)             (Chrome / Firefox + typologue-daemon)
                  \                                               /
                   +----------------------+----------------------+
                                          v
+-----------------------------------------------------------------------------------+
|                            共享 RUST 核心引擎（typologue）                         |
|  - 练习会话管理、日语假名图宽容罗马音匹配器与韩语音节字母拆解器                   |
|  - 内置 SQLite 存储、不可变文章版本管理与单文件 ZIP 便携备份                      |
|  - RSS/Atom/网页/EPUB 解析、Lindera IPADIC 日语分词与毫秒级离线词典检索            |
|  - 按需热启动本地模型、OPUS-MT 离线句译、Sherpa-ONNX 神经语音与远端大模型通信     |
+-----------------------------------------------------------------------------------+
```

- 单一核心引擎，绝不重复实现业务逻辑：分句分词、罗马音与谚文按键匹配、SQLite 读写事务、备份归档、离线资源校验以及本地与远端模型调度全部收敛在同一个 Rust `typologue` 库中。两套前端消费完全相同的输入计划，并共用同构的本地输入预览状态机，使每次敲键在 $< 9\text{ ms}$ 内即时上屏，无需等待跨进程通信返回。
- 为什么采用 Tauri v2 搭配 Web 与 Flutter 双前端：每次应用构建在同一个 Tauri v2 外壳中打包选定的一套前端（产出 Linux `.deb`、macOS `.app`/`.dmg`、Windows NSIS `.exe`、Android 11+ `APK`、iOS/iPadOS 15+ 应用包，以及桌面端 `--browser` `.tar` 本地浏览器发行包），避免像 Electron 那样在每个安装包里重复塞入数百 MB 的浏览器内核：
  - TypeScript + 原生 HTML/CSS Web 前端安装包体积最轻（Android 端兼容至 Chromium 83 WebView 基线，并在预先分配好的字符节点上原地切换 CSS 类以避免打字时重排 DOM），直接利用操作系统原生字体渲染，并借助 HTML `<ruby>` 与 CSS Grid / Flexbox 自然处理中日韩多行注音。
  - Dart + CanvasKit / Skia Flutter 前端则完全不依赖系统 WebView 的排版差异，在各桌面与移动系统上呈现像素级一致的多层注音与自定义光标动效。在 Android 上，Flutter 启动器会在加载渲染器前按同一内容安全策略（CSP）先行探测 WebAssembly 编译能力，若旧版系统 WebView 受阻则直接离线展示对应界面语言的更新指引。
  - 早期同样评估过 `Compose Multiplatform`、`Qt Quick` 与 `Avalonia`，其中 `Compose Multiplatform` 对 Android 原生开发很友好，但桌面端需随包分发较大体积的 `JRE`，且需分别为 `JNI` 与 iOS `Kotlin/Native` 维护两套原生绑定及独立浏览器方案，不如单一 Cargo + Tauri 工作区简洁统一。
- 为什么本地大模型运行时选定 `llama.cpp`：在相同无独显 Linux CPU 环境下实测对比 `llama.cpp`、`mistral.rs`、`KoboldCpp`、`Ollama`、`llamafile` 与 `vLLM`（并评估 `Candle`、`MLC LLM` 与 `ONNX Runtime`）后，`llama.cpp` 凭借最稳健的 GGUF 模型架构兼容性、可控的峰值内存（`1.5B` `Q4_K_M` 约 `1.1–1.8 GiB` RSS）、简洁的本地回环服务/命令行生命周期以及精细的 CPU 线程限制（默认 `2`–`6` 线程，为打字和界面渲染留足余量）成为跨平台首选。

## 五大平台底层能力对照

| 能力模块 | 跨平台公共核心 | Windows 与 Linux | macOS 与 iOS / iPadOS | Android（`API 30+`） |
| --- | --- | --- | --- | --- |
| 分词与输入匹配 | Rust `Lindera`（`IPADIC`）、韩语音节算法（$c - \mathtt{0xAC00}$）、假名图罗马音匹配器 | 原生 `x86_64` / `ARM64`（Linux 链接至 Ubuntu 22.04 `glibc 2.35` 兼容基线） | 原生 `ARM64` / `x86_64` 静态链接 | `arm64-v8a` 原生动态库，满足 Android 15+ 16 KiB 页对齐 |
| 词典与学习存储 | 内置 `SQLite`（`WAL` 并发读、`B-Tree` + `FTS5` 索引） | 本地 `AppData` / `XDG_DATA_HOME` | `Application Support` / iOS 沙盒（暴露 `Documents` 供“文件”导入导出） | 应用私有目录，配合受控内存映射预算 |
| 离线句子翻译 | `CTranslate2` INT8 `OPUS-MT` 归档（另保留 `Bergamot` / `ONNX` 备选评估记录） | 本地受管翻译运行器进程 | macOS 受管运行器 / iOS 静态链接 CPU 运行时 | 静态链接 CPU `CTranslate2` 运行时（归档中另保留可选 `Google ML Kit` 思路） |
| 本地语言模型 | `llama.cpp` GGUF（`Qwen2.5-1.5B` / `Qwen3-4B` `Q4_K_M`） | 按需启动 `127.0.0.1` `llama-server` 子进程（空闲 `60 s` 自动卸载） | macOS 采用 `llama-server`；iOS 采用进程内专用工作线程 | 进程内专用工作线程（空闲 `30 s`、切后台或 `onTrimMemory` 时立即释放） |
| 离线语音朗读 | 随包音频（`MP3` / `WAV`） -> `Sherpa-ONNX` VITS -> 系统原生语音 | `Sherpa-ONNX` + Windows `SAPI` / Linux `eSpeak NG` | `Sherpa-ONNX` + macOS `say` / iOS `AVSpeechSynthesizer` | `android.speech.tts.TextToSpeech` 零体积默认 + `Sherpa-ONNX` 神经语音升级 |
| 网络与安全传输 | 公开 HTTPS 订阅与网页提取、私网与 NAT64 内嵌地址拦截 | 桌面端调用 `curl` 并复核跳转目标 | Apple `Network` 框架直连 + 系统信任链校验 | Android 系统 `SSLSocketFactory` 校验解析目标与证书主机名 |
| 外接实体键盘适配 | 直接按键捕获 + 可选自动收起屏幕软键盘 | 桌面端默认实体键盘直输 | 通过 `GCKeyboard` 检测外接键盘并在组字提交后设置 `inputmode="none"` | 通过 `InputDevice` 识别蓝牙 / USB / 一体式全键盘并自动隐藏软键盘 |

早期针对 Android 手机散热、内存与实体全键盘硬件整理的底层优化细节（如 `Google ML Kit` 零发热端侧翻译、原生 `TextToSpeech` 与 `Redroid` 容器测试方案）保留在[早期 Android 方案归档](archive/android_initial_notes.md)中供平台调优参考。

## 空包轻量启动与四类外部离线资源

全新安装的 Typologue 启动时加载轻量的内存空资源壳（`typologue-empty`），不携带任何预置课文、词典数据库或录音文件，仅随应用附带一份零存储占用的分语种推荐资源元数据目录（`app/shared/configs/recommended_packs.json`）；打开软件即可粘贴外语段落、导入 `.txt` / `.md` / `.epub` 文件、提取公开网页正文，或接入远端大模型 API。需要离线词典、语法、精选课文、离线翻译或高质量朗读时，可在`资源 -> 导入资源`中按需叠加导入以下四类本地归档：

### 1. 按语种独立分发的语言包与可选语料包（`.typopack`）

`.typopack` 是与具体语种无关的未压缩 `USTAR` 归档文件，以 UTF-8 `manifest.json`（`schemaVersion: 1`）开头。清单声明包标识 `id`、可选包类型 `packKind`（`"language"` 语言包或 `"corpus"` 语料包）、目标语言标签 `language`、正整数 `revision`、`{id, target, reference}` 学习语向、带有署名与许可证的 `sources`（支持通过 `discoverGroup` 将多节系列课归入同一个发现页筛选标签）、可选的连续课程序列 `lessonSequences`（驱动完成页的`下一课`跳转），以及包内每个文件的精确字节数和小写 `SHA-256` 校验值。

所有 `.typopack` 严格**按语种独立发布、绝不跨语种捆绑**，引擎支持同时激活并叠加多个分语种包：

- 语言包（`typologue-lang-<lang>.typopack`，`packKind: "language"`）：单语种完整语言基础设施，包含该语种的全量离线词典（`dictionary.sqlite3`）、词汇关联、分级与考试标签、语法目录、`Tatoeba` 双语例句库（`translations.sqlite3`），以及该语种所需的形态学分词与宽容输入规则（如日语 `Lindera` `IPADIC` 与宽容罗马音表）。
- 语料包（`typologue-corpus-<lang>.typopack`，`packKind: "corpus"`）：单语种可选阅读语料，包含精选短课、情景对话（`lessons.json`）、完整公版文学名著（`works.json`）及配套课程朗读音频（`voice/`）。

| 载荷类型 | 包内相对路径 | 具体内容 |
| --- | --- | --- |
| `curriculum` | `lessons.json` | 精选分级短课与情景对话，含说话人、分词单元、读音、语境发音 `pronunciation`、句译、语法标注及课程摘要 |
| `works` | `works.json` | 供分段精读的完整公版文学名著，含多版本读音校订记录、从 0 起算的 `chapters` 目录、`paragraphEnd` 段落尾标记、原书 `sourceRuby` 及换行对齐读音切片 |
| `dictionary` | `dictionary.sqlite3` | 只读索引化词典，含多语释义、词形屈折、日语读音限定规则、KANJIDIC2 汉字音训笔画、CMUdict 美式音标、KRDict 出版方分级、OpenJLPT / ECDICT 考试估计标签及词汇关联关系 |
| `morphology` | `morphology/lindera-ipadic/*` | 锁定版本的编译态 `IPADIC 2.7.0`（`Lindera 6.2.0`）日语形态学词典，供新导入日语文本离线分词与注音 |
| `grammar` | `grammar/*.json` | 独立版本化的日语（`japaneseSequence`、`sourceAlias`）、韩语（`finalHangulWord`、`koreanProspective`、`koreanGoConnective`、`koreanJiConnective`）与英语语法构式及固定表达目录 |
| `classification` | `classification/*.json` | 独立版本化、精确关联到词典义项与语法句型的阅读课程与考试等级目录 |
| `romaji` | `romaji/japanese-romaji.json` | 完整覆盖平文式、训令式、日本式、`x-`/`l-` 小假名、促音、语境单 `n` 及拗音组合的日语宽容罗马音表 |
| `harness` | `harness/*.json` | 本地小模型分档配置、词义消歧词法提示、翻译事实提取规则、GBNF 模板与公开辞典白名单 |
| `translations` | `translations.sqlite3` | 带贡献者署名的双语对齐例句库（随对应语种的语言包提供，支持通过 `examples` 查询最多 4 条精确匹配例句） |
| `voice` | `voice/<lesson>/*` | `48 kHz` 单声道离线 `WAV` 词句与摘要合成音频（`<sentence>-<unit>.wav`、`passage.wav`、`summary.wav`）以及上限 `2 MiB` 的发布方原声 `passage.mp3` 课文录音 |
| `notice` | `notices/*.txt` | 上游词典、公版语料与音频的完整署名及开源许可协议文本 |

除预编译的分语种语言包（`typologue-lang-<lang>.typopack`）与可选语料包（`typologue-corpus-<lang>.typopack`）外，引擎还支持导入以 UTF-8 `dictionary.jsonl` 分发的轻量单语种交换包（`typologue-language-exchange`，`exchangeVersion: 1`，每行记录 `target`、`reference`、`form`、`headword`、`reading`、`gloss`、`source`、`entry`、`locator`、`rank`），并在安装期间自动在本机编译出带索引的 `SQLite` 词典。

### 2. 本地语言模型归档（`.tar`）

未压缩 `USTAR` 归档，内含 `inference/` 目录、`Q4_K_M` 量化 `.gguf` 权重文件（如 `Qwen2.5-1.5B-Instruct` 或 `Qwen3-4B-Instruct`）、标明目标平台架构与 `Weights file <filename>.gguf` 的 `NOTICE.txt`、模型许可声明及 `SHA256SUMS`。桌面端归档附带与当前操作系统及芯片架构匹配的原生日编译 `llama.cpp` 可执行程序（Linux `ELF`、Windows `PE32+`、macOS `Mach-O`，导入预览时显式提示含可执行运行器）；移动端直接静态链接推理运行时，仅导入纯数据权重归档（`Typologue GGUF language model v1`）。

### 3. 专用离线句译模型归档（`.tar`）

按翻译方向独立分发的 `USTAR` 归档（`ja-en`、`en-zh-CN`、`ko-en`，单个约 83–86 MB），在 `translation/` 目录下包含标明 `Typologue CTranslate2 sentence translation model v1` / `Title` / `Direction` 的 `NOTICE.txt`、`LICENSE.txt`、`config.json`（含经词表校验的可选目标语种前缀 `typologue_source_tag`，如简体中文 `>>cmn_Hans<<`）、`CTranslate2` INT8 `model.bin`、SentencePiece 分词模型（`source.spm`、`target.spm`）、词表与 `SHA256SUMS`，各翻译方向可独立激活、升级与卸载。

### 4. 离线神经语音包归档（`.tar`）

按语种独立分发的 `USTAR` 归档（英语 VCTK、韩语 Mimic 3 KSS，单个约 64–77 MB），在 `speech/` 目录下包含标明 `Typologue Sherpa-ONNX VITS speech model v1` / `Title` / `Language` 的 `NOTICE.txt`、`LICENSE.txt`、`Sherpa-ONNX` VITS `model.onnx`、`tokens.txt`、词典前端 `lexicon.txt`（或包含 `phondata`、`phonindex`、`phontab`、`intonations`、`ko_dict`、`en_dict`、`lang/ko` 的精简 `espeak-ng-data/` 音素前端）及 `SHA256SUMS`。在具备本地运行器的环境中，安装阶段会先用内置短句试合成波形（日语采用《我是猫》首句读音 `わがはいわねこである。`），自动拦截静音或恒定振幅异常模型，确保启用后的语音清晰可用。

## 开源词典、公版语料与公开订阅来源

所有离线语言数据与默认资讯源（`app/shared/configs/rss_sources.json`）均来自开源词典、公版作品或免费公开接口，无任何商业 API 抽成。开发阶段率先围绕日语、英语与韩语构建并实验验证了参考资源包，同一套 `.typopack` / `dictionary.jsonl`、`OPUS-MT`、`Sherpa-ONNX` 与公开订阅管线可直接用于打包任意语种：

- 日语：`JMdict` / `Tomoshi` 与 `KANJIDIC2`（`EDRDG`，`CC BY-SA 4.0`）、`KanjiVG`（`CC BY-SA 3.0`）、`IPADIC 2.7.0`（`Lindera`）、`OpenJLPT`、青空文库完整公版名著（夏目漱石《我是猫》全 11 章 9,106 句 318,338 非空白字符、宫泽贤治《猫事务所》221 句 6,210 字符，全部汉字读音经三轮校订实现 100% 键位覆盖）与两节原创咖啡馆情景对话，以及 `NHK News` 官方 RSS、`Yahoo! Japan News` RSS 与日文维基百科精选条目 Atom 源。
- 英语：`ECDICT`（`MIT`）、`Princeton WordNet 3.1`（`BSD`）、`CMU Pronouncing Dictionary`、连续 6 课 `VOA Learning English` Level 1 情景对话及原声录音，以及 `BBC News`、`NPR` 与英文维基百科精选条目 Atom 源。
- 韩语：韩国国立国语院《韩国语基础辞典》`KRDict`（`CC BY-SA 2.0 KR`，在 `typologue-lang-ko` 中收录全部常规词头、活用词形与出版方等级，覆盖英、简中、日三语对应释义）、在 `typologue-corpus-ko` 中收录原创礼貌体日常会话，以及韩联社（`Yonhap`）RSS、韩民族日报（`Hankyoreh`）RSS、`KBS WORLD Radio` 韩文新闻 RSS 与通过 `MediaWiki` 分类接口（`wikipedia_category`）抓取导言段落的韩文维基百科典范条目。
- 双语例句与更多语种扩展：各语种语言包按需收录 `Tatoeba`（`CC BY 2.0 FR`）双语对齐例句库，并结合 `Kaikki.org` 预解析 `Wiktionary` JSONL 词表、各语向 `OPUS-MT` 模型以及 `Sherpa-ONNX` VITS / `eSpeak NG` 语音作为通用开源资源栈，无需改动应用架构即可按语种独立封装法语、德语、西班牙语、俄语等各类目标语言的 `.typopack` 与 `.tar` 资源包。
