# 04. 双前端实现、排版引擎与无头视觉回归

Typologue 同时维护 Web（TypeScript + Vite）与 Flutter（Dart + CanvasKit/Skia）两套前端，共享同一 Rust 核心引擎与同一套中英文国际化词条库（`app/shared/i18n/`）。本章记录双前端的代码结构、响应式布局策略、中日韩注音与标点防孤立排版算法、主题系统以及无头自动化视觉回归机制。

## 4.1 双前端架构对照与共享逻辑复用

| 维度 | Web 前端（`app/web/`） | Flutter 前端（`app/flutter/`） |
| --- | --- | --- |
| 渲染管线 | 原生 HTML5 DOM + 零框架轻量模板 + CSS Grid/Flexbox（14,130 行） | Dart Widget 树 + CanvasKit/Skia 跨平台一致光栅化（27,976 行） |
| 共享输入预览 | 直接加载 `app/web/public/typologue-input-preview.js` | `app/flutter/lib/input_preview.dart` 镜像同构算法并保持单元测试一致 |
| 键盘与 IME 捕获 | `typologue-study-keyboard.js` 协调直接键入与隐藏/显式 IME 输入框 | `FocusNode` + 条件透明 `TextField`（物理键直通与触屏/IME 切换） |
| 光标平滑动效 | Web Animations API（`movePassageCaret`，90 ms `ease-out`，尊重减少动效偏好） | `PassageCaret` 自定义渲染叠加层与平滑插值 |
| 无包构建特性 | 轻量原生 WebView 壳，不含额外渲染引擎与 CJK 字体，包体最小 | 内置 Flutter CanvasKit 渲染器与 Noto Sans CJK 字体，跨平台像素级一致 |

两套前端在信息架构上严格 1:1 对齐：宽屏（`$\ge 768\text{ px}$`）采用左侧导航栏 + 主内容双栏/多列卡片布局；竖屏（`$< 768\text{ px}$`）切换为底部 5 项导航栏（练习 / 发现 / 收藏 / 资源 / 设置），长操作页（如课文概览的「开始练习」）固定吸底避免被底部导航遮挡。

## 4.2 中日韩注音与标点集群排版引擎

外语阅读打字界面最常见的视觉瑕疵包括：行首出现孤立句号（`。`）、纯假名词汇上方罗马音悬空留白、说话人标签与正文之间出现巨大空白断层，以及宽容提示切换时整行文字上下跳动。Typologue 在 Web 与 Flutter 两端同步实现了确定性排版算法彻底消除这些问题。

### 1. 尾随标点不可拆分集群（Trailing Punctuation Clustering）

- Web 端（`app/web/src/reading.ts`）：`isTrailingPunctuation` 匹配全部中日韩与拉丁行尾标点（`。、！？．，：；」』）】〉》〕・…”’.,!?;:)]`），`groupTrailingPunctuation` 将紧随词汇单元的一个或多个尾随标点包裹进 `<span class="reading-cluster">`（`display: inline-flex; flex-wrap: nowrap; align-items: flex-end;`）。
- Flutter 端（`app/flutter/lib/reading.dart`）：`groupTrailingPunctuationWidgets` 将相邻词项的最后一个片段与尾随标点组件绑定至不可折行的 `Row(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.end)`。
- 效果：在任何视口宽度或缩放比例下，折行永远发生在词与词之间，`ください。` 整体换行而不会产生孤立句号。

### 2. 空注音轨折叠与零基线断层

