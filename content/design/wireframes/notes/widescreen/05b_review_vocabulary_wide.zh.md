# 单词回顾（宽屏）

回顾已完成课文中的分组单词。

[SVG](../../widescreen/05b_review_vocabulary_wide.svg) · [另一布局说明](../mobile/05b_review_vocabulary.md) · [图库](../../preview.html#words)

## 进入与返回

- 从[课文回顾](05_completion_summary_wide.md)通过 `单词` 进入。
- 从[语法回顾](05c_review_grammar_wide.md)通过 `单词` 进入。

当下方操作返回调用方时，回到来源视图，并保留其当前选中项与滚动位置。

| 控件或事件 | 去向与行为 |
| --- | --- |
| 课文 | [课文回顾](05_completion_summary_wide.md) |
| 语法 | [语法回顾](05c_review_grammar_wide.md) |
| 返回 | [来源界面](../../README.md#shared-navigation-and-overlays)。返回上一级学习列表或已完成片段，例如[我的练习](01e_practice_library_wide.md)。 |
| 查看单词 | [单词详情](05d_word_detail_wide.md) |
| 查看课文 | [课文原句](05e_passage_occurrence_wide.md) |
| 筛选单词 | 留在本页面。使用本篇课文中已有的分组与覆盖范围。 |

## 布局与已采纳约束

回顾标签页使用 `单词`。通过行尾箭头打开单词详情，并为该箭头提供能够标识该单词的无障碍名称。

将单词列表置于其所选句子旁。列表滚动时，预览区保持在标签栏下方，并在选中其他单词时随之更新。在预览中强调所选单词，并在打开原句时使用相同的原文锚点。若在原句打开期间窗口切换为竖屏，通过键盘返回时应显示并聚焦该单词所在行。

按词义分组并保留原文出处。将不熟悉与错词筛选保留在本次回顾本地。在可用时包含读音及基于语料库的分类信息。

当回顾词汇包含已分类的名词时，在 `全部` 旁显示 `名词`。保持该快捷按钮与词性选择器同步，并将该快捷按钮与不熟悉、错词、级别及其他分类筛选条件组合使用。选择 `全部` 时清除名词快捷筛选与状态筛选。

当没有兼容的词义可用时，在当前回顾的课文内按确切书面形式与读音分组，显示 `未找到匹配的词义`，并使原句出处在单词详情中保持可访问。

在错词筛选下，列表旁的句子与单词详情中的首个出处均采用本次回顾记录中首次出错的出处。

当课文提供符合条件的对应关系时显示课程或考试选择器。保持现有筛选条件有效，并在存在多个目录时按来源与版本标明匹配级别。

[回顾与个人记录](../../../product/vision-and-prd.md#35-passage-completion-and-article-review-05_completion_summarysvg--05_completion_summary_widesvg) · [知识回顾与笔记](../../../subsystems/knowledge-graph-and-notes.md)
