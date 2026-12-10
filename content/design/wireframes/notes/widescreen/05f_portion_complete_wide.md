# Portion Completion (Widescreen)

Finish an accepted long-work range and choose a review or a subsequent portion.

[SVG](../../widescreen/05f_portion_complete_wide.svg) · [Other layout notes](../mobile/05f_portion_complete.md) · [Gallery](../../preview.html#portion-complete)

## Entry and return

- From [常规精读](01_typing_practice_wide.md) via `完成长文片段`.
- From [专注模式](01b_typing_practice_focus_wide.md) via `完成长文片段`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 查看回顾 | [课文回顾](05_completion_summary_wide.md) |
| 选择下一段 | [长文选段](09_portion_preview_wide.md). Preview the earliest contiguous unread range even when a later portion is unfinished. Back restores the scroll position and returns focus to this button after keyboard entry. |
| 错词练习 | [错词练习](05g_mistake_words_wide.md). Use the completed range, including mistakes retained from earlier attempts after a clean redo. |
| 语言要素 | [语言要素](07c_language_elements_wide.md) |
| 返回 | [我的练习](01e_practice_library_wide.md) |

## Layout and accepted constraints

Keep the completed excerpt and both actions in the same reading workspace.

Preserve whole-work coverage and saved progress while calculating completion for the accepted range. Treat repeat coverage idempotently and reapply complete-sentence selection to the next range.

Show pinned Japanese readings in the excerpt according to the kana and romaji settings. Mark the precise source units skipped in the displayed attempt and keep its sentence-level status visible in the excerpt and Article review.

Place the `朗读本段` speaker below the excerpt at its trailing edge when the accepted range can play. Playback follows the pinned sentence order and keeps the completed checkpoint intact.

[Review and personal records](../../../product/vision-and-prd.md#35-passage-completion-and-article-review-05_completion_summarysvg--05_completion_summary_widesvg) · [Knowledge review and notes](../../../subsystems/knowledge-graph-and-notes.md)
