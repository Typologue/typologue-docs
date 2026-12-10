# Grammar Review (Widescreen)

Review all available constructions and their anchored sentences.

[SVG](../../widescreen/05c_review_grammar_wide.svg) · [Other layout notes](../mobile/05c_review_grammar.md) · [Gallery](../../preview.html#grammar)

## Entry and return

- From [课文回顾](05_completion_summary_wide.md) via `语法`.
- From [单词回顾](05b_review_vocabulary_wide.md) via `语法`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 课文 | [课文回顾](05_completion_summary_wide.md) |
| 单词 | [单词回顾](05b_review_vocabulary_wide.md) |
| 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the previous study list or completed portion. [My Practice](01e_practice_library_wide.md) |
| 定位原句 / 查看课文 | [课文原句](05e_passage_occurrence_wide.md) |
| 句子筛选 | Same screen. Filter within the current passage. |
| 生成本句分析 / 重试本句分析 | Same screen. Prepare contextual analysis for the selected original sentence in the pinned revision. |

## Layout and accepted constraints

Show the selected sentence beside the grammar list. Keep the preview below the tab bar while the list scrolls and update it when another occurrence is selected. Emphasize the construction's exact source span in both its example and the preview. The preview opens that same span in the original sentence.

Select the side preview from the example text. The adjacent `定位原句` arrow opens the example's original sentence directly. Give the arrow an accessible name that identifies the construction and sentence. Keyboard Back restores the arrow and previous reading position and reveals it after resizing.

Place a single analysis action below the selected occurrence. Selecting another original sentence moves the action with the selection. Keep the reviewed grammar and original sentence readable during preparation. Show the new notes at their matching occurrences when ready. Offer a retry after failure at the same location.

Keep multiple grammar points per sentence. Read saved contextual notes for the filtered list when review opens and keep them at their matching occurrences during preparation for another sentence. Group only source-backed points and let the learner locate the original context.

Group published matches by catalog and construction ID. Show the available catalog edition and entry locator with the source attribution on the card.

Keep the specific grammar entry selected when two constructions share a source span. The analysis action follows that entry.

Show `全部` and direct sentence buttons when one or two sentences have grammar entries. Label each button by its position in the reviewed passage. Use a sentence picker for larger sets. Place the curriculum or exam selector alongside the sentence controls when space permits. `全部` resets the sentence selection and preserves the level choice. Keep both controls visible when the selection returns no items.

Use the same construction identity and exact source span for a verified expression alias in Study, review and the original sentence view.

[Review and personal records](../../../product/vision-and-prd.md#35-passage-completion-and-article-review-05_completion_summarysvg--05_completion_summary_widesvg) · [Knowledge review and notes](../../../subsystems/knowledge-graph-and-notes.md)
