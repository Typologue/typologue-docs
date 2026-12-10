# Focus Word Lookup (Widescreen)

Inspect the active word in a transient card while staying in Focus Mode.

[SVG](../../widescreen/01c_focus_word_lookup_wide.svg) · [Other layout notes](../mobile/01c_focus_word_lookup.md) · [Gallery](../../preview.html#focus-lookup)

## Entry and return

- From [专注模式](01b_typing_practice_focus_wide.md) via `查词 / 点击当前单词`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 关闭查词 / Esc | [专注模式](01b_typing_practice_focus_wide.md) |
| 退出专注模式 | [常规精读](01_typing_practice_wide.md) |
| 朗读当前单词 | Same screen. Play the word locally. |

## Layout and accepted constraints

Use `关闭查词` for the dismiss control’s accessible name.

Keep the lookup in the single sheet without restoring the inspector.

Retain the same caret, ruby alignment and input state. Keep the speaker next to the headword. Esc dismisses a visible speaker tooltip and keeps focus on the speaker. The next Esc closes the lookup, and Esc from Focus with the lookup closed exits the mode. Keyboard activation focuses the close control, and keyboard dismissal restores focus to the word or Lookup control that opened the card. Keep focus through the definition update.

[Practice and responsive layouts](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [Daily study and portion preview](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)

The speaker reflects availability for the selected word. The Linux draft can use an installed voice and the pinned reading when the pack has no clip for that word.
