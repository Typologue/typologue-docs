# Select Backup File (Portrait)

Show the host open-file handoff for a portable backup.

[SVG](../../mobile/04o_file_picker.svg) · [Other layout notes](../widescreen/04o_file_picker_wide.md) · [Gallery](../../preview.html#file-picker)

## Entry and return

- From [备份与恢复](04m_backup.md) via `恢复备份`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 选择备份文件 | [确认恢复备份](04n_restore_confirm.md) |
| 取消 | [备份与恢复](04m_backup.md) |

## Layout and Interaction

Use the system open-file picker.

Use the host picker with backup-type filtering. Validate the chosen backup before enabling replacement. Cancel keeps the store and current screen state.

[Preferences and configuration](../../../study-and-interface.md) · [Local storage and backup](../../../storage-and-backup.md)
