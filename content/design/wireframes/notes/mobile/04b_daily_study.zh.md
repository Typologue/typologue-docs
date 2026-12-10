# 每日学习量（竖屏）

为所选学习语言设置按字符数或词数计算的每日目标。

[SVG](../../mobile/04b_daily_study.svg) · [其他布局说明](../widescreen/04b_daily_study_wide.md) · [图库预览](../../preview.html#daily-study)

## 进入与返回

- 通过`每日学习量`从[设置（日语）](04_settings.md)进入。
- 通过`每日学习量`从[设置（英语）](04c_settings_english.md)进入。
- 通过`每日学习量`从[设置（韩语）](04r_settings_korean.md)进入。

点击“保存”、“取消”或“返回”后，返回来源设置页面并恢复其滚动位置与键盘焦点。编辑器内的语言切换会为每种语言保留草稿；“保存”会应用编辑器中当前显示的语言设置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 学习语言 | [选择学习语言](04e_learning_language.md) |
| 保存 / 取消 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回所选语言的设置页面。 |
| 滑块 / 字数 / 词数 / 略多 | 同一页面。就地更新数值、取整方向与预计用时。 |

## 布局与已采纳约束

将偏好开关置于范围滑块下方，并保持预计用时可见。

滑块与数字输入框共用同一个值。有效目标为 1 到 10,000 之间的整数。无效输入会连同范围提示一并保留显示，直至被修正或通过滑块更改。根据当前语言、学习量与单位显示预计用时，并在使用学习者已保存节奏时标明估算依据。该布尔开关用于在“略多”与“略少”之间选择，默认为略少。目标学习量按整句切分建议生效。

[偏好与配置](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [偏好与备份契约](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
