# Confirm Backup Restore (Widescreen)

Confirm the scoped replacement after the selected backup has been validated.

[SVG](../../widescreen/04n_restore_confirm_wide.svg) · [Other layout notes](../mobile/04n_restore_confirm.md) · [Gallery](../../preview.html#restore-confirm)

## Entry and return

- From [选择备份文件](04o_file_picker_wide.md) via `选择备份文件`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 恢复备份 / 取消 | [备份与恢复](04m_backup_wide.md) |

## Layout and accepted constraints

Show the validated archive and its effect together in a modal.

State that the current local data will be replaced. Only enable confirmation for a validated staged backup and initially focus Cancel. Keep the confirmation visible and disable its actions during replacement. On failure, show the error, keep the original store intact, and return focus to Cancel while allowing another attempt. Cancel releases the staged copy.

[Preferences and configuration](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [Preference and backup contracts](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
