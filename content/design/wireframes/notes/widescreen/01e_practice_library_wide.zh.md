# 我的练习（宽屏）

打开“练习”主视图，查找未完成与已完成的课文。

[SVG](../../widescreen/01e_practice_library_wide.svg) · [其他布局说明](../mobile/01e_practice_library.md) · [画廊预览](../../preview.html#practice-library)

## 进入与返回

- 从 [常规精读](01_typing_practice_wide.md) 通过 `返回` 进入。
- 从 [语法准备中](01d_typing_grammar_pending_wide.md) 通过 `返回` 进入。
- 从 [当前句子](01f_study_sentence_wide.md) 通过 `返回` 进入。
- 从 [当前单词](01g_study_word_wide.md) 通过 `返回` 进入。
- 从 [课文回顾](05_completion_summary_wide.md) 通过 `返回` 进入。
- 从 [单词回顾](05b_review_vocabulary_wide.md) 通过 `返回` 进入。
- 从 [语法回顾](05c_review_grammar_wide.md) 通过 `返回` 进入。
- 从 [长文片段完成](05f_portion_complete_wide.md) 通过 `返回` 进入。

此界面属于应用的[共享导航](../../README.md#shared-navigation-and-overlays)。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 错词练习 | [错词练习](05g_mistake_words_wide.md)。使用当前所选学习语言。 |
| 继续练习 | [常规精读](01_typing_practice_wide.md)。从已保存的断点恢复并重新开始累计有效学习时间。 |
| 查看回顾 | [课文回顾](05_completion_summary_wide.md) |
| 展开记录 / 收起记录 | 在本页内展开或收起“以往练习”。 |
| 查看回顾（以往练习中） | [课文回顾](05_completion_summary_wide.md)，对应查看该条已归档会话。 |
| 加载更多 | 在同一学习语言下追加下一页归档记录。 |
| 发现课文 | [发现与导入](02_discover_articles_wide.md) |

## 布局与已确认约束

将列表置于应用导航外壳之内。

从精读界面返回时会保存并暂停当前进度。“继续练习”显示最近接受且未完成的长文片段，并在可用时附带所属章节及原文句子范围；完成较新的片段后，此前未完成的片段会重新恢复为可用。已开始的整篇课文练习自会话保存起即拥有独立的续练条目，显示句子计数，并在适用时标注较早修订版本标识。每个条目均恢复其已保存的修订版本、学习范围与精确匹配器断点。保持文案与计数风格平和沉静，并在跨会话间保留长篇作品进度。

[练习与响应式布局](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [每日学习与选段预览](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)

线框图展示了“以往练习”处于展开状态的情形。各条记录按最新优先顺序显示原文修订版本、已接受的句子范围（如有）、完成状态与归档时间。通过键盘进入回顾时，焦点位于顶部的 `返回`；返回后恢复至展开后的列表及原滚动位置，并将键盘焦点还原至同一条记录的 `查看回顾` 操作。

对于整篇课文条目，需在操作控件的无障碍名称中包含课文标题及任何较早修订版本标签。通过键盘打开回顾时对应打开该精确修订版本并将焦点置于 `返回`，返回后焦点恢复至原位置上的发起条目。
