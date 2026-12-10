# Current Word (Widescreen)

Open the compact Standard Study word panel beside partial typing.

[SVG](../../widescreen/01g_study_word_wide.svg) · [Other layout notes](../mobile/01g_study_word.md) · [Gallery](../../preview.html#study-word)

## Entry and return

- From [常规精读](01_typing_practice_wide.md) via `单词 / 当前单词`.
- From [语法准备中](01d_typing_grammar_pending_wide.md) via `单词`.
- From [当前句子](01f_study_sentence_wide.md) via `单词`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 查看单词 | [单词详情](05d_word_detail_wide.md). Back restores the same word panel, its loaded character facts, and its scroll position. Keyboard return focuses this action. |
| 句子 | [当前句子](01f_study_sentence_wide.md) |
| 语法 | [常规精读](01_typing_practice_wide.md) |
| 查看摘要 | [课文概览](06_article_overview_wide.md) |
| 专注模式 | [专注模式](01b_typing_practice_focus_wide.md) |
| 返回 | [我的练习](01e_practice_library_wide.md) |

## Layout and accepted constraints

Use `单词` for the study tab and `查看单词` for the detail action.

Place the optional live pace, accuracy and rejected-input count to the right of the progress bar and beneath the Focus Mode button. Use the shared typing statistics switch and saved CPM or WPM selection. Hide the group when the switch is off. Keep session tracking, reading-time estimates, and completion review available. [Typing statistics settings](04s_typing_statistics_wide.md)

Use one word card above the grammar panel while the passage retains focus.

Keep the queried sense, kana and word speaker tied to the current word. Preserve input state and use the active reference language for available glosses.

When the local model suggests a sense for the current occurrence, show its dictionary gloss, classifications and source together with the available usage note. View Word opens the same dictionary sense and original occurrence. Update the note as the current word or reference changes.

Show a curriculum or exam label beside the definition when its exact source sense supplies an assignment.

Show `汉字构成` below the definitions for written kanji with a complete grouping. Use the current word's exact written form and show the bundled KanjiVG edition.

Show available KANJIDIC2 evidence below the components. Each distinct written kanji has its own published stroke count, readings and English meanings where supplied. Cite the installed edition and keep the current word's contextual reading beside its headword.

[Practice and responsive layouts](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [Daily study and portion preview](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)

The speaker reflects availability for the selected word. The Linux draft can use an installed voice and the pinned reading when the pack has no clip for that word.
