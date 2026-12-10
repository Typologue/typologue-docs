# Typologue —— 跨平台产品产品设计

[运行时与语言包规范](architecture/runtime-and-language-packs.md)定义了无包应用运行时、可选前端以及可移植的外部语言包契约。历史发布里程碑与已退出的设计方案统一维护在 [CHANGELOG.md](../CHANGELOG.md) 中。

## 产品愿景

Typologue 既是一款外语文学阅读应用，也是一款围绕同一打字动作构建的语言学习应用。读者在原版经典作品中逐句输入以保持与文本的深度投入，并在作品语境中自然学习语言。[产品愿景与核心原则](product/vision-and-prd.md#1-product-vision-and-core-principles)

简短对话与长篇阅读互为补充，为学习者提供听力、发音及对话轮次衔接的练习。学习设计部分记录了如何甄选对话，以及如何从教材、访谈与影视作品中获取素材。[通过对话练习听说](product/vision-and-prd.md#13-speaking-and-listening-through-dialogue)

Qwerty Learner 是键盘驱动型词汇练习的核心对标产品。市场调研同时将日语打字工具、整书跟打产品与语境阅读器同 Typologue 规划的学习流程进行了对比分析。[竞品格局与产品定位](product/competitive-landscape.md)

本目录汇集了产品需求、命名决策、系统架构、数据契约、路线图、配置模板，以及竖屏与宽屏线框图。

[开发进度](../DEVELOPMENT_PROGRESS.md)对照路线图追踪实现与验收状态。[开发交接](../HANDOFF.md)记录当前构建检查点、已知缺陷以及下一轮验证计划。

## 1. 产品命名

最终应用名称为 `Typologue`，已由产品负责人于 2026-12-06 确认。`Typereed` 为历史候选名称，仅保留用于说明命名理据。关于最终决策、候选含义、权衡过程、历史淘汰记录及待定命名事项，详见 [05. 产品命名与决策记录](product/naming.md)。

## 2. 目标平台范围

- 五大主力原生平台（当前实施范围）：桌面端（`Windows`、`Linux`、`macOS`）与移动端/平板（`Android`、`iOS` / `iPadOS`）。
- 桌面端双形态交付能力：解耦的引擎与界面边界使桌面端构建（如 `Linux`、`Windows` 或 `macOS`）既可以作为独立的原生桌面壳应用发布（`Backend Engine + Native/WebView UI`），也可以作为本地无头守护进程运行（`Backend Engine + Local HTTP/WebSocket Server`，通过 `Chrome` 或 `Firefox` 访问 `127.0.0.1`）。
- 延后探索（`TBD`）：脱离原生引擎二进制文件的免安装纯浏览器独立构建（由 `Chrome` / `Firefox` 运行 `WebAssembly` / `WebGPU` 或 `Node.js` 推理）有意延后至五大原生平台成熟后再推进。

## 3. 目录结构

`docs/design/` 存放产品产品设计与响应式线框图，自顶向下划分为三个逻辑层次（`product/`、`architecture/`、`subsystems/`）。项目进度（`DEVELOPMENT_PROGRESS.md`）、发布交接（`HANDOFF.md`）、变更日志（`CHANGELOG.md`）与验证记录（`verification/`）位于 `docs` 仓库顶层，与 `guide/` 和 `implementation/` 并列。

```text
docs/design/
├── README.md                              # Overview, platform scope, and directory map
├── product/
│   ├── vision-and-prd.md                  # Cross-platform PRD, responsive UI specs, and engine-UI architecture
│   ├── naming.md                          # Product name decision record and rationale
│   ├── competitive-landscape.md           # Benchmark analysis, market alternatives, and differentiation
│   └── roadmap.md                         # Core delivery plan and deferred features
├── architecture/
│   ├── tech-stack.md                      # Shared responsive UI, native backends, and zero-cost resources
│   ├── domain-schema.md                   # Articles, text units, learning data, and practice semantics
│   ├── storage-and-backup.md              # Local SQLite schema, revision retention, checkpoints, and backups
│   ├── engine-protocol.md                 # Framework-independent operations, events, and payloads
│   ├── runtime-and-language-packs.md      # Packless app runtime and portable external language pack contract
│   └── i18n-catalog.md                    # Interface message catalog contract (JSON files live in app/shared/i18n/)
├── subsystems/
│   ├── segmented-study-and-pace.md        # Daily target, long-work portions, and local pace estimates
│   ├── knowledge-graph-and-notes.md       # Vocabulary review, cross-article links, favorites, and notes
│   ├── local-analysis.md                  # Offline model tasks, scheduling, and article review
│   ├── local-agent-harness.md             # Warm inference, pack-embedded harness (H1/H2), and allowlisted public-dictionary lookup (H3)
│   └── remote-llm-and-routing.md          # Optional remote API/subscription profiles, strict JSON schemas, and per-task model routing
├── archive/
│   └── android_initial_notes.md           # Archived Android-specific low-level optimizations
└── wireframes/
    ├── preview.html                       # Paired gallery with viewport filters and scene navigation
    ├── README.md                          # Entry points, destination screens, and notes index
    ├── licenses/                          # License for the embedded Material Icons paths
    ├── notes/                             # Independent Markdown companion for every SVG
    ├── mobile/                            # Phone portrait screens (360 by 740)
    └── widescreen/                        # Corresponding 3:2 screens (1200 by 800)
```

## 4. Agent 快速上手指南

在 `../app/` 中启动实现工作前，请先查阅 `README.md`、`docs/` 下的全部编号文档（若针对 `Android` 原生目标进行调优，还需参阅 `docs/archive/android_initial_notes.md`），并打开 `wireframes/preview.html` 核对竖屏与 `3:2` 宽屏两套布局，再依据 `docs/product/roadmap.md` 搭建第一阶段脚手架。

## 5. 已采纳的设计指导

后续所有设计资产与工程实现均须遵循 [PRD 第 3.0 节](product/vision-and-prd.md#30-shared-icon-and-read-aloud-design-decisions)中关于单色 Material Icons 与语境化朗读控件的决策。完成任务前，须将新增的设计反馈记录到对应的有效规范文档中。

竖屏与宽屏界面均明确保留专注模式，与标准学习模式并行提供。其交互行为与状态连续性要求维护于 [PRD 第 3.1.B 节](product/vision-and-prd.md#b-focus-mode-01b_typing_practice_focussvg--01b_typing_practice_focus_widesvg)，交付与验收计划则在[实施路线图](product/roadmap.md)的第一阶段中持续追踪。

产品设计文档遵循自包含原则。已于 2026-12-06 采纳：产品需求、设计决策及其理据均完整保留在本目录内，不依赖任何本地 Agent 配置文件或记忆文件，确保规范脱离特定 Agent 的工作区配置仍可独立使用。

### 5.1 面向界面实现的线框图反馈

对照各界面对应的竖屏与宽屏线框图一并查阅下方关联规范。这些规范将已采纳的反馈直接转化为应用实现要求与验收检查项。

| 领域 | 已采纳的反馈 |
| --- | --- |
| 共享视觉与控件 | 使用本地打包的单色 Material Icons，将纯图标朗读按钮置于所播放内容的紧邻位置，并将解释性微文案保留在文档而非界面中。渲染两套布局以检查可读性与间距。[共享视觉设计](product/vision-and-prd.md#30-shared-icon-and-read-aloud-design-decisions) |
| 面向学习者的内容命名 | 在所有视图与无障碍标签中将学习内容统一标注为 `句子`、`单词` 与 `语法`。卡片术语仅保留用于内部界面组件。[面向学习者的内容命名](product/vision-and-prd.md#301-user-facing-content-names) |
| 打字与专注模式 | 保留单页阅读纸面与查词交互，同时保持当前打字状态完好无损。为连续按键提示中的每个按键单独着色，使读音与整词对齐，并在不可避免的换行处延续经校验的读音切分。针对 `ん` 的直接按键提示显示 `nn`。[直接输入进度提示](product/vision-and-prd.md#311-direct-input-progress-hints) · [单词读音与换行](product/vision-and-prd.md#312-word-readings-and-line-breaks) |
| 实时打字统计 | 在竖屏与宽屏上使用同一个共享开关控制节奏、准确率与错误数的显示，且不在专注模式中展示实时统计组。[实时打字统计](product/vision-and-prd.md#313-live-typing-statistics) |
| 学习语言设置 | 将通用控件与按语言区分的假名、罗马音与 IPA 选项分开配置。按每种学习语言的优先级顺序最多应用两种参考语言。[设置](product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [参考语言](product/vision-and-prd.md#341-reference-languages) |
| 每日学习量与长篇预览 | 按学习者自身节奏展示预估时长，并提供略高于或略低于目标的切换选项。以完整句子为单位切分，优先选择连贯的停顿点，并允许读者拖动起止双边界。展示清晰可读的灰色上下文、深色选中段落以及一项可选的对齐译文。[每日学习量与分段边界](subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries) · [文章预览](subsystems/segmented-study-and-pace.md#22-interactive-article-preview) |
| 资源与存储 | 展示各项资源体积，在总览中使用带标签的颜色区分占比，并按文章与组件维度列出缓存大小。在竖屏资源卡片上，为 `已安装` 与 `管理` 分配独立行，保留明显间距并采用紧凑按钮。[资源卡片](product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [存储管理](product/vision-and-prd.md#331-storage-management) |
| 资源导入 | 打开本地获取的资源文件，展示其实测体积与预估安装体积，并允许学习者选择在校验安装成功后自动删除该原始文件。[导入流程](product/vision-and-prd.md#332-importing-local-resource-files) · [存储格式](architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats) |
| 示例文本与学习状态 | 使用仓库内登记的真实原版文章作为篇章、查词与复习示例。在新分析结果陆续到达时，保持已就绪的摘要、单词与语法持续可见。为已完成分段保留篇章回顾与卡片复习功能。[练习与复习规范](product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · 文章样本（`resources/language-packs/definitions/ja/corpus/README.md`） |

## 6. Schema 与协议归属

领域记录、持久化与传输格式以及通信协议均须维护独立契约。修改应用自持 Schema 的实现前，须先在契约文档中记录变更。[领域 Schema](architecture/domain-schema.md) 归口定义实体标识与领域语义；[本地存储 Schema](architecture/storage-and-backup.md) 归口定义持久化结构与可移植性；[引擎协议](architecture/engine-protocol.md)归口定义操作、消息、兼容性与适配器行为。产品需求、运行时方案及实施计划均引用上述契约。

## 7. 线框图核验来源

使用[线框图画廊](wireframes/preview.html)对照检查各状态的竖屏与宽屏版本。画廊涵盖参考语言优先级、每日学习目标、单语与双语分段预览、练习前总览、流式分析状态、专注模式、篇章与卡片复习、可选的个人学习功能、资源安装、存储总览以及按文章统计的缓存大小。参考文章（`resources/language-packs/definitions/ja/corpus/README.md`）包含阅读与跨文章示例所使用的原文；提议新增线框图内容时，须一并保留所引用的原始素材。

使用[线框图路由与说明索引](wireframes/README.md)追踪每个控件对应的目标页面。每张线框图均配有独立的 Markdown 伴随说明文档，记录入口与退出路径、布局指导以及适用的已采纳约束，画廊也会直接链接至这些说明。

使用[中英文界面词条目录](architecture/i18n-catalog.md)将线框图中的固定文案与无障碍名称一致地落入代码实现。

内置单色图标路径源自 [Google Material Icons](https://github.com/google/material-design-icons)，依据 [Apache License 2.0](wireframes/licenses/material-icons.txt) 协议分发。
