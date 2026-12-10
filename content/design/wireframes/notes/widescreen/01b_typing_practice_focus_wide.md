# Focus Mode (Widescreen)

Provide an uninterrupted single reading sheet during an active session. When romaji is visible, show `ha (wa)` above the topic particle は. Its active key hint is `ha`.

[SVG](../../widescreen/01b_typing_practice_focus_wide.svg) · [Other layout notes](../mobile/01b_typing_practice_focus.md) · [Gallery](../../preview.html#focus)

## Entry and return

- From [常规精读](01_typing_practice_wide.md) via `专注模式`.
- From [语法准备中](01d_typing_grammar_pending_wide.md) via `专注模式`.
- From [专注查词](01c_focus_word_lookup_wide.md) via `关闭查词 / Esc`.
- From [当前句子](01f_study_sentence_wide.md) via `专注模式`.
- From [当前单词](01g_study_word_wide.md) via `专注模式`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 查词 / 点击当前单词 | [专注查词](01c_focus_word_lookup_wide.md) |
| 退出专注模式 / Esc | [常规精读](01_typing_practice_wide.md) |
| 重打本句 | Same screen. Reset the current sentence attempt on the same sheet. |
| 朗读当前句 | Same screen. Play the current sentence. |
| 完成长文片段 | [长文片段完成](05f_portion_complete_wide.md) |
| 完成短课文 | [课文回顾](05_completion_summary_wide.md) |

## Layout and accepted constraints

Keep dialogue turns readable on the same passage sheet. Show the source speaker's name at the start of each turn while typing continues on the utterance.

Hide the navigation rail and analytical sidebar. Keep the title, exit button and progress line at the top while the passage scrolls. Align the title and exit to the window edges above the centered reading sheet. The exit includes Esc. Keyboard exit returns focus to the visible Standard Study mode button.

Preserve the same word alignment, partial input and nn rule. Keep only number-free progress, retry, lookup, localized speaker and explicit exit in the passage view.

When resuming or typing, keep the active word and its key hint in the visible passage below the header. Manual scrolling can browse elsewhere in the passage. Continue following the target on the next input gesture.

[Practice and responsive layouts](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [Daily study and portion preview](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)
