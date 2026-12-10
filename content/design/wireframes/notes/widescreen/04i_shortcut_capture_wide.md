# Edit Shortcut (Widescreen)

Capture a hardware key chord for the selected command.

[SVG](../../widescreen/04i_shortcut_capture_wide.svg) · [Other layout notes](../mobile/04i_shortcut_capture.md) · [Gallery](../../preview.html#shortcut-capture)

## Entry and return

- From [键盘快捷键](04h_shortcuts_wide.md) via `选择快捷键`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 保存 / 取消 | [键盘快捷键](04h_shortcuts_wide.md) |

## Layout and accepted constraints

Focus the capture field and restore focus to the edited shortcut row on close.

Show the pending chord in the field and validate reserved or conflicting bindings before saving. After capturing a chord, Tab moves through Cancel and Save while the field retains the chord. Refocusing the field lets the learner capture another chord. Escape or Cancel preserves the saved binding. If saving fails, retain the pending chord and show the error inside the dialog. If another window changed the settings, refresh the saved bindings and validate the pending chord again before the learner retries.

[Preferences and configuration](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [Preference and backup contracts](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
