# Choose Backup File (Widescreen)

Show the host open-file handoff for a portable backup.

[SVG](../../widescreen/04o_file_picker_wide.svg) · [Other layout notes](../mobile/04o_file_picker.md) · [Gallery](../../preview.html#file-picker)

## Entry and return

- From [备份与恢复](04m_backup_wide.md) via `恢复备份`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 选择备份文件 | [确认恢复备份](04n_restore_confirm_wide.md) |
| 取消 | [备份与恢复](04m_backup_wide.md) |

## Layout and accepted constraints

Use the host system picker in desktop windows and on tablets.

Use the host picker with backup-type filtering. Validate the chosen backup before enabling replacement. Cancel keeps the store and current screen state.

[Preferences and configuration](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [Preference and backup contracts](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
