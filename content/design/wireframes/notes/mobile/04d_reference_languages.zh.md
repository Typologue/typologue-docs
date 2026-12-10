# 参考语言（竖屏）

维护全局有序参考语言列表及各学习语言的独立覆盖配置。

[SVG](../../mobile/04d_reference_languages.svg) · [其他布局说明](../widescreen/04d_reference_languages_wide.md) · [图库预览](../../preview.html#reference-languages)

## 进入与返回

- 通过`参考语言`从[设置（日语）](04_settings.md)进入。
- 通过`参考语言`从[设置（英语）](04c_settings_english.md)进入。
- 通过`参考语言`从[设置（韩语）](04r_settings_korean.md)进入。
- 通过`选择语言 / 不使用 / 取消`从[选择参考语言](04f_reference_picker.md)进入。
- 通过`添加 / 取消`从[添加参考语言](04p_add_reference.md)进入。
- 通过`参考语言`从[课文解读设置](04j_analysis_settings.md)进入。

当下方操作需路由回调用方时，使用来源视图处理“返回”或“取消”，并保留其选中项与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 添加语言 | [添加参考语言](04p_add_reference.md) |
| 学习语言 | [选择学习语言](04e_learning_language.md) |
| 首选参考语言 / 第二参考语言 | [选择参考语言](04f_reference_picker.md) |
| 保存 / 取消 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回设置页或来源解读面板。 |
| 拖动 / 移除 / 使用全局顺序 | 同一页面。编辑暂存列表及受影响的继承选项。 |

## 布局与已采纳约束

将可重新排序的参考语言库置于所选学习语言配置之上。

全局列表可包含多种语言。每种学习语言最多解析出两种不同的参考语言，并排除该学习语言自身。保留显式自定义顺序，并可通过开关恢复继承全局顺序。保持语言区域（locale）彼此独立。

[偏好与配置](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [偏好与备份契约](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
