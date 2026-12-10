# 选择参考语言（竖屏）

为所选学习语言设置两个参考语言覆盖槽位之一。

[SVG](../../mobile/04f_reference_picker.svg) · [其他布局说明](../widescreen/04f_reference_picker_wide.md) · [图库预览](../../preview.html#reference-picker)

## 进入与返回

- 通过`首选参考语言 / 第二参考语言`从[参考语言](04d_reference_languages.md)进入。
- 通过`参考语言`从[当前句子](01f_study_sentence.md)或常规精读课文页进入。

当下方操作需路由回调用方时，使用来源视图处理“返回”或“取消”，并保留其选中项与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 选择语言 / 不使用 / 取消 | [参考语言](04d_reference_languages.md) |
| 在精读中选择语言 / 取消 | 返回原精读面板与参考语言控件。 |

## 布局与已采纳约束

列出可用的参考语言以及明确的置空选项。

提供已配置参考语言库中不同于学习语言且未被另一槽位占用的条目。允许将槽位留空。保存时保留最多两项的上限及相对优先级。

在精读界面中，列出当前生效的两种参考语言并标记已选语言。选择语言会更新当前句子译文与解读说明；点击“取消”或按 Esc 键则保留原参考语言。选择器在关闭前接收键盘输入，已输入的前缀保持原位不变。

[偏好与配置](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [偏好与备份契约](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
