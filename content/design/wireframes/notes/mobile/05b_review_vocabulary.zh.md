# 单词回顾（竖屏）

回顾已完成课文中按词义分组的单词。

[SVG](../../mobile/05b_review_vocabulary.svg) · [另一布局说明](../widescreen/05b_review_vocabulary_wide.md) · [图库](../../preview.html#words)

## 进入与返回

- 来自[课文回顾](05_completion_summary.md)，通过`单词`进入。
- 来自[语法回顾](05c_review_grammar.md)，通过`单词`进入。

当下方操作路由回调用方时，使用来源界面执行返回或取消，并保留其选中状态与滚动位置。

| 控件或事件 | 去向与行为 |
| --- | --- |
| 课文 | [课文回顾](05_completion_summary.md) |
| 语法 | [语法回顾](05c_review_grammar.md) |
| 返回 | [来源界面](../../README.md#shared-navigation-and-overlays)。返回上一级练习列表或已完成片段。[我的练习](01e_practice_library.md) |
| 查看单词 | [单词详情](05d_word_detail.md) |
| 查看课文 | [课文原句](05e_passage_occurrence.md) |
| 筛选单词 | 本页内操作。使用本篇课文中已有的分组与覆盖范围进行筛选。 |

## 布局与已采纳约束

使用`单词`作为回顾标签页名称。点击单词或其尾部箭头均可打开单词详情，并为该箭头提供可识别对应单词的无障碍名称。

按词义分组并保留原文出现位置。将不熟悉与错词筛选保留在当前回顾本地作用域内。在可用时包含读音与基于语料库的词类分类。

当回顾词汇中包含已分类的名词时，在`全部`旁显示`名词`快捷筛选。保持该快捷按钮与词性选择器同步，并将其与不熟悉、错词、等级及其他分类筛选组合使用。选择`全部`会清除名词快捷筛选与状态筛选。

当没有兼容的词义可用时，在已回顾课文内按完全一致的书写形式与读音归组。显示`未找到匹配的词义`，并在单词详情中保留其原文出现位置的可访问入口。

从错词筛选进入时，单词详情默认定位到已回顾尝试中首次出现错误的那一处原文出现位置，同时保留该词的其他出现位置。

当课文提供符合条件的课程或考级标注时，显示课程或考级选择器。保持现有筛选条件有效，并在多个目录可用时按来源与版本标识匹配等级。

[回顾与个人记录](../../../product/vision-and-prd.md#35-passage-completion-and-article-review-05_completion_summarysvg--05_completion_summary_widesvg) · [知识回顾与笔记](../../../subsystems/knowledge-graph-and-notes.md)
