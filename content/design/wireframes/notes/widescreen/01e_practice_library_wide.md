# My Practice (Widescreen)

Open the Practice destination and find unfinished and completed passages.

[SVG](../../widescreen/01e_practice_library_wide.svg) · [Other layout notes](../mobile/01e_practice_library.md) · [Gallery](../../preview.html#practice-library)

## Entry and return

- From [常规精读](01_typing_practice_wide.md) via `返回`.
- From [语法准备中](01d_typing_grammar_pending_wide.md) via `返回`.
- From [当前句子](01f_study_sentence_wide.md) via `返回`.
- From [当前单词](01g_study_word_wide.md) via `返回`.
- From [课文回顾](05_completion_summary_wide.md) via `返回`.
- From [单词回顾](05b_review_vocabulary_wide.md) via `返回`.
- From [语法回顾](05c_review_grammar_wide.md) via `返回`.
- From [长文片段完成](05f_portion_complete_wide.md) via `返回`.

This view belongs to the app’s [shared navigation](../../README.md#shared-navigation-and-overlays).

| Control or event | Destination and behavior |
| --- | --- |
| 错词练习 | [错词练习](05g_mistake_words_wide.md). Use the selected learning language. |
| 继续练习 | [常规精读](01_typing_practice_wide.md). Resume the pinned checkpoint and start counting active time again. |
| 查看回顾 | [课文回顾](05_completion_summary_wide.md) |
| 展开记录 / 收起记录 | Expand or collapse Earlier Practice within this screen. |
| 查看回顾 in 以往练习 | [课文回顾](05_completion_summary_wide.md) for the exact archived session. |
| 加载更多 | Append the next archive page in the same learning language. |
| 发现课文 | [发现与导入](02_discover_articles_wide.md) |

## Layout and accepted constraints

Keep the list inside the application navigation shell.

Returning from active Study saves and pauses the run. Continue Studying shows the most recently accepted unfinished portion with its chapter where available and its source sentence range. Completing a newer portion makes the previous unfinished portion available again. A started whole-article practice has its own continuation row from the time the session is saved, with the sentence counter and an earlier-revision label when applicable. Each row resumes its saved revision, scope and exact matcher checkpoint. Keep the copy and counters calm and preserve long-work progress across sessions.

[Practice and responsive layouts](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [Daily study and portion preview](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)

The wireframe shows Earlier Practice expanded. Its records show the source revision, any accepted sentence range, completion status and archive time in newest-first order. Keyboard entry focuses Back at the top of the review. Back returns to the expanded list and its previous scroll position and restores keyboard focus to the same record's Review action.

For a whole-article row, include the passage title and any earlier-revision label in the action's accessible name. Keyboard review opens the exact revision with Back focused and returns to the originating row at its prior position.
