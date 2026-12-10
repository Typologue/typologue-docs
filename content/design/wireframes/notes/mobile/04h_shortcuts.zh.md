# 键盘快捷键（竖屏）

查看并自定义已知的打字与朗读操作快捷键。

[SVG](../../mobile/04h_shortcuts.svg) · [其他布局说明](../widescreen/04h_shortcuts_wide.md) · [图库预览](../../preview.html#shortcuts)

## 进入与返回

- 通过`键盘快捷键`从[设置（日语）](04_settings.md)进入。
- 通过`键盘快捷键`从[设置（英语）](04c_settings_english.md)进入。
- 通过`键盘快捷键`从[设置（韩语）](04r_settings_korean.md)进入。
- 通过`保存 / 取消`从[修改快捷键](04i_shortcut_capture.md)进入。

当下方操作需路由回调用方时，使用来源视图处理“返回”或“取消”，并保留其选中项与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 选择快捷键 | [修改快捷键](04i_shortcut_capture.md) |
| 返回 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回来源语言的设置页面。 |
| 恢复默认 | 同一页面。在此偏好设置视图中恢复快捷键默认配置。 |

## 布局与已采纳约束

为外接键盘提供可逐行独立点击的快捷键条目。

默认保留 Alt+S 用于朗读句子、Alt+W 用于朗读单词。任何更改都必须通过显式编辑完成。保留专注模式的退出按键行为，并避免在快捷键编辑器之外捕获学习按键。

[偏好与配置](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [偏好与备份契约](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
