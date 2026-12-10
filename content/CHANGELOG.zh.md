# 变更日志与历史设计归档

本变更日志汇总了所有历史发布里程碑、已取代的原型设计、目录迁移记录以及带版本号的打包基线，使主要的产品产品设计、技术实现文档与使用说明能够始终清晰地反映当前统一的软件形态。

特定时间点的测试实录与平台验证日志均原样保存在 [`verification/`](verification/draft-linux/README.md) 与 [`HANDOFF.md`](HANDOFF.md) 下。

---

## 2026-12-11 —— 自顶向下的文档重组与清理

- 移除 `design/docs/` 中按时间顺序临时编排的讨论前缀（`01_`–`14_`），将所有产品产品设计自顶向下重组为三个逻辑层次：`product/`（产品愿景与 PRD、命名方案、竞品格局、路线图）、`architecture/`（技术栈、领域 Schema、存储与备份、引擎协议、运行时与语言包）以及 `subsystems/`（分段学习与节奏、知识图谱与笔记、本地分析、本地语言小 Agent Harness、远端大模型与路由）。
- 将所有历史版本说明（`v0.1.0`–`v0.1.5-rc.14`、语言包修订版 `r1`–`r37`、Draft 1 原型笔记以及已废弃的内置语言包机制）统一归入本 `CHANGELOG.md`，使所有主文档严格聚焦于最终软件行为。
- 重组 `resources/` 目录结构，使其与引擎的 4 类外部资源一一对应（`language-packs/`、`language-models/`、`translation-models/`、`speech-models/`），并按语种或翻译方向进一步细分；同时将 `app/` 中硬编码的测试语言包子目录字面量替换为基于 `manifest.json` 的递归发现机制（`Pack::discover_in`）。
- 新增可复现的打包脚本（`resources/scripts/build_translation_models.py`、`resources/scripts/build_speech_models.py`），并提交经校验的 Git LFS `.tar` 归档包，覆盖专用离线翻译模型（`ja-en`、`en-zh-CN`、`ko-en` OPUS-MT INT8）与神经网络语音模型（`en` VCTK INT8、`ko` Mimic 3 KSS），且各目录均附带 `SHA256SUMS` 校验清单与获取指南。
- 修复各仓库在全新检出环境下的 CI 流水线：在 `app/scripts/test.mjs` 中于执行 `flutter analyze` 前先将 `app/shared/{i18n,kanji}` 暂存至 `app/flutter/assets/`，并将 MkDocs 站点源码迁至 `docs/content/`（`docs_dir: content`、`site_dir: site`），确保 `mkdocs build --clean -d site` 在 GitHub Pages 上顺利构建。
- 新增 `resources/.github/workflows/build-packs.yml`，实现脚本单元测试、`.typopack` 编译、`SHA256SUMS` 生成及 GitHub Release 发布的自动化。

---

## 2026-12-10 —— 三仓解耦、无包运行时与 CI 发布

### 已废弃的历史设计：内置入门语言包（`generated/pack/` 与 `TYPOLOGUE_BUNDLE_PACK`）

- 早期原型构建版本（`v0.1.0` 至 `v0.1.5-rc.14`）曾将编译后的 `starter` 语言包（含 `~178 MB` 课程、辞典子集与音频）直接暂存至 `app/src-tauri/generated/pack/`，并随桌面端安装包、Android APK 与 iOS 应用包一并打包，使首次启动的用户无需导入 `.typopack` 即可直接打开预置篇章。
- 该内置语言包设计现已废弃，原因在于它会导致每个安装包膨胀 100–180 MB，将辞典与课程内容更新与完整的五平台应用重新构建强耦合，并迫使学习者携带其并未学习语种的音频与语料。
- 现已替换为无包首次启动方案（`Pack::empty` / `typologue-empty`，仅含内存中的空辞典 Schema 且不内置任何语料），并改为在运行时严格从独立的 `resources` 仓库外部导入全部 4 类资源（`LanguagePack`、`LanguageModel`、`TranslationModel`、`SpeechModel`）。

### 仓库架构与构建流水线里程碑

- 将工作区解耦为三个彼此独立的仓库（`app/`、`docs/`、`resources/`），将构建必需的元数据（`i18n/`、`configs/`、字体、KanjiVG 与核心规则 Schema）迁入 `app/shared/`，在工作区根目录保留仅供 Agent 使用的规范文件（`AGENTS.md`），并彻底消除 `app/` 对 `resources/` 或 `docs/` 的所有编译期依赖。
- 将 `.gitignore`、构建与验证脚本以及现行文档中的统一构建产物目录由 `app/.artifacts/` 重命名为 `app/artifacts/`。
- 新增 `app/.github/workflows/build.yml`，覆盖全部 2 套前端（`web`、`flutter`）× 5 大平台（`linux`、`macos`、`windows`、`android`、`ios`），并锁定 SDK 版本（`Node 22.15.0`、`Rust 1.100.1`、`Flutter 3.50.2`、`Java 17`、`Android API 36 / Build-Tools 35.0.0 / NDK 30.0.16248370`、`Xcode 16.2`）。
- 新增 MkDocs Material 配置（`docs/mkdocs.yml`）、自定义品牌样式（`docs/styles/`）与 GitHub Pages 自动部署流程（`docs/.github/workflows/pages.yml`）。
- 在 `resources/.gitattributes` 中新增基于通配符与扩展名的 Git LFS 追踪规则，用于管理大体积二进制模型、语言包、音频、归档文件、字体及静态古典语料。

---

## 2026-12-10 —— 本地语言小 Agent Harness 与基于语言包白名单的公开辞典查询

