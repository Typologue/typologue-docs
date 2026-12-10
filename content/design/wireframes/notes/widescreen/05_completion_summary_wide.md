# Article Review (Widescreen)

Review the original passage, completion information and any ready overview.

[SVG](../../widescreen/05_completion_summary_wide.svg) · [Other layout notes](../mobile/05_completion_summary.md) · [Gallery](../../preview.html#review)

## Entry and return

- From [常规精读](01_typing_practice_wide.md) via `完成短课文`.
- From [专注模式](01b_typing_practice_focus_wide.md) via `完成短课文`.
- From [我的练习](01e_practice_library_wide.md) via `查看回顾`.
- From [单词回顾](05b_review_vocabulary_wide.md) via `课文`.
- From [语法回顾](05c_review_grammar_wide.md) via `课文`.
- From [长文片段完成](05f_portion_complete_wide.md) via `查看回顾`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 单词 | [单词回顾](05b_review_vocabulary_wide.md) |
| 语法 | [语法回顾](05c_review_grammar_wide.md) |
| 返回 | Restore the scroll position in [我的练习](01e_practice_library_wide.md) or [长文片段完成](05f_portion_complete_wide.md), according to where the review opened. Keyboard entry focuses Back. Keyboard return focuses the same `查看回顾` action, including the exact revision in My Practice. |
| 错词练习 | [错词练习](05g_mistake_words_wide.md). Use the completed passage revision, including mistakes retained from earlier attempts after a clean redo. |
| 语言要素 | [语言要素](07c_language_elements_wide.md) |
| 下一课 | [课文概览](06_article_overview_wide.md) for the pack-defined successor of a completed course lesson. Back restores this review and focuses `下一课` after keyboard entry. |
| 朗读课文 / 摘要 | Same screen. Use the speaker next to its playback target. |

Passage playback follows the reviewed revision or accepted range. Summary playback uses the displayed summary. Leaving the article tab stops either stream.

Keep the three review tabs available after the heading scrolls out of view. Each tab restores its own reading position and selection within the current review. Keyboard activation keeps focus on the selected tab.

## Layout and accepted constraints

The passage speaker uses `Read this portion aloud` for an accepted long-work range.

In dialogue passages, show each source speaker above the first sentence of their turn. The reviewed utterances and saved metrics keep their original text.

An archived run reuses these review tabs. Its header shows the saved revision, range when present and completion state. Use the archived checkpoint for metrics and mistyped words. Archived review has no typing, restart, next-portion or drill controls.

Display pinned Japanese readings using the learner's kana and romaji settings. Mark explicitly skipped source units using the reviewed attempt's own anchors and show the corresponding status underneath the sentence. The displayed English lesson uses the same passage layout.

Place the original and overview side by side beneath the completion details.

Place `语言要素` at the upper right beside the title. When the current course lesson has a successor, place `下一课` below the title and completion state, above the metrics. Back from either destination restores the position where it opened and returns keyboard focus to its action. Changing review tabs or leaving the review supersedes a pending request for the next lesson.

Use reading pace as descriptive feedback only. Use the saved run for pace and accuracy, with a dash when a measure is unavailable. Count total characters and words in the pinned passage or range. Save metrics with the completed range and keep the reference-language order. Allow passage, word and grammar review and open language elements only when the optional feature is enabled.

[Review and personal records](../../../product/vision-and-prd.md#35-passage-completion-and-article-review-05_completion_summarysvg--05_completion_summary_widesvg) · [Knowledge review and notes](../../../subsystems/knowledge-graph-and-notes.md)
