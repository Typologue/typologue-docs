# 课文解读设置（竖屏）

管理摘要、语法和单词的显示开关，并打开配套资源页面。

[SVG](../../mobile/04j_analysis_settings.svg) · [其他布局说明](../widescreen/04j_analysis_settings_wide.md) · [图库预览](../../preview.html#analysis-settings)

## 进入与返回

- 通过`课文解读`从[设置（日语）](04_settings.md)进入。
- 通过`课文解读`从[设置（英语）](04c_settings_english.md)进入。
- 通过`课文解读`从[设置（韩语）](04r_settings_korean.md)进入。

当下方操作需路由回调用方时，使用来源视图处理“返回”或“取消”，并保留其选中项与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 参考语言 | [参考语言](04d_reference_languages.md) |
| 语言包与模型 | [离线资源](03_resource_manager.md) |
| 模型路由 | [模型路由](04v_model_routing.md) |
| 远端 API 配置 | [远端 API 配置](04t_api_profiles.md) |
| 返回 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回当前活跃的设置配置页面。 |
| 摘要 / 语法 / 单词 | 同一页面。就地更改显示偏好设置。 |
| 跨篇复习 | 同一页面。启用或暂停共享跨篇索引及其关联列表。 |

## 布局与已采纳约束

对应开关使用内容标签`语法`和`单词`。

将功能开关置于参考语言和离线资源入口之上。

保持解读本地且异步执行。复用当前生效的参考语言偏好，不再另设一套译文语言顺序。设置更改不影响已采纳的会话状态。

[偏好与配置](../../../product/vision-and-prd.md#34-preferences--configuration-04_settingssvg--04_settings_widesvg) · [偏好与备份契约](../../../architecture/storage-and-backup.md#5-preferences-transfer-and-evolution)
