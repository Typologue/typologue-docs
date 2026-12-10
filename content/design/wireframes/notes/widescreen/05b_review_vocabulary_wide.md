# Vocabulary Review (Widescreen)

Review grouped words from the completed passage.

[SVG](../../widescreen/05b_review_vocabulary_wide.svg) · [Other layout notes](../mobile/05b_review_vocabulary.md) · [Gallery](../../preview.html#words)

## Entry and return

- From [课文回顾](05_completion_summary_wide.md) via `单词`.
- From [语法回顾](05c_review_grammar_wide.md) via `单词`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 课文 | [课文回顾](05_completion_summary_wide.md) |
| 语法 | [语法回顾](05c_review_grammar_wide.md) |
| 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the previous study list or completed portion. [My Practice](01e_practice_library_wide.md) |
| 查看单词 | [单词详情](05d_word_detail_wide.md) |
| 查看课文 | [课文原句](05e_passage_occurrence_wide.md) |
| 筛选单词 | Same screen. Use existing groups and coverage in this passage. |

## Layout and accepted constraints

Use `单词` for the review tab. Open Word Detail from the trailing arrow and give the arrow an accessible name that identifies the word.

Keep the word list next to its selected sentence. As the list scrolls, keep the preview below the tab bar and update it when another word is selected. Emphasize the selected word in the preview and use the same source anchor when opening the original sentence. If the window switches to portrait while the source is open, keyboard Back reveals and focuses that word's row.

Group by sense and preserve source occurrences. Keep unfamiliar and mistyped filters local to this review. Include readings and corpus-backed classifications where available.

Show `名词` beside `全部` when the reviewed vocabulary contains classified nouns. Keep the shortcut and the part-of-speech selector in sync. Combine the shortcut with the unfamiliar, mistyped, level and other classification filters. Choosing `全部` clears the noun shortcut and the status filter.

When no compatible sense is available, group the exact written form and reading within the reviewed passage. Show `未找到匹配的词义` and keep its original occurrences accessible in Word Detail.

In the mistyped filter, the sentence beside the list and the first source in Word Detail use the first occurrence with a mistake in the reviewed attempt.

Show the curriculum or exam selector when the passage supplies eligible assignments. Keep the existing filters active and identify matching levels by source and edition when several catalogs are available.

[Review and personal records](../../../product/vision-and-prd.md#35-passage-completion-and-article-review-05_completion_summarysvg--05_completion_summary_widesvg) · [Knowledge review and notes](../../../subsystems/knowledge-graph-and-notes.md)
