# 当前句子（竖屏）

在常规精读中打开当前输入目标所对应的句子面板。

[SVG](../../mobile/01f_study_sentence.svg) · [横屏布局说明](../widescreen/01f_study_sentence_wide.md) · [预览画廊](../../preview.html#study-sentence)

## 进入与返回

- 从 [常规精读](01_typing_practice.md) 通过`句子 / 当前句子`进入。
- 从 [语法准备中](01d_typing_grammar_pending.md) 通过`句子`进入。
- 从 [当前单词](01g_study_word.md) 通过`句子`进入。

当下列操作路由至调用方时，使用来源视图作为返回或取消目标，并保留其选中状态与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 定位原句 | [课文原句](05e_passage_occurrence.md) |
| 语法 | [常规精读](01_typing_practice.md) |
| 单词 | [当前单词](01g_study_word.md) |
| 查看摘要 | [课文概览](06_article_overview.md) |
| 专注模式 | [专注模式](01b_typing_practice_focus.md) |
| 返回 | [我的练习](01e_practice_library.md) |
| 朗读当前句 | 当前界面。朗读所选句子。 |
| 参考语言 | [选择参考语言](04f_reference_picker.md)。为当前句子选择有效的参考语言。 |
| 重试译文 | 当前界面。为当前句子和参考语言重新生成失败的译文。 |

## 布局与已采纳约束

当原文提供说话人名称时，在当前句子上方靠近既有朗读控件的位置显示该名称。

将可选的实时节奏、准确率与错误输入计数置于计时器与句子进度之间，使用共享的打字统计开关以及已保存的 CPM 或 WPM 单位选择。关闭开关时隐藏该统计组。保持会话追踪、阅读时长估算及完成回顾可用。[打字统计设置](04s_typing_statistics.md)

高亮显示句子选项卡，并将译文放置在原文下方。

保持打字输入可用，并根据当前原文锚点实时更新句子面板。沿用与正文相同的显示设置与换行规则，使可见的振假名与罗马字与当前绑定的单词对齐。将输入光标与按键提示保留在正文中，并在带注音的原文下方显示所选参考语言的译文。

切换译文显示或参考语言后，保持键盘焦点停留在译文开关或参考语言选择器上，并保留部分打字输入状态。

在既有译文区域内展示失败提示及重试操作。键盘聚焦时先停留在准备中状态，随后移至就绪结果或重试操作上。若在此期间切换了参考语言或当前句子，则丢弃先前的返回结果。

[精读练习与响应式布局](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [每日学习量与分段边界](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)
