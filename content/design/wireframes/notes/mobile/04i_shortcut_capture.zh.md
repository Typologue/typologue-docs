# 修改快捷键（竖屏）

为所选命令捕获硬件组合键。

[SVG](../../mobile/04i_shortcut_capture.svg) · [其他布局说明](../widescreen/04i_shortcut_capture_wide.md) · [图库预览](../../preview.html#shortcut-capture)

## 进入与返回

- 通过`选择快捷键`从[键盘快捷键](04h_shortcuts.md)进入。

当下方操作需路由回调用方时，使用来源视图处理“返回”或“取消”，并保留其选中项与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 保存 / 取消 | [键盘快捷键](04h_shortcuts.md) |

## 布局与已采纳约束

确保所选命令名称与“保存”按钮在设备输入区域上方保持可见。

在输入框中显示待保存的组合键，并在保存前校验是否为保留快捷键或存在按键冲突。捕获组合键后，按 Tab 键可在“取消”与“保存”之间移动焦点，同时输入框保留该组合键；重新聚焦输入框可让学习者再次捕获新组合键。按 Esc 键或点击“取消”会保留原已保存绑定。若保存失败，保留待保存组合键并在对话框内显示错误提示；若另一窗口修改了设置，则在学习者重试前先刷新已保存绑定并重新校验待保存组合键。

[偏好与配置](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [偏好与备份契约](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
