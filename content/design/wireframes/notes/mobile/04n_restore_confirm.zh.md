# 确认恢复备份（竖屏）

在所选备份通过校验后，确认执行限定范围的本地数据替换。

[SVG](../../mobile/04n_restore_confirm.svg) · [另一布局说明](../widescreen/04n_restore_confirm_wide.md) · [画廊预览](../../preview.html#restore-confirm)

## 进入与返回

- 从[选择备份文件](04o_file_picker.md)点击 `选择备份文件` 进入。

当以下操作需要返回调用方时，返回来源页面，并保留其当前选中状态与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 恢复备份 / 取消 | [备份与恢复](04m_backup.md) |

## 布局与已采纳约束

在视觉上明确区分替换操作与取消操作。

明确说明当前本地数据将被替换。仅当暂存备份通过校验时才启用确认按钮，且初始焦点置于“取消”按钮。替换过程中保持确认界面可见并禁用所有操作按钮。若替换失败，显示错误信息，保持原有数据完整不变，将焦点返回“取消”按钮，并允许重试。点击“取消”时释放暂存副本。

[偏好与配置](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [偏好与备份契约](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
