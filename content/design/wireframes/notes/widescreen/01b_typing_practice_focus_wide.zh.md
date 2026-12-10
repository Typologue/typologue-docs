# 专注模式（宽屏）

在有效学习会话期间提供不受干扰的单页阅读视图。当罗马音可见时，在主题助词 は 上方显示 `ha (wa)`，其当前激活按键提示为 `ha`。

[SVG](../../widescreen/01b_typing_practice_focus_wide.svg) · [其他布局说明](../mobile/01b_typing_practice_focus.md) · [画廊预览](../../preview.html#focus)

## 进入与返回

- 从 [常规精读](01_typing_practice_wide.md) 通过 `专注模式` 进入。
- 从 [语法准备中](01d_typing_grammar_pending_wide.md) 通过 `专注模式` 进入。
- 从 [专注查词](01c_focus_word_lookup_wide.md) 通过 `关闭查词 / Esc` 进入。
- 从 [当前句子](01f_study_sentence_wide.md) 通过 `专注模式` 进入。
- 从 [当前单词](01g_study_word_wide.md) 通过 `专注模式` 进入。

当下方操作需要返回调用方时，应返回来源界面，并保留其当前选中状态与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 查词 / 点击当前单词 | [专注查词](01c_focus_word_lookup_wide.md) |
| 退出专注模式 / Esc | [常规精读](01_typing_practice_wide.md) |
| 重打本句 | 留在本页。在同一阅读页中重置当前句子的输入尝试。 |
| 朗读当前句 | 留在本页。朗读当前句子。 |
| 完成长文片段 | [长文片段完成](05f_portion_complete_wide.md) |
| 完成短课文 | [课文回顾](05_completion_summary_wide.md) |

## 布局与已确认约束

在同一阅读页中保持对话轮次清晰可读。在每轮对话开始处显示来源说话人名称，同时打字输入仅在话语正文中继续。

隐藏导航栏与右侧分析栏。正文滚动时，保持标题、退出按钮与进度条固定在顶部。标题与退出按钮对齐至居中阅读页上方的窗口左右边缘。退出方式包含 Esc 键；通过键盘退出后，焦点返回至可见的常规精读模式按钮。

保持相同的单词对齐、部分输入状态与 nn 键位规则。阅读视图内仅保留无数字进度条、重打、查词、本地化朗读与显式退出控件。

恢复练习或继续输入时，使当前激活单词及其按键提示保持在顶部栏下方的正文可见区域内。允许手动滚动浏览正文其他位置，并在下一次输入操作时继续跟随目标词。

[练习与响应式布局](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [每日学习与选段预览](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)
