# 下载与安装

Typologue 全部代码、离线资源与文档均开源托管在 [Typologue GitHub 组织](https://github.com/Typologue) 下的三个独立仓库中：

| 仓库 | 内容 | 常用入口 |
| --- | --- | --- |
| [Typologue/typologue-app](https://github.com/Typologue/typologue-app) | 软件本体源码与五大平台安装包（Web / Flutter 双版本） | [最新正式版](https://github.com/Typologue/typologue-app/releases/latest) · [全部版本](https://github.com/Typologue/typologue-app/releases) · [自动构建产物](https://github.com/Typologue/typologue-app/actions) · [源码编译说明](https://github.com/Typologue/typologue-app#readme) |
| [Typologue/typologue-resources](https://github.com/Typologue/typologue-resources) | 按语种独立发布的 `.typopack` 语言包与可选语料包、句译模型及神经语音包 | [最新资源包](https://github.com/Typologue/typologue-resources/releases/latest) · [全部版本](https://github.com/Typologue/typologue-resources/releases) · [离线翻译模型](https://github.com/Typologue/typologue-resources/tree/main/translation-models) · [离线语音模型](https://github.com/Typologue/typologue-resources/tree/main/speech-models) |
| [Typologue/typologue-docs](https://github.com/Typologue/typologue-docs) | 中英文双语文档 | [GitHub 仓库](https://github.com/Typologue/typologue-docs) |

软件本体与离线语言资源分开提供，以保持安装包轻巧。装好软件后即可直接粘贴外语文本或导入电子书开始阅读；需要预置课程、离线词典、离线句译或神经语音时，再下载对应资源包在软件内导入即可。

## 下载与安装软件本体

前往 [Typologue/typologue-app](https://github.com/Typologue/typologue-app) 下载适合你系统的安装包：

- 最新发布版本：[typologue-app/releases/latest](https://github.com/Typologue/typologue-app/releases/latest)
- 历史版本与 `SHA256SUMS` 校验清单：[typologue-app/releases](https://github.com/Typologue/typologue-app/releases)
- 五平台自动构建产物：[typologue-app/actions](https://github.com/Typologue/typologue-app/actions)
- 从源码自行编译：[typologue-app README](https://github.com/Typologue/typologue-app#readme)

### 选择 Web 版还是 Flutter 版

每个平台都提供功能完全一致、底层共享同一个 Rust 引擎的 Web 版与 Flutter 版：

- Web 版（推荐大多数用户）：安装包体积更小，直接调用操作系统原生字体渲染。
- Flutter 版：在各桌面与移动系统上保持像素级一致的字体与界面排版。

### 各平台安装方式

| 平台 | 安装包 | 安装与启动说明 |
| --- | --- | --- |
| Windows | `Typologue_*_x64-setup-web.exe` / `-flutter.exe` | 双击安装程序完成安装后从开始菜单启动；也可解压使用便携浏览器包 `.tar`。 |
| macOS | `Typologue_*_aarch64-web.dmg` / `-flutter.dmg` | 打开磁盘镜像并将 `Typologue.app` 拖入“应用程序”文件夹；也可使用便携浏览器包 `.tar`。 |
| Linux（Debian / Ubuntu 22.04+） | `Typologue_*_amd64-web.deb` / `-flutter.deb` | 终端运行 `sudo apt install ./Typologue_*_amd64-web.deb` 安装，随后从桌面应用菜单启动。 |
| 桌面便携浏览器模式 | `Typologue-browser-web-*.tar` | 无需安装桌面图形 WebView 库；解压后运行 `node typologue/launch.mjs`，在本地 Chrome 或 Firefox 打开终端输出的 `127.0.0.1` 地址即可。 |
| Android（11+ / ARM64） | `Typologue_*_aarch64-web.apk` / `-flutter.apk` | 传至手机或平板直接安装；同时支持外接蓝牙/USB 实体键盘直输与触屏输入法。 |
| iOS / iPadOS（ARM64） | `Typologue_*_arm64-web.ipa` / `-flutter.ipa` | 通过 Xcode 本地签名安装或使用自签名工具侧载。 |

安装前可使用同页提供的 `SHA256SUMS` 校验文件完整性：

```bash
sha256sum -c --ignore-missing SHA256SUMS
```

Linux 便携浏览器模式启动示例：

```bash
mkdir typologue && tar -xf Typologue-browser-web-x86_64-unknown-linux-gnu.tar -C typologue
node typologue/launch.mjs
# 可选指定本地端口与数据存放目录：
node typologue/launch.mjs --port 18420 --data-dir ~/TypologueData
```

## 下载并导入分语种语言包与语料包（`.typopack`）

离线资料包严格**按语种独立发布、不跨语种捆绑**，并区分为两类可自由叠加安装的资源包：

- **语言包（`typologue-lang-<lang>.typopack`）**：某一语种的完整语言基础材料，包含全量离线词典、词汇关联、分级与考试标签、语法目录、双语例句库，以及该语种所需的分词词典与宽容输入规则（如日语 `Lindera` IPADIC 与完整宽容罗马音表）。
- **语料包（`typologue-corpus-<lang>.typopack`，可选）**：该语种的精选短课、情景对话、完整公版名著与配套朗读音频。

### 按语种挑选资源包

前往 [typologue-resources/releases/latest](https://github.com/Typologue/typologue-resources/releases/latest) 下载需要的 `.typopack` 文件（更多版本见 [全部资源发布](https://github.com/Typologue/typologue-resources/releases)；如需自行从源数据编译，可查阅 [语言包定义目录](https://github.com/Typologue/typologue-resources/tree/main/language-packs/definitions) 与 [构建脚本](https://github.com/Typologue/typologue-resources/tree/main/scripts)）：

| 文件名 | 类型 | 语种 | 包含内容 |
| --- | --- | --- | --- |
| `typologue-lang-ja.typopack` | 语言包 | 日语（`ja`） | 全量 `JMdict`（日英）、`Tomoshi`（日中）、`KANJIDIC2`、`OpenJLPT`、`Lindera` IPADIC 分词、日语语法与表达目录、完整宽容罗马音表与 `Tatoeba` 日语双语例句。 |
| `typologue-corpus-ja.typopack` | 语料包 | 日语（`ja`） | 青空文库《我是猫》《猫事务所》完整版、入门短课、日语咖啡馆情景对话与 Open JTalk 课程朗读音频。 |
| `typologue-lang-en.typopack` | 语言包 | 英语（`en`） | 全量 `ECDICT`（英中）、`Princeton WordNet 3.1`（英英）、`CMUdict` 美式音标、考试标签与 `Tatoeba` 英语双语例句。 |
| `typologue-corpus-en.typopack` | 语料包 | 英语（`en`） | `VOA Learning English` Level 1 第 1–6 课（含原声 MP3 与 Piper 音频）、《Welcome!》与柯克汉姆英语语法选段。 |
| `typologue-lang-ko.typopack` | 语言包 | 韩语（`ko`） | 全量韩国国立国语院 `KRDict`（韩英/韩中/韩日）、词形活用、词汇关联与韩语语法及表达目录。 |
| `typologue-corpus-ko.typopack` | 语料包 | 韩语（`ko`） | 韩语图书馆初级情景对话系列（《도서관에 가요》《책을 빌려요》）。 |

### 在软件内完成导入

1. 启动 Typologue，点击主导航中的`资源`。
2. 点击`导入资源`，在文件选择器中选中下载好的 `.typopack` 文件（同一语种的语言包与语料包、以及不同语种的资源包均可逐个导入并同时生效）。
3. 在导入预览页核对名称、版本、校验状态与安装后预计占用空间（可按需勾选“导入完成后删除原始文件”），点击确认。
4. 安装完成后按提示重启应用（浏览器模式下刷新页面），导入的词典、规则、课程与名著便会在`练习`与`发现`中生效。

## 按需获取其他可选离线模型

除语言包外，以下三类可选离线扩展均可通过`资源 -> 导入资源`按需添加：

- 离线句子翻译模型（`.tar`）：可在 [typologue-resources/releases](https://github.com/Typologue/typologue-resources/releases) 或 [typologue-resources/translation-models](https://github.com/Typologue/typologue-resources/tree/main/translation-models) 获取（提供 `ja-en`、`en-zh-CN`、`ko-en` 三个量化 `OPUS-MT` 归档，每个约 83–86 MB），无需运行大语言模型即可在本地快速翻译句子。
- 离线神经语音包（`.tar`）：可在 [typologue-resources/releases](https://github.com/Typologue/typologue-resources/releases) 或 [typologue-resources/speech-models](https://github.com/Typologue/typologue-resources/tree/main/speech-models) 获取（提供英语 VCTK 与韩语 Mimic 3 KSS 两个 `Sherpa-ONNX` VITS 归档，每个约 64–77 MB）；未安装时软件会自动回退播放课程自带录音或操作系统语音。
- 本地语言模型（GGUF `.tar`）：用于完全离线生成课文摘要、多义词选义与语境语法提示（推荐 `Qwen2.5-1.5B` 或 `Qwen3-4B` `Q4_K_M`，可参考 [typologue-resources/scripts/fetch.py](https://github.com/Typologue/typologue-resources/blob/main/scripts/fetch.py) 封装导入）。若不希望占用本地算力与磁盘，也可在`设置 -> 课文解读`中直接接入第三方远端大模型（详见 [导入内容、离线资源、远端模型与备份](03_Import_Resources_Settings_and_Backup.md)）。

## 下一步

准备就绪后，请继续阅读 [核心学习流程](01_Core_Study_Workflow.md) 开始第一篇阅读与打字练习。
