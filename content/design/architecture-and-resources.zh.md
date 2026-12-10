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
- 为什么采用 Tauri v2 搭配 Web 与 Flutter 双前端：每次应用构建在同一个 Tauri v2 外壳中打包选定的一套前端（或在桌面浏览器发行包中由 `typologue-daemon` 通过 `127.0.0.1` 托管），避免了像 Electron 那样在每个安装包里重复塞入数百 MB 的浏览器内核：
  - TypeScript + 原生 HTML/CSS Web 前端安装包体积最轻，直接利用操作系统原生字体渲染，并借助 HTML `<ruby>` 与 CSS Grid / Flexbox 自然处理中日韩多行注音。
  - Dart + CanvasKit / Skia Flutter 前端则完全不依赖系统 WebView 的排版差异，在各桌面与移动系统上呈现像素级一致的界面与自定义光标动效。
  - 早期同样评估过对 Android 原生开发十分友好的 `Compose Multiplatform`，但桌面端需随包携带较大体积的 `JRE`，且需分别为 `JNI` 与 iOS `Kotlin/Native` 维护两套原生绑定，不如单一 Cargo + Tauri 工作区简洁统一。

## 五大平台底层能力对照

| 能力模块 | 跨平台公共核心 | Windows 与 Linux | macOS 与 iOS / iPadOS | Android（`API 30+`） |
| --- | --- | --- | --- | --- |
| 分词与输入匹配 | Rust `Lindera`（`IPADIC`）、韩语音节算法、假名图罗马音匹配器 | 原生 `x86_64` / `ARM64`（Linux 链接至 Ubuntu 22.04 `glibc 2.35` 兼容基线） | 原生 `ARM64` / `x86_64` 静态链接 | `arm64-v8a` 原生动态库，满足 Android 15+ 16 KiB 页对齐 |
| 词典与学习存储 | 内置 `SQLite`（`WAL` 并发读、`B-Tree` + `FTS5` 索引） | 本地 `AppData` / `XDG_DATA_HOME` | `Application Support` / iOS 沙盒目录 | 应用私有目录，配合受控内存映射预算 |
| 离线句子翻译 | `CTranslate2` INT8 `OPUS-MT` 归档 | 本地受管翻译运行器进程 | macOS 受管运行器 / iOS 静态链接 CPU 运行时 | 静态链接 CPU `CTranslate2` 运行时（归档中另保留可选 `Google ML Kit` 思路） |
| 本地语言模型 | `llama.cpp` GGUF（`Qwen2.5-1.5B` / `Qwen3-4B` `Q4_K_M`） | 按需启动 `127.0.0.1` `llama-server` 子进程（空闲 `60 s` 自动卸载） | macOS 采用 `llama-server`；iOS 采用进程内专用工作线程 | 进程内专用工作线程（空闲 `30 s`、切后台或 `onTrimMemory` 时立即释放） |
| 离线语音朗读 | 随包音频（`MP3` / `WAV`） -> `Sherpa-ONNX` VITS -> 系统原生语音 | `Sherpa-ONNX` + Windows `SAPI` / Linux `eSpeak NG` | `Sherpa-ONNX` + macOS `say` / iOS `AVSpeechSynthesizer` | `Sherpa-ONNX` + `android.speech.tts.TextToSpeech` |
| 外接实体键盘适配 | 直接按键捕获 + 可选自动收起屏幕软键盘 | 桌面端默认实体键盘直输 | 通过 `GCKeyboard` 检测 iPad / iPhone 外接键盘 | 通过 `InputDevice` 识别蓝牙 / USB / 一体式实体键盘并自动隐藏软键盘 |

早期针对 Android 手机散热、内存与实体全键盘硬件整理的底层优化细节（如 `Google ML Kit` 零发热端侧翻译、原生 `TextToSpeech` 与 `Redroid` 容器测试方案）保留在[早期 Android 方案归档](archive/android_initial_notes.md)中供平台调优参考。

## 空包轻量启动与四类外部离线资源

全新安装的 Typologue 启动时加载轻量的内存空资源壳（`typologue-empty`），不携带任何预置课文、词典数据库或录音文件；打开软件即可粘贴外语段落、导入 `.txt` / `.md` / `.epub` 文件、提取公开网页正文，或接入远端大模型 API。需要丰富的内置课程、离线词典、离线翻译与高质量朗读时，可在`资源 -> 导入资源`中按需导入以下四类本地归档：

### 1. 便携语言包（`.typopack`）

`.typopack` 是以 UTF-8 `manifest.json`（`schemaVersion: 1`）开头的未压缩 `USTAR` 归档文件。清单声明语言包 `id`、正整数 `revision`、支持的 `{target, reference}` 学习语向、带有署名与许可证的 `sources`、可选的连续课程序列 `lessonSequences` 与发现页分组 `discoverGroup`，以及包内每个文件的精确字节数和 `SHA-256` 校验值：

