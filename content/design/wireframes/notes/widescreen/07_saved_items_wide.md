# Saved Items and Cross-Article Review (Widescreen)

Read a saved word and connect its attested occurrences across articles.

[SVG](../../widescreen/07_saved_items_wide.svg) · [Other layout notes](../mobile/07_saved_items.md) · [Gallery](../../preview.html#saved)

## Entry and return

This view belongs to the app’s [shared navigation](../../README.md#shared-navigation-and-overlays).

| Control or event | Destination and behavior |
| --- | --- |
| 查看单词 | [单词详情](05d_word_detail_wide.md) |
| 打开原句 | [课文原句](05e_passage_occurrence_wide.md) |
| 编辑笔记 | [编辑笔记](07b_edit_note_wide.md) |
| 单词 / 语法 / 笔记 / 筛选 | Same screen. Update the current saved-items list. |
| 取消收藏 / 朗读 | Same screen. Update or play the current item without leaving the page. |
| 关系图 | [关系图](07d_relationship_graph_wide.md). Switch the published connections for the saved item when it has two or more. |

## Layout and accepted constraints

Keep the saved list and selected detail as adjacent panes.

Keep favorites and notes independently durable. Link only supported occurrences and keep the headword speaker adjacent. Tabs and filters change the visible list in place.

The word tab shows All and the parts of speech available in the saved list. Show the level selector beside those controls when a saved word has a curriculum or exam assignment. Apply both filters together and keep their selections when returning to Words from another Favorites tab.

When a saved English sense resolves to an installed CMUdict spelling, place the cited pronunciation card below its word card in the detail pane.

Show index coverage in Other studied articles when some or all of its sources have been cleared. Refresh the discovered results if coverage changes between pages.

[Review and personal records](../../../product/vision-and-prd.md#35-passage-completion-and-article-review-05_completion_summarysvg--05_completion_summary_widesvg) · [Knowledge review and notes](../../../subsystems/knowledge-graph-and-notes.md)
