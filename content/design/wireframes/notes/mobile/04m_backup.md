# Backup & Restore (Portrait)

Export a portable backup, restore one, or export a separate mistake report.

[SVG](../../mobile/04m_backup.svg) · [Other layout notes](../widescreen/04m_backup_wide.md) · [Gallery](../../preview.html#backup)

## Entry and return

- From [设置（日语）](04_settings.md) via `备份与恢复`.
- From [设置（英语）](04c_settings_english.md) via `备份与恢复`.
- From [设置（韩语）](04r_settings_korean.md) via `备份与恢复`.
- From [选择备份文件](04o_file_picker.md) via `取消`.
- From [保存导出文件](04q_save_file.md) via `保存 / 取消`.
- From [确认恢复备份](04n_restore_confirm.md) via `恢复备份 / 取消`.

Back returns to the originating Settings profile with its scroll position and keyboard focus. Returning from the file picker or restore confirmation focuses Restore backup. Returning from the save dialog focuses the export action that opened it.

| Control or event | Destination and behavior |
| --- | --- |
| 导出备份 / 导出错词表 | [保存导出文件](04q_save_file.md) |
| 恢复备份 | [选择备份文件](04o_file_picker.md) |
| 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the active settings profile. |

## Layout and accepted constraints

Keep the three operations as separate tap targets.

Use a local backup and filesystem destinations. Preserve included reading history, progress and notes. Treat CSV as a report and verify backup contents before replacing data.

[Preferences and configuration](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [Preference and backup contracts](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
