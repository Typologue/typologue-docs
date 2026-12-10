# 每日学习量（宽屏）

为所选学习语言设置以字符数或词数计的目标学习量。

[SVG](../../widescreen/04b_daily_study_wide.svg) · [其他布局说明](../mobile/04b_daily_study.md) · [总览图库](../../preview.html#daily-study)

## 进入与返回

- 来自[设置（日语）](04_settings_wide.md)，通过 `每日学习量` 进入。
- 来自[设置（英语）](04c_settings_english_wide.md)，通过 `每日学习量` 进入。
- 来自[设置（韩语）](04r_settings_korean_wide.md)，通过 `每日学习量` 进入。

点击“保存”、“取消”或“返回”后，回到来源设置配置页，并恢复其滚动位置与键盘焦点。在编辑器内切换学习语言时会为每种语言保留草稿；点击“保存”将应用编辑器中当前显示的语言设置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 学习语言 | [选择学习语言](04e_learning_language_wide.md) |
| 保存 / 取消 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回所选语言的设置配置页。 |
| 滑块 / 字数 / 词数 / 略多 | 当前页面。在原位更新数值、浮动方向与用时预估。 |

## 布局与已确认约束

在同一工作区内展示相同的数值输入框、单位选择、开关与用时预估。

滑块与数值输入框共享同一个值。有效目标为 1 至 10,000 之间的整数。若输入无效，应保留该输入并显示范围提示信息，直至被修正或通过滑块更改。根据当前语言、数值与单位显示预估用时，并在采用学习者已保存的输入节奏时予以标注。布尔开关用于选择“略多于”或“略少于”目标，默认为“略少于”。该目标量用于整句选段建议。

[偏好与配置](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [偏好与备份契约](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
