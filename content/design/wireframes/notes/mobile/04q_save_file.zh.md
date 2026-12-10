# 保存导出文件（竖屏）

为备份文件或 CSV 报告选择本地文件名与保存路径。

[SVG](../../mobile/04q_save_file.svg) · [另一布局说明](../widescreen/04q_save_file_wide.md) · [画廊预览](../../preview.html#save-file)

## 进入与返回

- 从[备份与恢复](04m_backup.md)点击 `导出备份 / 导出错词表` 进入。

当以下操作需要返回调用方时，返回来源页面，并保留其当前选中状态与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 保存 / 取消 | [备份与恢复](04m_backup.md) |

## 布局与已采纳约束

展示本地保存交接界面，不暗示存在任何云端存储。

由宿主系统控制保存对话框及覆盖确认行为。备份使用 ZIP 格式，错词报告使用 CSV 格式，操作结果均返回至“备份与恢复”页面。

[偏好与配置](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [偏好与备份契约](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
