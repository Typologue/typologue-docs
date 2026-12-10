# 常规精读（宽屏）

通过打字输入阅读原文片段，并在不打断打字节奏的前提下查阅已就绪的语言辅助信息。

[SVG](../../widescreen/01_typing_practice_wide.svg) · [其他布局说明](../mobile/01_typing_practice.md) · [画廊预览](../../preview.html#study)

## 进入与返回

- 从 [语法准备中](01d_typing_grammar_pending_wide.md) 通过 `准备完成` 进入。
- 从 [专注模式](01b_typing_practice_focus_wide.md) 通过 `退出专注模式 / Esc` 进入。
- 从 [专注查词](01c_focus_word_lookup_wide.md) 通过 `退出专注模式` 进入。
- 从 [我的练习](01e_practice_library_wide.md) 通过 `继续练习` 进入。
- 从 [当前句子](01f_study_sentence_wide.md) 通过 `语法` 进入。
- 从 [当前单词](01g_study_word_wide.md) 通过 `语法` 进入。
- 从 [长文选段](09_portion_preview_wide.md) 通过 `开始学习` 进入。
- 从 [双语选段](09b_portion_preview_bilingual_wide.md) 通过 `开始学习` 进入。
- 从 [课文概览](06_article_overview_wide.md) 通过 `开始练习` 进入。
- 从 [摘要准备中](06b_article_overview_pending_wide.md) 通过 `开始练习` 进入。

当下方操作需要返回调用方时，应返回来源界面，并保留其当前选中状态与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 返回 | [我的练习](01e_practice_library_wide.md) |
| 查看课文摘要 | [课文概览](06_article_overview_wide.md) |
| 专注模式 | [专注模式](01b_typing_practice_focus_wide.md) |
| 句子 / 当前句子 | [当前句子](01f_study_sentence_wide.md) |
| 单词 / 当前单词 | [当前单词](01g_study_word_wide.md) |
| 语法 | [语法准备中](01d_typing_grammar_pending_wide.md)。分析完成后切换至就绪界面。 |
| 定位原句 | [课文原句](05e_passage_occurrence_wide.md) |
| 完成短课文 | [课文回顾](05_completion_summary_wide.md) |
| 完成长文片段 | [长文片段完成](05f_portion_complete_wide.md) |

## 界面与交互要点

对于带角色对话的文本，在每位说话人轮次的首句上方显示来源说话人名称，且不将其纳入学习者需要输入的文本。

将可选的实时输入速度、准确率与拒绝输入次数置于进度条右侧、专注模式按钮下方。复用共享的打字统计开关及已保存的 CPM 或 WPM 单位选择；速度或准确率不可用时显示短横线，可见错误计数从零开始；开关关闭时隐藏该组统计，同时保持会话计时、阅读时间估算与完成回顾可用。[打字统计设置](04s_typing_statistics_wide.md)

将正文与摘要置于单词与语法面板旁侧。

保持假名注音与显示罗马音对齐“吾輩”的两个字格。尽量保持上下文单词完整不拆行，仅在强制换行时使用经校验的切分位置。在正文行上方以大字号等宽字符展示当前焦点句子的实时滑动按键序列，桌面宽屏最多显示 12 个字母；当焦点句超出窗口时，紧贴左右边界被裁切一侧的字母渐次透明浅色化，当前待输入的下一个字母始终保持不透明、加粗且带下划线（例如 `neko` 呈现为已输入的 `n`、带下划线的焦点 `e` 与待输入的 `ko`）。正文单词下方不再显示局促的小号行内按键提示。主题助词 は 上方显示 `ha (wa)`，并在滑动序列中为 は 提示 `ha`、为 ん 提示 `nn`。使用符合语境的朗读图标，并仅将输入速度作为信息参考展示。

恢复练习或继续输入时，使当前激活单词保持在正文可见区域内，并让顶部的滑动按键序列随每次输入实时居中更新。允许学习者手动滚动浏览正文的其他位置，并在下一次输入操作时继续跟随目标词。

开始或恢复直接练习后即可立即使用实体键盘输入。在默认键位下，当学习者将焦点移至按钮后，按 `Space` 可激活该按钮。

[练习与响应式布局](../../../study-and-interface.md)
