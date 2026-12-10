# 00. 下载与安装：软件本体与离线语言包

Typologue 全部开源代码、离线资源与文档均公开托管在 [Typologue GitHub 组织](https://github.com/Typologue) 下，按职责划分为三个独立仓库：

| 仓库 | 内容 | 常用入口 |
| --- | --- | --- |
| [Typologue/typologue-app](https://github.com/Typologue/typologue-app) | 软件本体源码与 5 大平台安装包（Web / Flutter 双前端） | [最新正式版](https://github.com/Typologue/typologue-app/releases/latest) · [全部版本](https://github.com/Typologue/typologue-app/releases) · [CI 自动构建](https://github.com/Typologue/typologue-app/actions) · [源码构建说明](https://github.com/Typologue/typologue-app#readme) |
| [Typologue/typologue-resources](https://github.com/Typologue/typologue-resources) | 离线 `.typopack` 语言包、专用翻译模型与神经语音包 | [最新资源包](https://github.com/Typologue/typologue-resources/releases/latest) · [全部版本](https://github.com/Typologue/typologue-resources/releases) · [离线翻译模型](https://github.com/Typologue/typologue-resources/tree/main/translation-models) · [离线语音模型](https://github.com/Typologue/typologue-resources/tree/main/speech-models) |
| [Typologue/typologue-docs](https://github.com/Typologue/typologue-docs) | 中英双语使用说明、产品设计、技术实现与实测验证文档 | [GitHub 仓库](https://github.com/Typologue/typologue-docs) |

Typologue 将**软件本体**与**离线语言资源**解耦分发：软件安装包轻量化，首次启动不强制内置任何语料或语言包；你可以立即粘贴外语文本或导入文章开始练习，也可以随时下载官方语言包、离线翻译模型与神经语音包并在软件内一键导入。

## 1. 下载与安装软件本体

前往 [Typologue/typologue-app](https://github.com/Typologue/typologue-app) 下载对应平台安装包：

- 最新发布版本：[typologue-app/releases/latest](https://github.com/Typologue/typologue-app/releases/latest)
- 全部历史版本与校验文件（`SHA256SUMS`）：[typologue-app/releases](https://github.com/Typologue/typologue-app/releases)
- 最新 5 平台自动构建产物：[typologue-app/actions](https://github.com/Typologue/typologue-app/actions)
- 从源码自行编译：[typologue-app README](https://github.com/Typologue/typologue-app#readme)

### 选择 Web 版还是 Flutter 版

每个平台都提供 **Web** 和 **Flutter** 两套功能完全对等的安装包，均共享同一个 Rust 本地引擎：

- Web 版（推荐大多数用户）：安装包体积更小，桌面端直接采用系统原生字体渲染。
- Flutter 版：跨平台像素级一致排版，适合偏好统一渲染风格的桌面或移动用户。

### 各平台安装方式

| 平台 | 推荐安装包 | 安装与启动说明 |
| --- | --- | --- |
| Windows | `Typologue_*_x64-setup.exe` 或 `.msi` | 双击安装程序完成安装后直接从开始菜单启动；也可使用便携浏览器包 `.tar`。 |
| macOS | `Typologue_*_aarch64.dmg` / `x64.dmg` | 打开镜像并将 `Typologue.app` 拖入「应用程序」文件夹；也可使用便携浏览器包 `.tar`。 |
| Linux（Debian / Ubuntu 22.04+） | `Typologue_*_amd64-web.deb` / `-flutter.deb` | 终端执行 `sudo apt install ./Typologue_0.1.5_amd64-web.deb` 安装，随后从应用菜单启动。 |
| Linux / 跨桌面便携浏览器模式 | `Typologue-browser-web-*.tar` | 免系统图形库依赖，解压后运行 `node typologue/launch.mjs`，按终端提示在本地 Chrome / Firefox 打开（仅监听 `127.0.0.1`）。 |
| Android（11+ / ARM64） | `Typologue_*_aarch64-web.apk` / `-flutter.apk` | 传输至手机或平板直接安装；支持外接蓝牙/USB 键盘直打，也支持虚拟键盘与输入法。 |
| iOS / iPadOS（ARM64） | `Typologue_*_arm64-web.ipa` / `-flutter.ipa` | 需通过自签名工具侧载，或使用 Xcode 本地签名安装。 |

安装前可选使用同一发布页附带的 `SHA256SUMS` 校验文件完整性：

```bash
sha256sum -c --ignore-missing SHA256SUMS
```

Linux 便携浏览器模式示例：

```bash
mkdir typologue && tar -xf Typologue-browser-web-x86_64-unknown-linux-gnu.tar -C typologue
node typologue/launch.mjs
# 如需自定义端口或数据目录：
node typologue/launch.mjs --port 18420 --data-dir ~/TypologueData
```

## 2. 下载并导入离线语言包（`.typopack`）

离线语言包为 Typologue 提供精选分级短课、完整公版文学长文、离线词典（JMdict / Tomoshi、ECDICT / WordNet / CMUdict、KRDict）、汉字部件拆分、语法规则、日语宽容罗马音映射表以及随包朗读音频。

### 第一步：下载语言包

前往 [Typologue/typologue-resources](https://github.com/Typologue/typologue-resources) 发布页下载 `.typopack` 归档及校验文件 `SHA256SUMS`：

- 最新资源发布（含 `.typopack` 语言包与离线模型）：[typologue-resources/releases/latest](https://github.com/Typologue/typologue-resources/releases/latest)
- 全部历史资源版本：[typologue-resources/releases](https://github.com/Typologue/typologue-resources/releases)
- 如需本地自行编译语言包：[语言包定义目录](https://github.com/Typologue/typologue-resources/tree/main/language-packs/definitions) · [构建脚本目录](https://github.com/Typologue/typologue-resources/tree/main/scripts)

按需选择适合你的版本：

| 语言包档位 | 典型体积 | 包含内容与适用人群 |
| --- | --- | --- |
| `typologue-starter.typopack`（推荐） | 约 170–180 MB | 包含日语、英语、韩语 14 篇精选短课、2 部完整日语公版长文、常用离线词典子集、日语宽容罗马音表与随包音频，适合绝大多数日常学习者。 |
| `typologue-expanded.typopack` | 约 840–850 MB | 在 `starter` 全部内容基础上扩展全量离线词典与 Tatoeba 双语例句检索库，适合高频查阅生僻词与海量例句的进阶学习者。 |
| 单语种交换包（如 `typologue-korean-starter-*.typopack`） | 约 12 MB 起 | 仅包含单一学习语种的词典与入门课程，适合只想专注某一门语言、节省磁盘空间的用户。 |

下载后可选在终端校验完整性：

```bash
sha256sum -c --ignore-missing SHA256SUMS
```

### 第二步：在 Typologue 中导入语言包

1. 启动 Typologue，点击主导航中的 **资源**。
2. 点击 **导入资源**，在系统文件选择器中选中下载好的 `.typopack` 文件。
3. 在导入预览页确认语言包名称、版本、校验状态与预计占用空间，点击确认导入。
4. 导入完成后按提示重启应用（或重载页面），即可在 **练习** 与 **发现** 中看到全部课程、长文与离线词典。

> 提示：导入完成后你可以勾选「安装成功后删除原始下载文件」，或在确认无误后手动清理原始 `.typopack` 归档以释放存储空间。

## 3. 按需获取其他可选离线模型

除基础语言包外，Typologue 还支持三类完全可选的本地扩展模型，均通过 **资源 -> 导入资源** 统一管理：

- 专用离线翻译模型（`TranslationModel`，`.tar`）：可直接从 [typologue-resources/releases](https://github.com/Typologue/typologue-resources/releases) 下载，或通过 Git LFS 从 [typologue-resources/translation-models](https://github.com/Typologue/typologue-resources/tree/main/translation-models) 获取（含 `ja-en`、`en-zh-CN`、`ko-en` 三个 INT8 量化 OPUS-MT 归档，每个约 83–86 MB）。导入后配合本地 CTranslate2 运行程序即可在无大模型时离线翻译任意句子。
- 离线神经朗读语音包（`SpeechModel`，`.tar`）：可直接从 [typologue-resources/releases](https://github.com/Typologue/typologue-resources/releases) 下载，或通过 Git LFS 从 [typologue-resources/speech-models](https://github.com/Typologue/typologue-resources/tree/main/speech-models) 获取（含英语 VCTK 与韩语 Mimic 3 KSS 两个 Sherpa-ONNX VITS 归档，每个约 64–77 MB）。未安装时应用会自动回退至随包音频或操作系统自带语音。
- 本地离线语言模型（`LanguageModel`，GGUF）：用于完全离线生成整篇课文概览、上下文词义消歧与语境语法提示（推荐 Qwen2.5-1.5B 或 Qwen3-4B Q4_K_M）。可参考 [typologue-resources/scripts/fetch.py](https://github.com/Typologue/typologue-resources/blob/main/scripts/fetch.py) 与 [typologue-resources README](https://github.com/Typologue/typologue-resources#download-and-run-local-models) 获取并封装导入；如果不希望占用本地算力与磁盘，也可以直接在 **设置 -> 远端大模型** 中配置第三方大模型 API 或订阅登录，详见 [03. 导入内容、资源、远端模型与备份](03_Import_Resources_Settings_and_Backup.md)。

## 下一步

安装好软件本体（以及可选语言包）后，请继续阅读 [01. 核心学习流程：选课、打字、宽容输入与长文分段](01_Core_Study_Workflow.md) 开始第一篇练习。
