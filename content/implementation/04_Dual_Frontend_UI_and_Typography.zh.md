# 双前端与中日韩排版

Typologue 在同一个 Rust 核心引擎与同一套中英文词条目录（`app/shared/i18n/`）之上并行提供 Web（`TypeScript` + `Vite`）与 Flutter（`Dart` + `CanvasKit` / `Skia`）两套完整前端。本章介绍双前端的实现对照、中日韩多层注音与标点防孤立排版算法、统一深浅色主题，以及键盘焦点与无头视觉回归机制。

## 双前端实现对照

| 对比维度 | Web 前端（`app/web/`） | Flutter 前端（`app/flutter/`） |
| --- | --- | --- |
| 渲染方式 | 原生 HTML5 DOM + 无框架轻量模板 + CSS Grid / Flexbox（14,130 行） | Dart 组件树 + CanvasKit / Skia 自绘光栅化（27,976 行） |
| 本地即时输入预览 | 直接加载 `app/web/public/typologue-input-preview.js` | 在 `app/flutter/lib/input_preview.dart` 中实现同构状态机并保持单测对齐 |
| 键盘与输入法捕获 | `typologue-study-keyboard.js` 协调实体按键直输与系统输入法输入框 | `FocusNode` 焦点树配合按需透明 `TextField` 切换实体按键与触屏输入法 |
| 光标平滑动效 | Web Animations API（`movePassageCaret`，$90\text{ ms}$ `ease-out`，遵循减少动态效果设置） | 自定义 `PassageCaret` 叠加绘制层与同行平滑插值 |
| 安装包特点 | 体积最轻，直接复用操作系统原生字体渲染 | 内置 CanvasKit 渲染器与 `Noto Sans CJK` 字体，在各系统上呈现像素级一致排版 |

两套前端采用统一的响应式断点：宽屏（$\ge 768\text{ px}$）展示左侧导航栏与多列卡片或左右双栏工作区；竖屏（$< 768\text{ px}$）切换为底部五项导航栏，并将课文概览“开始练习”等主操作按钮固定在导航栏上方，避免被遮挡。

## 中日韩注音与标点防孤立排版算法

外语打字阅读界面最常见的四类排版瑕疵是：行首孤立出现句号（`。`）、纯假名词汇上方的罗马音悬空偏高、对话说话人标签与正文之间被撑出大段空白，以及动态罗马音提示变长时整行文字上下抖动。Web 与 Flutter 两端采用确定性排版规则彻底解决这四个问题：

### 1. 行尾标点不可拆分绑定

- Web 端（`app/web/src/reading.ts`）：`isTrailingPunctuation` 识别全部中日韩与西文闭合及行尾标点（`。、！？．，：；」』）】〉》〕・…”’.,!?;:)]`），`groupTrailingPunctuation` 将前一个词单元与紧邻的一个或多个行尾标点包裹进 `<span class="reading-cluster">`（`display: inline-flex; flex-wrap: nowrap; align-items: flex-end`）。
- Flutter 端（`app/flutter/lib/reading.dart`）：`groupTrailingPunctuationWidgets` 将词的末尾片段与行尾标点组件放进不可折行的 `Row(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.end)`。
- 实际效果：无论窗口宽度如何缩放，折行永远落在词与词之间，`ください。` 始终整体换行，绝不在行首留下孤零零的句号。

### 2. 空注音轨道折叠与零基线断层

- 自动折叠空白注音行：Web 端 `.reading-core` 默认采用 `15px 16px auto` 三行网格（罗马音 / 假名 / 正文），遇到纯假名或关闭罗马音的词项自动切换为 `.no-kana`（`15px 0px auto`）或 `.no-romaji`（`0px 16px auto`）；Flutter 端 `ReadingWord` 仅在对应注音非空时分配 $16\text{ px}$ 槽位，使 `いらっしゃいませ`、`ください` 等纯假名词上方的罗马音紧贴假名，不再悬空 $16\text{ px}$。
- 消除 CSS `inline-grid` 匿名行框撑高：CSS 规范将 `inline-grid` 的基线定在第一行（`.reading-romaji`），若外层 `.reading-group` 使用 `inline-block`，继承的行高会把整个词块向下顶出 $27\text{--}50\text{ px}$，导致说话人（`店員` / `客`）与正文脱节。改为 `display: inline-flex; align-items: flex-end` 后彻底消除了基线撑高，标准学习与专注模式下说话人至罗马音间距稳定收紧至 `5.81 px`。
- 正文上方大号滑动打字序列条：摒弃原先词下方偏小的 $11\text{--}12\text{ px}$ 行内按键提示，Web 端（`window.typologueInputPreview.slidingWindow` 与 `.focus-typing-strip`）与 Flutter 端（`TypingSequenceWindow.compute` 与 `FocusTypingStrip`）在标准学习模式和专注模式的正文上方统一渲染固定高度的大号等宽滑动序列条（手机竖屏 `26 px`、上限 `6` 字母；宽屏桌面 `28–36 px`、上限 `12` 字母）。窗口以当前待敲字母为中心并保持其全不透明，截断边界字母按 `0.24` / `0.56` / `0.80` 透明度渐隐，当日语宽容罗马音在 `irasshaimase` 与 `iraltusyaimase` 之间动态切换时下方正文行保持零垂直跳动。

