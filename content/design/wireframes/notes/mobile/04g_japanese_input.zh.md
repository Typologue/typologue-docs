# 日语输入方式（竖屏）

为后续日语练习方案设置输入模式。

[SVG](../../mobile/04g_japanese_input.svg) · [其他布局说明](../widescreen/04g_japanese_input_wide.md) · [图库预览](../../preview.html#japanese-input)

## 进入与返回

- 通过`输入方式`从[设置（日语）](04_settings.md)进入。

当下方操作需路由回调用方时，使用来源视图处理“返回”或“取消”，并保留其选中项与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 选择模式 / 取消 | [设置（日语）](04_settings.md) |

## 布局与已采纳约束

使用紧凑的两选项选择器。

直接罗马字输入使用 nn 输入“ん”，而日语输入法（IME）模式接收已上屏的输入内容。保留当前活跃会话已锁定的输入方案及其未完成输入。

[偏好与配置](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [偏好与备份契约](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
