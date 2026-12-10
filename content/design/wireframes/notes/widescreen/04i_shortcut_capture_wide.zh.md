# 修改快捷键（宽屏）

为所选命令捕获一组硬件组合键。

[SVG](../../widescreen/04i_shortcut_capture_wide.svg) · [其他布局说明](../mobile/04i_shortcut_capture.md) · [总览图库](../../preview.html#shortcut-capture)

## 进入与返回

- 来自[键盘快捷键](04h_shortcuts_wide.md)，通过 `选择快捷键` 进入。

当下方操作路由回调用方时，点击“返回”或“取消”将回到来源视图，并保留其当前选中项与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 保存 / 取消 | [键盘快捷键](04h_shortcuts_wide.md) |

## 布局与已确认约束

打开时聚焦到按键捕获输入框，关闭时将焦点还原至被编辑的快捷键行。

在输入框中显示待保存的组合键，并在保存前校验是否涉及保留按键或冲突绑定。捕获组合键后，按 Tab 键可依次移动至“取消”和“保存”，同时输入框保留已捕获的组合键；重新聚焦该输入框可让学习者捕获新的组合键。按 Escape 键或点击“取消”将保留原已保存绑定。若保存失败，应保留待保存的组合键并在弹窗内显示错误信息。若其他窗口修改了设置，需在学习者重试前刷新已保存绑定并重新校验待保存的组合键。

[偏好与配置](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [偏好与备份契约](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
