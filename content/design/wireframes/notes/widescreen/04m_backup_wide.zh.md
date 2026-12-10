# 备份与恢复（宽屏）

导出可移植备份、从备份恢复，或单独导出错词报告。

[SVG](../../widescreen/04m_backup_wide.svg) · [其他布局说明](../mobile/04m_backup.md) · [图库](../../preview.html#backup)

## 进入与返回

- 从 [设置（日语）](04_settings_wide.md) 通过 `备份与恢复` 进入。
- 从 [设置（英语）](04c_settings_english_wide.md) 通过 `备份与恢复` 进入。
- 从 [设置（韩语）](04r_settings_korean_wide.md) 通过 `备份与恢复` 进入。
- 从 [选择备份文件](04o_file_picker_wide.md) 通过 `取消` 返回。
- 从 [保存导出文件](04q_save_file_wide.md) 通过 `保存 / 取消` 返回。
- 从 [确认恢复备份](04n_restore_confirm_wide.md) 通过 `恢复备份 / 取消` 返回。

返回时回到来源设置配置页，并恢复其滚动位置与键盘焦点。从文件选择器或恢复确认页返回时，焦点回到“恢复备份”；从保存对话框返回时，焦点回到触发它的导出操作。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 导出备份 / 导出错词表 | [保存导出文件](04q_save_file_wide.md) |
| 恢复备份 | [选择备份文件](04o_file_picker_wide.md) |
| 返回 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回当前激活的设置配置页。 |

## 布局与已确认约束

在每项操作旁显示对应的文件格式。

使用本地备份与文件系统目标路径。保留包含的阅读历史、学习进度与笔记。将 CSV 视为报告文件，并在替换本地数据前校验备份内容。

[偏好与配置](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [偏好与备份契约](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
