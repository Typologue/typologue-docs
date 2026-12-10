# 收藏与跨篇复习（竖屏）

阅读已收藏单词，并将它在不同课文中的实证出现位置关联起来。

[SVG](../../mobile/07_saved_items.svg) · [另一布局说明](../widescreen/07_saved_items_wide.md) · [图库](../../preview.html#saved)

## 进入与返回

本视图属于应用的[共享导航](../../README.md#shared-navigation-and-overlays)。

| 控件或事件 | 去向与行为 |
| --- | --- |
| 查看单词 | [单词详情](05d_word_detail.md) |
| 打开原句 | [课文原句](05e_passage_occurrence.md) |
| 编辑笔记 | [编辑笔记](07b_edit_note.md) |
| 单词 / 语法 / 笔记 / 筛选 | 本页内操作。更新当前的已收藏项目列表。 |
| 取消收藏 / 朗读 | 本页内操作。在不离开当前页面的前提下更新或朗读当前项目。 |
| 关系图 | [关系图](07d_relationship_graph.md)。当已收藏项目具有两条或以上已发布关联时，切换展示其关联网络。 |

## 布局与已采纳约束

从纵向堆叠的记录中分别在其各自目标界面打开原句与笔记操作。

保持收藏与笔记彼此独立持久化。仅链接有来源依据的出现位置，并将词头扬声器紧邻词头放置。标签页与筛选器就地更新可见列表。

单词标签页显示全部及当前收藏列表中可用的词性。当已收藏单词存在课程或考级标注时，在这些控件旁显示等级选择器。组合应用两个筛选条件，并在从收藏下的其他标签页切回单词标签页时保留原有选择。

当已收藏的英语词义解析到已安装的 CMUdict 拼写时，将带来源引文的读音卡片置于其单词卡片下方。

当其他已学课文的部分或全部来源已被清除时，显示索引覆盖范围；若跨页切换期间覆盖范围发生变化，则刷新检索结果。

[回顾与个人记录](../../../product/vision-and-prd.md#35-passage-completion-and-article-review-05_completion_summarysvg--05_completion_summary_widesvg) · [知识回顾与笔记](../../../subsystems/knowledge-graph-and-notes.md)
