# 选择参考语言（宽屏）

为所选学习语言设置两个覆盖槽位之一。

[SVG](../../widescreen/04f_reference_picker_wide.svg) · [其他布局说明](../mobile/04f_reference_picker.md) · [总览图库](../../preview.html#reference-picker)

## 进入与返回

- 来自[参考语言](04d_reference_languages_wide.md)，通过 `首选参考语言 / 第二参考语言` 进入。
- 来自[当前句子](01f_study_sentence_wide.md)或常规精读课文区，通过 `参考语言` 进入。

当下方操作路由回调用方时，点击“返回”或“取消”将回到来源视图，并保留其当前选中项与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 选择语言 / 不使用 / 取消 | [参考语言](04d_reference_languages_wide.md) |
| 精读中的“选择语言 / 取消” | 返回同一精读面板及参考语言控件。 |

## 布局与已确认约束

在支持键盘操作的浮层中提供相同的选项。

提供已配置语言库中不同于当前学习语言且未占用于另一槽位的语言条目。空槽位有效。保存时保持最多两项的上限及相对优先级。

在精读中列出当前生效的两种参考语言并标记当前选中项。选择语言后会更新当前译文与释义；点击“取消”或按 Escape 键则保留原参考语言。选择器在关闭前接收键盘输入，已输入的前缀保持不变。

[偏好与配置](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [偏好与备份契约](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
