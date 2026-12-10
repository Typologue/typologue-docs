# 参考语言（宽屏）

维护有序的全局参考语言库以及按学习语言单独覆盖的设置。

[SVG](../../widescreen/04d_reference_languages_wide.svg) · [其他布局说明](../mobile/04d_reference_languages.md) · [总览图库](../../preview.html#reference-languages)

## 进入与返回

- 来自[设置（日语）](04_settings_wide.md)，通过 `参考语言` 进入。
- 来自[设置（英语）](04c_settings_english_wide.md)，通过 `参考语言` 进入。
- 来自[设置（韩语）](04r_settings_korean_wide.md)，通过 `参考语言` 进入。
- 来自[选择参考语言](04f_reference_picker_wide.md)，通过 `选择语言 / 不使用 / 取消` 返回。
- 来自[添加参考语言](04p_add_reference_wide.md)，通过 `添加 / 取消` 返回。
- 来自[课文解读设置](04j_analysis_settings_wide.md)，通过 `参考语言` 进入。

当下方操作路由回调用方时，点击“返回”或“取消”将回到来源视图，并保留其当前选中项与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 添加语言 | [添加参考语言](04p_add_reference_wide.md) |
| 学习语言 | [选择学习语言](04e_learning_language_wide.md) |
| 首选参考语言 / 第二参考语言 | [选择参考语言](04f_reference_picker_wide.md) |
| 保存 / 取消 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回设置页或来源解读面板。 |
| 拖动 / 移除 / 使用全局顺序 | 当前页面。编辑暂存列表及受影响的继承选项。 |

## 布局与已确认约束

将全局优先级列表与所选学习语言配置并排显示。

全局列表可包含多种语言。每种学习语言最多解析出两种互不相同的参考语言，且排除该学习语言自身。保留显式自定义顺序，并可通过开关恢复继承全局顺序。保持其独立于应用界面语言（locale）。

[偏好与配置](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [偏好与备份契约](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
