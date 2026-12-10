# Grammar Review (Portrait)

Review all available constructions and their anchored sentences.

[SVG](../../mobile/05c_review_grammar.svg) · [Other layout notes](../widescreen/05c_review_grammar_wide.md) · [Gallery](../../preview.html#grammar)

## Entry and return

- From [课文回顾](05_completion_summary.md) via `语法`.
- From [单词回顾](05b_review_vocabulary.md) via `语法`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 课文 | [课文回顾](05_completion_summary.md) |
| 单词 | [单词回顾](05b_review_vocabulary.md) |
| 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the previous study list or completed portion. [My Practice](01e_practice_library.md) |
| 定位原句 / 查看课文 | [课文原句](05e_passage_occurrence.md) |
| 句子筛选 | Same screen. Filter within the current passage. |
| 生成本句分析 / 重试本句分析 | Same screen. Prepare contextual analysis for the selected original sentence in the pinned revision. |

## Layout and accepted constraints

Give each card enough room for the example and its `定位原句` arrow. Both open the original sentence at that construction's exact span. Give the arrow an accessible name that identifies the construction and sentence. Keyboard Back restores the opening control and the previous reading position and reveals the control after resizing.

Place a single analysis action below the selected occurrence. The sentence filter locates another eligible sentence. Keep the reviewed grammar and original sentence readable during preparation. Show the new notes at their matching occurrences when ready. Offer a retry after failure at the same location.

Keep multiple grammar points per sentence. Read saved contextual notes for the filtered list when review opens and keep them at their matching occurrences during preparation for another sentence. Group only source-backed points and let the learner locate the original context.

Group published matches by catalog and construction ID. Show the available catalog edition and entry locator with the source attribution on the card.

Keep the specific grammar entry selected after opening its original sentence and returning. Two entries can explain different constructions at the same source span. After opening from the widescreen preview and switching to portrait, keyboard Back reveals and focuses the corresponding grammar row.

Show `全部` and direct sentence buttons when one or two sentences have grammar entries. Label each button by its position in the reviewed passage, as shown by `第一句` and `第二句`. Use a sentence picker for larger sets. Place the curriculum or exam selector alongside these controls when it fits and wrap it below as needed. `全部` resets the sentence selection and preserves the level choice. Keep both controls visible when the selection returns no items.

Use the same construction identity and exact source span for a verified expression alias in Study, review and the original sentence view.

[Review and personal records](../../../product/vision-and-prd.md#35-passage-completion-and-article-review-05_completion_summarysvg--05_completion_summary_widesvg) · [Knowledge review and notes](../../../subsystems/knowledge-graph-and-notes.md)