| 载荷类型 | 包内相对路径 | 具体内容 |
| --- | --- | --- |
| `curriculum` | `lessons.json` | 精选分级短课与情景对话，含说话人、分词单元、读音、句译、语法标注及课程摘要 |
| `works` | `works.json` | 供分段精读的完整公版文学名著，保留章节与段落结构、原书振假名及换行对齐读音切片 |
| `dictionary` | `dictionary.sqlite3` | 只读索引化词典，含多语释义、词形屈折、KANJIDIC2 汉字音训笔画、CMUdict 美式音标、OpenJLPT / ECDICT 考试估计标签及词汇关联关系 |
| `morphology` | `morphology/lindera-ipadic/*` | 锁定版本的编译态 `IPADIC 2.7.0` 日语形态学词典，供新导入日语文本离线分词与注音 |
| `grammar` | `grammar/*.json` | 独立版本化的日、韩、英语法构式与固定表达目录 |
| `classification` | `classification/*.json` | 精确关联到词典义项与语法句型的阅读课程分级映射 |
| `romaji` | `romaji/japanese-romaji.json` | 完整覆盖平文式、训令式、日本式、`x-`/`l-` 小假名、促音、语境单 `n` 及拗音组合的日语宽容罗马音表 |
| `harness` | `harness/*.json` | 本地小模型分档配置、词义消歧词法提示、翻译事实提取规则、GBNF 模板与公开辞典白名单 |
| `translations` | `translations.sqlite3` | 带贡献者署名的双语对齐例句库（收录于 `expanded` 扩展包） |
| `voice` | `voice/<lesson>/*` | `48 kHz` 单声道离线 `WAV` 词句合成音频与发布方原声 `MP3` 课文录音 |
| `notice` | `notices/*.txt` | 上游词典、公版语料与音频的完整署名及开源许可协议文本 |

除预编译好的多语种入门包（`typologue-starter.typopack`）与扩展包（`typologue-expanded.typopack`）外，引擎还支持导入以 UTF-8 `dictionary.jsonl` 分发的轻量单语种交换包（`typologue-language-exchange`），并在安装期间自动在本机编译出带索引的 `SQLite` 词典。

### 2. 本地语言模型归档（`.tar`）

未压缩 `USTAR` 归档，内含 `inference/` 目录、`Q4_K_M` 量化 `.gguf` 权重文件（如 `Qwen2.5-1.5B-Instruct` 或 `Qwen3-4B-Instruct`）、开源许可声明与 `SHA256SUMS`；桌面端归档同时附带与当前操作系统及芯片架构匹配的 `llama.cpp` 运行程序，移动端则直接调用应用内置的推理运行时，仅导入纯数据权重文件。

### 3. 专用离线句译模型归档（`.tar`）

按翻译方向独立分发的 `USTAR` 归档（`ja-en`、`en-zh-CN`、`ko-en`，单个约 83–86 MB），在 `translation/` 目录下包含 `CTranslate2` INT8 `model.bin`、SentencePiece 分词模型（`source.spm`、`target.spm`）、词表、可选目标语种标记 `typologue_source_tag`（如简体中文 `>>cmn_Hans<<`）、许可声明与 `SHA256SUMS`，各翻译方向可独立安装与切换。

### 4. 离线神经语音包归档（`.tar`）

按语种独立分发的 `USTAR` 归档（英语 VCTK、韩语 Mimic 3 KSS，单个约 64–77 MB），在 `speech/` 目录下包含 `Sherpa-ONNX` VITS `model.onnx`、`tokens.txt`、词典前端 `lexicon.txt`（或精简 `espeak-ng-data/` 音素前端）、许可声明与 `SHA256SUMS`。在具备本地运行器的环境中，安装阶段会先用示例短句试合成一段波形，自动拦截静音或异常输出模型，确保启用后的语音清晰可用。

## 开源词典、公版语料与公开订阅来源

所有离线语言数据与默认资讯源均来自开源词典、公版作品或免费公开接口，无任何商业 API 抽成：

- 日语：`JMdict` / `Tomoshi` 与 `KANJIDIC2`（`EDRDG`，`CC BY-SA 4.0`）、`KanjiVG`（`CC BY-SA 3.0`）、`IPADIC`（`Lindera`）、`OpenJLPT`、青空文库公版名著（夏目漱石《我是猫》、宫泽贤治《猫事务所》），以及 `NHK News` RSS、`Yahoo! Japan News` RSS 与日文维基百科精选条目订阅。
- 英语：`ECDICT`（`MIT`）、`Princeton WordNet 3.1`（`BSD`）、`CMU Pronouncing Dictionary`、`VOA Learning English` 公开对话与原声录音，以及 `BBC News`、`NPR` 与英文维基百科精选条目订阅。
- 韩语：韩国国立国语院《韩国语基础辞典》`KRDict`（`CC BY-SA 2.0 KR`，含英、简中、日三语对应释义、活用词形与等级标注），以及韩联社（`Yonhap`）、韩民族日报（`Hankyoreh`）、`KBS WORLD Radio` 与韩文维基百科典范条目。
- 双语例句：扩展语言包收录的 `Tatoeba`（`CC BY 2.0 FR`）对齐双语例句库。