### 3. 窄屏长词按读音切片安全折行

当移动端窄屏下某个多汉字长词（带经校验的 `readingFragments`）超出单行可用宽度时，Web `observeReadings` 与 Flutter `ReadingWord.layout` 会自动沿对齐的读音切片折行，同时保持打字光标、活动高亮与点击查词范围不变。

## 统一深浅色主题与跨端细节对齐

Web CSS 变量与 Flutter `StudyPalette`（`app/flutter/lib/appearance.dart`）共用完全一致的语义色板（浅色：背景 `#f5f4f9`、纸面 `#fcfaf7`、卡片 `#ffffff`、边框 `#e2dfeb`、主色 `#5141b8`；深色：背景 `#171622`、纸面 `#25222c`、卡片 `#211f2d`、边框 `#49435b`、主色 `#bfb3ff`），统一 $9\text{ px}$ 圆角、浅色未开启开关的 `#8e8da2` 清晰对比轨道、Flutter“发现”页 `IntrinsicHeight` 等高卡片行、Web 远端模型表单局部事件隔离（`app/web/src/remote-llm.ts`）以及 Flutter 下拉菜单显式继承 `TypologueCJK` 中日韩字体（`app/flutter/lib/remote_llm.dart`）。

## 双端与响应式实机截图对照

### 课文概览（宽屏与竖屏）

![Web 端课文概览宽屏](../screenshots/web-overview-tea-wide.png)

![Web 端课文概览竖屏](../screenshots/web-overview-tea-portrait.png)

### 专注模式（Web 宽屏、Web 竖屏与 Flutter 宽屏）

![Web 端专注模式宽屏](../screenshots/web-focus-tea-wide.png)

![Web 端专注模式竖屏](../screenshots/web-focus-tea-portrait.png)

![Flutter 端专注模式宽屏](../screenshots/flutter-focus-tea-wide.png)

### 竖屏标准学习与深色主题

![Web 端竖屏标准学习](../screenshots/web-study-tea-portrait.png)

![Web 端深色主题标准学习](../screenshots/web-study-tea-dark-wide.png)

### 设置界面双端对等（浅色、深色与竖屏）

![Web 端设置浅色宽屏](../screenshots/web-settings-wide.png)

![Flutter 端设置浅色宽屏](../screenshots/flutter-settings-wide.png)

![Web 端设置深色宽屏](../screenshots/web-settings-dark-wide.png)

![Flutter 端设置深色宽屏](../screenshots/flutter-settings-dark-wide.png)

![Flutter 端设置竖屏](../screenshots/flutter-settings-portrait.png)

### 发现、导入与收藏界面双端对等

![Web 端发现课文](../screenshots/web-discover-wide.png)

![Flutter 端发现课文与分栏预览](../screenshots/flutter-discover-wide.png)

![Web 端导入课文](../screenshots/web-import-wide.png)

![Flutter 端导入课文](../screenshots/flutter-import-wide.png)

![Web 端收藏与笔记详情](../screenshots/web-personal-favorites-wide.png)

![Flutter 端收藏页面](../screenshots/flutter-personal-wide.png)

### 远端 API 配置与按场景模型路由

![Flutter 端课文解读设置入口](../screenshots/flutter-analysis-settings-wide.png)

![Web 端 API 配置编辑器手机竖屏](../screenshots/web-api-profile-editor-portrait.png)

![Web 端模型路由手机竖屏](../screenshots/web-model-routing-portrait.png)

![Flutter 端模型路由手机竖屏](../screenshots/flutter-model-routing-portrait.png)

## 键盘焦点恢复与无头排版几何校验

- 显式焦点恢复锚点：Web 通过 `data-study-focus` 与焦点恢复表、Flutter 通过按业务键索引的 `FocusNode` 表记录入口位置，从“语言要素”、“原句上下文”、笔记编辑器或各类选择器返回时精确还原焦点与列表滚动位置；同时 Web 在窄屏标准学习下配置 `:root.standard-study { scroll-padding-block-end: var(--compact-navigation-space); }`，即使在 `200%` 浏览器缩放下也能保证获焦按钮不被底部导航遮挡。
- 自动化截图与几何断言：`app/scripts/smoke_linux.py` 驱动真实 Tauri WebKitGTK 窗口与 Chrome / Firefox 验证交互流程，`app/scripts/capture_docs_screenshots.py` 自动采集全部 47 张界面截图刷新 `content/screenshots/`，并同步校验 `speakerToRomajiGap < 10 px`、`baseToPunctDiff <= 1.0 px` 等像素级排版指标。
