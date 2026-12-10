# 我的练习（竖屏）

打开练习主界面，查找未完成和已完成的课文。

[SVG](../../mobile/01e_practice_library.svg) · [横屏布局说明](../widescreen/01e_practice_library_wide.md) · [预览画廊](../../preview.html#practice-library)

## 进入与返回

- 从 [常规精读](01_typing_practice.md) 通过`返回`进入。
- 从 [语法准备中](01d_typing_grammar_pending.md) 通过`返回`进入。
- 从 [当前句子](01f_study_sentence.md) 通过`返回`进入。
- 从 [当前单词](01g_study_word.md) 通过`返回`进入。
- 从 [课文回顾](05_completion_summary.md) 通过`返回`进入。
- 从 [单词回顾](05b_review_vocabulary.md) 通过`返回`进入。
- 从 [语法回顾](05c_review_grammar.md) 通过`返回`进入。
- 从 [长文片段完成](05f_portion_complete.md) 通过`返回`进入。

此视图属于应用的 [共享导航](../../README.md#shared-navigation-and-overlays)。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 错词练习 | [错词练习](05g_mistake_words.md)。使用当前所选的学习语言。 |
| 继续练习 | [常规精读](01_typing_practice.md)。从已保存的进度检查点继续，并重新开始统计有效练习时间。 |
| 查看回顾 | [课文回顾](05_completion_summary.md) |
| 展开记录 / 收起记录 | 在当前界面内展开或收起“以往练习”。 |
| “以往练习”中的查看回顾 | [课文回顾](05_completion_summary.md)，打开对应的归档练习记录。 |
| 加载更多 | 在同一学习语言下追加加载下一页归档记录。 |
| 发现课文 | [发现与导入](02_discover_articles.md) |

## 布局与已采纳约束

按顺序纵向堆叠继续练习卡片、已完成列表与发现操作入口。

从正在进行的精读中返回时会自动保存并暂停当前会话。继续学习区域显示最近确认的未完成片段，并在可用时附带所属章节及原文句子范围；完成较新的片段后，先前的未完成片段会重新变为可用状态。已开始的整篇课文练习在会话保存后即拥有独立的续练条目，并在适用时附带句子计数器与旧版本标签。每条记录均从其保存的版本、范围及精确的匹配检查点恢复。保持界面文案与计数风格平和克制，并跨会话保留长篇作品的学习进度。

[精读练习与响应式布局](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [每日学习量与分段边界](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)

线稿展示了“以往练习”展开后的状态。每条记录按从新到旧的顺序展示源版本、已确认的句子范围、完成状态与归档时间。通过键盘进入回顾时，焦点落在回顾页顶部的返回按钮；返回时回到展开后的列表与原滚动位置，并将键盘焦点恢复到同一条记录的“查看回顾”操作上。

对于整篇课文条目，在操作按钮的无障碍名称中包含课文标题与可能存在的旧版本标签。通过键盘打开回顾时会打开对应精确版本并聚焦返回按钮，返回后回到原条目及其先前位置。
