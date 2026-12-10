# Language Elements (Widescreen)

Explore optional groups and related expressions within an article or across studied articles.

[SVG](../../widescreen/07c_language_elements_wide.svg) · [Other layout notes](../mobile/07c_language_elements.md) · [Gallery](../../preview.html#elements)

## Entry and return

- From [课文回顾](05_completion_summary_wide.md) via `语言要素`.
- From [长文片段完成](05f_portion_complete_wide.md) via `语言要素`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 查看这里 / 那里 / 那边 | [单词详情](05d_word_detail_wide.md) |
| 打开原句 | [课文原句](05e_passage_occurrence_wide.md) |
| 本篇 / 已学课文 / 名词 / 指示词 / 其他分类 / 固定表达 / 课程或考试级别 | Same screen. Update the scope or filters and show the matching elements. |
| 排序 | Same screen. Reorder the filtered words or grammar and return to the first result. |
| 关系图 | [关系图](07d_relationship_graph_wide.md). Switch the published relations to the graph in the current detail. |
| 查找建议 | Same screen. Generate a bounded set of local model comparisons for the selected grammar occurrence. Selecting a suggestion opens [课文原句](05e_passage_occurrence_wide.md). |
| 收藏 / 朗读 | Same screen. Apply the action to the current element. |
| 恢复语言要素 | Same screen. Rebuild the cleared index for This article and the active tab. |
| 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the originating review or completed portion. |

## Layout and accepted constraints

Place content-width scope buttons above the content tabs. Put the group, level and sort controls on one row when space allows. Keep the result list on the left and selected element details on the right, including when there is only one result. Use a trailing arrow on result and source rows.

Use structured language elements and attested cross-article links. Preserve classifications and favor bounded cached evidence. Keep favorites and notes beyond cache trimming.

Keep forms without a matching definition in the unfiltered word list. In `已学课文`, show their source title and revision so identical spellings can be opened in the intended article.

Show All words and the common groups supported by the installed track as buttons. Put the other supported groups in Other groups and omit the selector when it has no options. The grammar tab can show all constructions or only fixed expressions. Each tab keeps its own course or exam level and source-order or form-order selection. Japanese words offer reading order. Switching scope and returning from an original sentence preserve the chosen filters and sort.

Related expressions open the exact dictionary sense and show the relationship's source. A catalog entry can open before the learner has encountered it in a passage. Keyboard entry focuses Back. Back restores the selected element, group, scope, relationship view and both scroll positions. It returns keyboard focus to the opening relationship.

When a local model can analyze an attested grammar occurrence, show Find suggestions below its published relations. Show results under Local model suggestions with their comparison type and exact original sentence.

Show a status above the results when cleared sources limit the scope. Refresh from the first page if the sources change while paging.

[Review and personal records](../../../product/vision-and-prd.md#35-passage-completion-and-article-review-05_completion_summarysvg--05_completion_summary_widesvg) · [Knowledge review and notes](../../../subsystems/knowledge-graph-and-notes.md)