- 折叠空轨道：Web 端 `.reading-core` 默认采用三行网格 `15px 16px auto`（罗马音 / 假名 / 正文），对纯假名或无罗马音词项附加 `.no-kana`（`15px 0px auto`）与 `.no-romaji`（`0px 16px auto`）；Flutter 端 `ReadingWord` 仅在对应注音非空时渲染 16 px 高度槽位。纯假名词汇（如 `いらっしゃいませ`、`すみません`、`ください`）上方的罗马音紧贴正文，不再悬空 16 px。
- 消除 Web `inline-grid` 基线撑高断层：CSS 规范规定 `inline-grid` 的基线位于第一网格行（即 `.reading-romaji`）；当父级 `.reading-group` 使用 `display: inline-block` 时，内部匿名行框的 `line-height`（标准练习为 `1`，专注模式继承 `.line` 的 `2.15` 即 `90.8 px`）会将整个词块向下推移 27–50 px，造成说话人标签（`店員` / `客`）与正文严重脱节。将 `.reading-group` 改为 `display: inline-flex; align-items: flex-end;` 后完全消除了匿名行框基线撑高，实测标准练习与专注模式下的说话人至罗马音间距同步收紧至精确的 `5.81 px`。
- 0 px 标点基线对齐与零跳动提示槽：所有可键入词项与尾随标点均预留一致的 `18 px` 底部按键提示槽（Web 为 `.reading-keyline` 配合 `.reading-cluster > .unit:not(.reading-item) { margin-bottom: 18px; }`，Flutter 为 `SizedBox(height: 18)`），实测标点与词项底边像素差 `0.000 px`，实时提示在 `irasshaimase` 与 `iraltusyaimase` 之间切换时垂直位移 `0.000 px`。

### 3. 长词自动拆片折行

当移动端窄屏下单个长词（含多个读音片段 `readingFragments`）超过容器宽度时，Web 的 `observeReadings`（`reading.ts`）与 Flutter 的 `ReadingWord.layout`（`reading.dart`）自动将整词切换为按语义读音片段拆分折行，同时保持光标位置、高亮态与键盘点击查词语义不变；若单个片段本身仍超出极窄视口，则降级为局部横向可滚动容器并保留裁剪光标指示器。

## 4.3 跨端视觉一致性与统一主题系统

Web 与 Flutter 双前端在主题色板、控件样式与布局细节上保持严格一致：

- 浅色与深色双主题色板：Web CSS 变量与 Flutter `StudyPalette`（`app/flutter/lib/appearance.dart`）共享完全一致的色值语义（浅色背景 `#f5f4f9`、纸面 `#fcfaf7`、卡片 `#ffffff`、柔和边框 `#e2dfeb`、主色 `#5141b8`；深色背景 `#171622`、纸面 `#25222c`、卡片 `#211f2d`、边框 `#49435b`、主色 `#bfb3ff` / 操作色 `#6651c2`）。
- Flutter 统一控件主题：在 `StudyPalette._theme()` 中集中声明 `outline` / `outlineVariant`、`inputDecorationTheme`（9 px 圆角、面板填充色与柔和边框）、`outlinedButtonTheme`（统一 9 px 圆角与正文色）与 `switchTheme`（确保浅色模式下未开启开关轨道使用 `#8e8da2` 配合白色滑块，具备清晰对比度，与 Web 开关 1:1 一致）。
- 卡片与表单布局对等：移除宽屏「我的练习」的 790 px 宽度上限；Flutter「发现课文」改用 `IntrinsicHeight` 等高行避免卡片参差不齐；设置页顶部三卡统一加粗标题，下方「界面语言 / 外观」双端均采用单行横向对齐；导入页多行「原文」输入框设置 `alignLabelWithHint: true` 顶部对齐；收藏页分段标签取消内部双重边框。
- 远端 LLM 工作台双端工程细节：Web 端由独立模块化控制器 `app/web/src/remote-llm.ts` 托管 `#remote-llm-page`，并在全局 `app.addEventListener("change")` 中显式排除 `#remote-llm-page` 防止表单变更误触全局重绘，同时在 `api-profile-editor` 处于编辑态时抑制后台刷新覆盖用户输入；Flutter 端由 `app/flutter/lib/remote_llm.dart` 的 `RemoteLlmWorkspace` 承载全部 3 个子视图，下拉控件显式通过 `Theme.of(context).textTheme.bodyMedium?.copyWith(...)` 继承 `TypologueCJK` 字体族，避免 CanvasKit 下拉框内中文回退至无 CJK 字形的默认字体。

