# 长文片段完成（竖屏）

完成已选定的长文片段范围，并选择进入回顾或下一片段。

[SVG](../../mobile/05f_portion_complete.svg) · [另一布局说明](../widescreen/05f_portion_complete_wide.md) · [图库](../../preview.html#portion-complete)

## 进入与返回

- 来自[常规精读](01_typing_practice.md)，通过`完成长文片段`进入。
- 来自[专注模式](01b_typing_practice_focus.md)，通过`完成长文片段`进入。

当下方操作路由回调用方时，使用来源界面执行返回或取消，并保留其选中状态与滚动位置。

| 控件或事件 | 去向与行为 |
| --- | --- |
| 查看回顾 | [课文回顾](05_completion_summary.md) |
| 选择下一段 | [长文选段](09_portion_preview.md)。即使后文仍有未完成片段，也默认预览最早一段连续未读范围。返回时恢复滚动位置，并在键盘进入后将焦点归还给此按钮。 |
| 错词练习 | [错词练习](05g_mistake_words.md)。使用已完成片段范围，包含彻底重做后仍保留的早期尝试错词。 |
| 语言要素 | [语言要素](07c_language_elements.md) |
| 返回 | [我的练习](01e_practice_library.md) |

## 布局与已采纳约束

将实际已完成的片段摘录置于回顾与下一片段操作按钮上方。

在计算已选定片段范围的完成度时，保留整篇作品的覆盖情况与已保存进度。对重复覆盖做幂等处理，并对下一片段重新应用整句边界选择。

按假名与罗马字设置显示摘录中已固定的日语读音。在所展示的尝试中标记精确跳过的来源单元，并在摘录与课文回顾中保持其句级状态可见。

当已选定片段范围支持朗读时，将`朗读本段`扬声器置于摘录下方末尾边缘。朗读遵循已固定的句子顺序，并保持已完成进度检查点完好无损。

[回顾与个人记录](../../../product/vision-and-prd.md#35-passage-completion-and-article-review-05_completion_summarysvg--05_completion_summary_widesvg) · [知识回顾与笔记](../../../subsystems/knowledge-graph-and-notes.md)
