# 确认恢复备份（宽屏）

在所选备份完成校验后，确认按范围执行本地数据替换。

[SVG](../../widescreen/04n_restore_confirm_wide.svg) · [其他布局说明](../mobile/04n_restore_confirm.md) · [图库](../../preview.html#restore-confirm)

## 进入与返回

- 从 [选择备份文件](04o_file_picker_wide.md) 通过 `选择备份文件` 进入。

当下方操作返回调用方时，回到来源视图，并保留其当前选中项和滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 恢复备份 / 取消 | [备份与恢复](04m_backup_wide.md) |

## 布局与已确认约束

在模态弹窗中同时展示已校验的归档信息及其影响范围。

明确说明当前本地数据将被替换。仅在暂存备份通过校验后才启用确认按钮，且初始焦点落在“取消”上。在执行替换期间保持确认弹窗可见并禁用其操作按钮。若发生失败，显示错误信息、保持原数据存储完整无损，并将焦点退回“取消”同时允许再次尝试。点击“取消”会释放暂存副本。

[偏好与配置](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [偏好与备份契约](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
