# 备份与恢复（竖屏）

导出可移植备份、恢复已有备份，或单独导出错词报告。

[SVG](../../mobile/04m_backup.svg) · [另一布局说明](../widescreen/04m_backup_wide.md) · [画廊预览](../../preview.html#backup)

## 进入与返回

- 从[设置（日语）](04_settings.md)点击 `备份与恢复` 进入。
- 从[设置（英语）](04c_settings_english.md)点击 `备份与恢复` 进入。
- 从[设置（韩语）](04r_settings_korean.md)点击 `备份与恢复` 进入。
- 从[选择备份文件](04o_file_picker.md)点击 `取消` 返回。
- 从[保存导出文件](04q_save_file.md)点击 `保存 / 取消` 返回。
- 从[确认恢复备份](04n_restore_confirm.md)点击 `恢复备份 / 取消` 返回。

点击“返回”回到来源设置页面，并恢复其滚动位置与键盘焦点。从文件选择器或恢复确认页面返回时，焦点回到“恢复备份”按钮；从保存对话框返回时，焦点回到触发该对话框的导出操作按钮。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 导出备份 / 导出错词表 | [保存导出文件](04q_save_file.md) |
| 恢复备份 | [选择备份文件](04o_file_picker.md) |
| 返回 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回当前激活的设置页面。 |

## 布局与已采纳约束

将三项操作保留为相互独立的点击目标。

使用本地备份与本地文件系统存储路径。保留包含在备份中的阅读历史、学习进度与笔记。将 CSV 视为纯导出报告，并在替换本地数据前校验备份内容。

[偏好与配置](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [偏好与备份契约](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
