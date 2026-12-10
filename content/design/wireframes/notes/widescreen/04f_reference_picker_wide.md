# Choose Reference Language (Widescreen)

Set one of the two override slots for the selected study language.

[SVG](../../widescreen/04f_reference_picker_wide.svg) · [Other layout notes](../mobile/04f_reference_picker.md) · [Gallery](../../preview.html#reference-picker)

## Entry and return

- From [参考语言](04d_reference_languages_wide.md) via `首选参考语言 / 第二参考语言`.
- From [当前句子](01f_study_sentence_wide.md) or the Standard Study passage via `参考语言`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 选择语言 / 不使用 / 取消 | [参考语言](04d_reference_languages_wide.md) |
| 选择语言 / 取消 in Study | Return to the same Study panel and reference control. |

## Layout and accepted constraints

Provide the same choices in a keyboard-accessible overlay.

Offer entries in the configured library that differ from the learning language and are not in the other slot. An empty slot is valid. On save, preserve the two-choice cap and relative priority.

In Study, list the two active references and mark the selected one. Choosing a language updates the current translation and explanations. Cancel or Escape retains the reference. The picker receives keyboard input until it closes, and the typed prefix stays in place.

[Preferences and configuration](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [Preference and backup contracts](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
