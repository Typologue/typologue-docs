# Current Sentence (Widescreen)

Open the sentence panel for the active target in Standard Study.

[SVG](../../widescreen/01f_study_sentence_wide.svg) · [Other layout notes](../mobile/01f_study_sentence.md) · [Gallery](../../preview.html#study-sentence)

## Entry and return

- From [常规精读](01_typing_practice_wide.md) via `句子 / 当前句子`.
- From [语法准备中](01d_typing_grammar_pending_wide.md) via `句子`.
- From [当前单词](01g_study_word_wide.md) via `句子`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 定位原句 | [课文原句](05e_passage_occurrence_wide.md) |
| 语法 | [常规精读](01_typing_practice_wide.md) |
| 单词 | [当前单词](01g_study_word_wide.md) |
| 查看摘要 | [课文概览](06_article_overview_wide.md) |
| 专注模式 | [专注模式](01b_typing_practice_focus_wide.md) |
| 返回 | [我的练习](01e_practice_library_wide.md) |
| 朗读当前句 | Same screen. Play the selected sentence. |
| 参考语言 | [选择参考语言](04f_reference_picker_wide.md). Choose an active reference for this sentence. |
| 重试译文 | Same screen. Prepare the failed translation for the current sentence and reference. |

## Layout and accepted constraints

When the source supplies a speaker name, show it above the current sentence beside the existing playback control.

Place the optional live pace, accuracy and rejected-input count to the right of the progress bar and beneath the Focus Mode button. Use the shared typing statistics switch and saved CPM or WPM selection. Hide the group when the switch is off. Keep session tracking, reading-time estimates, and completion review available. [Typing statistics settings](04s_typing_statistics_wide.md)

Show the sentence panel in the inspector while leaving the passage in place.

Keep typing available and update the sentence panel from the current source anchor. Align any visible furigana and romaji to the pinned words, using the same display settings and wrapping rules as the passage. Keep the caret and input hint in the passage. Show the selected reference translation below the annotated source.

Keep keyboard focus on the translation toggle or reference selector after a change. Preserve partial input.

Show a failed translation and its retry action in the existing translation area. Keep keyboard focus on the pending status and then on the ready result or retry action. A change of reference or active sentence supersedes the earlier reply.

[Practice and responsive layouts](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [Daily study and portion preview](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)