## 4.4 响应式与双端界面实机截图对照

### 课文概览（宽屏与竖屏）

![Web 端课文概览宽屏](../screenshots/web-overview-tea-wide.png)

![Web 端课文概览竖屏](../screenshots/web-overview-tea-portrait.png)

### 专注模式（Web 宽屏、Web 竖屏与 Flutter 宽屏）

![Web 端专注模式宽屏](../screenshots/web-focus-tea-wide.png)

![Web 端专注模式竖屏](../screenshots/web-focus-tea-portrait.png)

![Flutter 端专注模式宽屏](../screenshots/flutter-focus-tea-wide.png)

### 移动端竖屏标准练习与深色主题练习

![Web 端竖屏标准练习](../screenshots/web-study-tea-portrait.png)

![Web 端深色主题标准练习](../screenshots/web-study-tea-dark-wide.png)

### 设置界面双端对等（浅色、深色与竖屏）

![Web 端设置浅色宽屏](../screenshots/web-settings-wide.png)

![Flutter 端设置浅色宽屏](../screenshots/flutter-settings-wide.png)

![Web 端设置深色宽屏](../screenshots/web-settings-dark-wide.png)

![Flutter 端设置深色宽屏](../screenshots/flutter-settings-dark-wide.png)

![Flutter 端设置竖屏](../screenshots/flutter-settings-portrait.png)

### 导入、发现与收藏界面双端对等

![Web 端发现课文](../screenshots/web-discover-wide.png)

![Flutter 端发现课文与分栏预览](../screenshots/flutter-discover-wide.png)

![Web 端导入课文](../screenshots/web-import-wide.png)

![Flutter 端导入课文](../screenshots/flutter-import-wide.png)

![Web 端收藏与笔记详情](../screenshots/web-personal-favorites-wide.png)

![Flutter 端收藏标签页](../screenshots/flutter-personal-wide.png)

### 远端 API 配置、编辑器与模型路由（宽屏与竖屏对等）

![Flutter 端课文解读设置入口](../screenshots/flutter-analysis-settings-wide.png)

![Web 端 API 配置编辑器手机竖屏](../screenshots/web-api-profile-editor-portrait.png)

![Web 端模型路由手机竖屏](../screenshots/web-model-routing-portrait.png)

![Flutter 端模型路由手机竖屏](../screenshots/flutter-model-routing-portrait.png)

## 4.5 键盘焦点状态机与无头视觉回归

两套前端均针对纯键盘用户维护显式焦点恢复锚点（Web 使用 `data-study-focus` 标记与焦点恢复表，Flutter 使用按业务键索引的 `FocusNode` 映射）：

- 从课文回顾进入「语言要素」或「原句上下文」再按「返回」时，焦点精确回到触发按钮并恢复列表滚动位置。
- 在 200% 浏览器缩放下的窄屏标准练习中，Web 通过 `:root.standard-study { scroll-padding-block-end: var(--compact-navigation-space); }` 防止聚焦语法按钮被底部导航遮挡。
- 无头测试与截图闭环：`app/scripts/smoke_linux.py`（13,593 行）驱动真实 Tauri WebKitGTK 窗口与 Chrome/Firefox 浏览器验证全部关键交互；`app/scripts/capture_docs_screenshots.py` 自动对全部 47 个核心页面（含远端 API 配置、编辑器、连接校验与模型路由的宽屏/竖屏视图）截图并原地覆写 `docs/screenshots/`，结合 DOM 几何断言（如 `speakerToRomajiGap < 10 px`、`baseToPunctDiff <= 1.0 px`）将排版质量纳入发布门禁。