- 在 `Qwen2.5-0.5B`、`Qwen2.5-1.5B` 与 `Qwen3-4B-Instruct-2507`（`Q4_K_M`）上完成了 186 次受控 CPU（`Intel i5-12500H` AVX2）基准评测，确立了 Harness 四大铁律（参见 [`design/verification/local-llm-harness-and-web-agent-eval.md`](verification/local-llm-harness-and-web-agent-eval.md)）。
- 实现桌面端按需懒启动的常驻温热推理工作进程（由 `WarmServer` 在回环地址上托管 `llama-server`，配合 `0600` 权限密钥文件、`--cache-reuse 64`、60 秒空闲 TTL 自动卸载以及 `llama-completion` 回退机制）。
- 实现解耦式单 Token GBNF 枚举词义消歧（`H1`，将 `Qwen2.5-1.5B` 的词义消歧准确率由 `0/14` 提升至 `13/14`）、事实清单（Fact-Sheet）加无花括号翻译及有界单次修复机制（`H2`，将 `1.5B` 提升至 `11/11`），以及可选启用的语言包白名单公开辞典查询（`H3`，默认关闭，支持 6 个 HTTPS 公开数据源、确定性读音、IPA 与罗马音键锚定及 30 天 SQLite 缓存）。

---

## 2026-12-10 —— 可选第三方远端大模型 API 与 OAuth 订阅路由

- 实现统一的远端服务商配置档（`openai_compatible`、`anthropic`、`gemini`），支持 API 密钥与 OAuth 2.0（PKCE 回环与设备码流程）订阅认证，并将凭证独立存放于不随便携备份导出的隔离凭证表中。
- 在全部 5 类可独立路由的任务（`sentenceTranslation`、`articleSummary`、`contextualAnalysis`、`segmentationTokenization`、`wordSpelling`）上强制启用严格结构化 JSON 输出（`json_schema` strict / 强制工具调用 / `responseSchema`）与默认思维链抑制（`reasoningControl: "off"`），并提供透明的 `fallbackToLocal` 本地回退。

---

## 2026-12-06 – 2026-12-10 —— 原型版本发布（`v0.1.0` – `v0.1.5-rc.14`）与语言包演进（`r1` – `r37`）

### 语言包修订里程碑

- `r1`–`r28`：确立 Format-1 `.typopack` 清单格式，完成 JMdict / Tomoshi / ECDICT / CMUdict / WordNet 3.1 / KANJIDIC2 / KRDict 的 SQLite 编译，接入 Lindera IPADIC 日语形态分析（`r10`）、公开语法与等级目录（`r11`–`r15`）、OpenJLPT 映射（`r22`）、按读音限定的日语义项（`r24`），以及附带校订注音的青空文库完整作品（《我是猫》与《猫的事务所》）（`r28`）。
- `r29`–`r36`：将 VOA Learning English Level 1 系列课程扩充至第 6 课并配齐原声录音（`r29`、`r30`、`r33`、`r35`），新增 2 课韩语图书馆对话系列（`r34`），并新增 2 课日语咖啡馆对话系列及 65 条 Open JTalk 合成 WAV 音频（`r36`）。
- `r37`：内置完整的标准日语输入法宽容罗马音映射表（`romaji/japanese-romaji.json`、`kind: "romaji"`、5,461 字节、SHA-256 `ba02bb3f30105a73526121bd3d3c3855c6bc8731d6eb7e2a3f1656c797273cc8`），在 563,649 个日语单元上的直接假名图覆盖率达到 99.96%，并对全部 222 例校订与 Open JTalk 例外项实现反向罗马音还原，且无任何前缀冲突。

### 原型应用里程碑（`v0.1.0` – `v0.1.5-rc.14`）

- `v0.1.0`–`v0.1.2`：推出首个 Linux Tauri Web / Flutter 原型；自 `v0.1.1` 起引入可重定位的 Ubuntu 22.04 Jammy `glibc 2.35` sysroot（将 ELF 导入符号约束在 `<= GLIBC_2.34`）。
- `v0.1.3`–`v0.1.4`：新增本地 GGUF 篇章概览生成、完整长篇作品选段学习、实时打字统计以及跨文章回顾复习。
- `v0.1.5-rc.1`–`rc.14`：强化 EPUB 导入、备份与恢复、Android 16 KiB ZIP/ELF 对齐、扩展翻译物理单位校验、跨前端阅读排版（行尾标点聚类、零基线间隙、`StudyPalette` 视觉对齐）以及基于无头 Chrome 158 的 47 屏自动化视觉回归测试。

历史 `v0.1.5-rc.14` 候选版本校验基线（位于无包化三仓拆分前的干净标签 `4a6edf6d12cc819fcd654a9953f8af3f3240ccef`，内置 `starter-r37` 共 1,074 个负载文件）：

| 历史 RC14 交付物 | 平台 | 字节数 | SHA-256（前 16 位十六进制） |
| --- | --- | ---: | --- |
| `Typologue_0.1.5_amd64-web.deb` | Linux x86-64 Web | 83,132,142 | `e14300171d165da9` |
| `Typologue_0.1.5_amd64-flutter.deb` | Linux x86-64 Flutter | 107,856,856 | `a6785da227669076` |
| `Typologue-browser-web-x86_64-unknown-linux-gnu.tar` | Linux x86-64 Web 浏览器版 | 193,863,680 | `7ed7b23b5aee7aca` |
| `Typologue-browser-flutter-x86_64-unknown-linux-gnu.tar` | Linux x86-64 Flutter 浏览器版 | 253,102,080 | `769dfb99d2cfe267` |
| `Typologue_0.1.5_aarch64-web.apk` | Android ARM64 Web | 149,424,894 | `6b1624f6271c3226` |
| `Typologue_0.1.5_aarch64-flutter.apk` | Android ARM64 Flutter | 178,014,974 | `92cda98dd8391f9a` |
