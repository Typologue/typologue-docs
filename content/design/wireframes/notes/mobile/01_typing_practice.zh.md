# 常规精读（竖屏）

通过打字输入阅读原文片段，并在不中断输入循环的前提下查阅已就绪的语言辅助信息。

[SVG](../../mobile/01_typing_practice.svg) · [横屏布局说明](../widescreen/01_typing_practice_wide.md) · [预览画廊](../../preview.html#study)

## 进入与返回

- 从 [语法准备中](01d_typing_grammar_pending.md) 通过`准备完成`进入。
- 从 [专注模式](01b_typing_practice_focus.md) 通过`退出专注模式 / Esc`进入。
- 从 [专注查词](01c_focus_word_lookup.md) 通过`退出专注模式`进入。
- 从 [我的练习](01e_practice_library.md) 通过`继续练习`进入。
- 从 [当前句子](01f_study_sentence.md) 通过`语法`进入。
- 从 [当前单词](01g_study_word.md) 通过`语法`进入。
- 从 [长文选段](09_portion_preview.md) 通过`开始学习`进入。
- 从 [双语选段](09b_portion_preview_bilingual.md) 通过`开始学习`进入。
- 从 [课文概览](06_article_overview.md) 通过`开始练习`进入。
- 从 [摘要准备中](06b_article_overview_pending.md) 通过`开始练习`进入。

当下列操作路由至调用方时，使用来源视图作为返回或取消目标，并保留其选中状态与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 返回 | [我的练习](01e_practice_library.md) |
| 查看课文摘要 | [课文概览](06_article_overview.md) |
| 专注模式 | [专注模式](01b_typing_practice_focus.md) |
| 句子 / 当前句子 | [当前句子](01f_study_sentence.md) |
| 单词 / 当前单词 | [当前单词](01g_study_word.md) |
| 语法 | [语法准备中](01d_typing_grammar_pending.md)。分析完成后进入就绪视图。 |
| 定位原句 | [课文原句](05e_passage_occurrence.md) |
| 完成短课文 | [课文回顾](05_completion_summary.md) |
| 完成长文片段 | [长文片段完成](05f_portion_complete.md) |

## 布局与已采纳约束

对于带说话人的对话体原文，在说话人每轮发言首句上方显示来源名称，并将说话人名称排除在学习者需要输入的内容之外。

将可选的实时节奏、准确率与错误输入计数置于计时器与句子进度之间，使用共享的打字统计开关以及已保存的 CPM 或 WPM 单位选择。当节奏或准确率暂不可用时显示短横线，可见错误计数从零开始显示，关闭开关时隐藏该统计组。保持会话追踪、阅读时长估算及完成回顾可用。[打字统计设置](04s_typing_statistics.md)

在正文下方面板中使用句子、单词和语法选项卡。

保持假名与显示用罗马字跨“吾輩”两个字符格对齐。尽可能将带上下文读音的词保持在同一行，必须换行时仅在对齐的边界处切分，并将 `neko` 渲染为深色 `n`、聚焦带下划线的 `e` 及浅色 `ko`。在主题助词“は”上方显示 `ha (wa)`，并在其直接输入提示中显示 `ha`。在“ん”的直接输入提示中显示 `nn`。使用带上下文的朗读图标，并使节奏指标仅作信息提示。

恢复练习或继续输入时，将当前单词及其按键提示保持在正文可见区域内。手动滚动可自由浏览正文其他位置，并在下一次输入手势或按键时继续跟随输入目标。

直接练习开始或恢复后即可使用实体键盘输入。在默认快捷键绑定下，当学习者将焦点移至按钮后，按 `Space` 键可激活该按钮。

[精读练习与响应式布局](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [每日学习量与分段边界](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)
