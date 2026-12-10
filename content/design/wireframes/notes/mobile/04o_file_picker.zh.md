# 选择备份文件（竖屏）

展示调用宿主系统打开文件界面以选择可移植备份文件的交接流程。

[SVG](../../mobile/04o_file_picker.svg) · [另一布局说明](../widescreen/04o_file_picker_wide.md) · [画廊预览](../../preview.html#file-picker)

## 进入与返回

- 从[备份与恢复](04m_backup.md)点击 `恢复备份` 进入。

当以下操作需要返回调用方时，返回来源页面，并保留其当前选中状态与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 选择备份文件 | [确认恢复备份](04n_restore_confirm.md) |
| 取消 | [备份与恢复](04m_backup.md) |

## 布局与已采纳约束

调用系统级打开文件选择器。

使用带有备份文件类型筛选的宿主选择器。在允许执行替换前先校验所选备份文件。点击“取消”时保持现有数据存储与当前界面状态不变。

[偏好与配置](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [偏好与备份契约](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
