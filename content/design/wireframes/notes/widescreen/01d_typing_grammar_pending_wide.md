# Grammar Pending (Widescreen)

Show a valid grammar card while further points for the same sentence arrive.

[SVG](../../widescreen/01d_typing_grammar_pending_wide.svg) · [Other layout notes](../mobile/01d_typing_grammar_pending.md) · [Gallery](../../preview.html#grammar-pending)

## Entry and return

- From [常规精读](01_typing_practice_wide.md) via `语法`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 准备完成 | [常规精读](01_typing_practice_wide.md) |
| 返回 | [我的练习](01e_practice_library_wide.md) |
| 专注模式 | [专注模式](01b_typing_practice_focus_wide.md) |
| 查看摘要 | [课文概览](06_article_overview_wide.md) |
| 句子 | [当前句子](01f_study_sentence_wide.md) |
| 单词 | [当前单词](01g_study_word_wide.md) |
| 定位原句 | [课文原句](05e_passage_occurrence_wide.md) |

## Layout and accepted constraints

Place the optional live pace, accuracy and rejected-input count to the right of the progress bar and beneath the Focus Mode button. Use the shared typing statistics switch and saved CPM or WPM selection. Show a dash for unavailable pace or accuracy. Keep the visible error count from zero. Hide the group when the switch is off. Keep session tracking, reading-time estimates, and completion review available. [Typing statistics settings](04s_typing_statistics_wide.md)

Add results in the right-hand grammar panel without moving the typing caret.

Keep the passage, active key and available cards usable immediately. Use the same aligned ruby, n/e/ko styles and nn key policy as Standard Study. Keep the pending label in the grammar area.

Refresh the visible explanation when the result for the current sentence and reference language arrives. Keep the reading column and partial typing input.

Use the same construction identity and exact source span for a verified expression alias in Study, review and the original sentence view.

[Practice and responsive layouts](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [Daily study and portion preview](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)
