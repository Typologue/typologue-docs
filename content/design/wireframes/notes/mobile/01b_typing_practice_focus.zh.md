# 专注模式（竖屏）

在练习会话进行期间提供不受干扰的单页阅读纸面。当显示罗马字时，在主题助词“は”上方显示 `ha (wa)`，其当前按键提示为 `ha`。

[SVG](../../mobile/01b_typing_practice_focus.svg) · [横屏布局说明](../widescreen/01b_typing_practice_focus_wide.md) · [预览画廊](../../preview.html#focus)

## 进入与返回

- 从 [常规精读](01_typing_practice.md) 通过`专注模式`进入。
- 从 [语法准备中](01d_typing_grammar_pending.md) 通过`专注模式`进入。
- 从 [专注查词](01c_focus_word_lookup.md) 通过`关闭查词 / Esc`进入。
- 从 [当前句子](01f_study_sentence.md) 通过`专注模式`进入。
- 从 [当前单词](01g_study_word.md) 通过`专注模式`进入。

当下列操作路由至调用方时，使用来源视图作为返回或取消目标，并保留其选中状态与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 查词 / 点击当前单词 | [专注查词](01c_focus_word_lookup.md) |
| 退出专注模式 / Esc | [常规精读](01_typing_practice.md) |
| 重打本句 | 当前界面。在同一阅读纸面上重置当前句子的本次输入。 |
| 朗读当前句 | 当前界面。朗读当前句子。 |
| 完成长文片段 | [长文片段完成](05f_portion_complete.md) |
| 完成短课文 | [课文回顾](05_completion_summary.md) |

## 布局与已采纳约束

保持对话轮次在同一阅读纸面上清晰可读，在每轮发言开头显示原文说话人名称，同时输入光标继续停留在发言正文中。

隐藏底部导航栏，使阅读纸面充分利用输入区域上方的纵向空间。滚动时将标题、退出按钮与进度条固定在顶部。按钮保留竖屏触控标签；通过键盘退出时，将焦点返回到可见的常规精读模式按钮。

保持相同的单词对齐、部分输入样式与 nn 规则。阅读视图中仅保留无数字进度条、重打、查词、本地化朗读控件与显式退出按钮。

恢复练习或继续输入时，将当前单词及其按键提示保持在标题栏下方的可见正文区域内。手动滚动可自由浏览正文其他位置，并在下一次输入手势或按键时继续跟随输入目标。

[精读练习与响应式布局](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [每日学习量与分段边界](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)
