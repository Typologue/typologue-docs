# 确认卸载资源（竖屏）

确认卸载在资源管理页面中所选中的指定已安装版本。

[SVG](../../mobile/03g_remove_resource.svg) · [另一布局说明](../widescreen/03g_remove_resource_wide.md) · [图库](../../preview.html#resource-remove)

## 进入与返回

- 从[管理语言资料包](03b_language_pack.md)通过 `卸载` 进入。
- 从[管理本地语言模型](03c_language_model.md)通过 `卸载` 进入。
- 从[管理翻译模型](03d_translation_model.md)通过 `卸载` 进入。
- 从[管理朗读语音包](03e_voice_pack.md)通过 `卸载` 进入。

当下方操作需要返回调用方时，返回来源页面，并保留其当前选中项与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 取消 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回所选资源的详情页。 |
| 卸载 | [来源页面](../../README.md#shared-navigation-and-overlays)。刷新资源清单后返回资源目录或存储管理页面。 |

## 布局与已确认约束

在资源详情页上方使用确认弹层，并将“取消”与“卸载”作为分离的操作按钮。

显示所选资源及其已安装大小。卸载时保留课文文本、学习进度、收藏与笔记；若存在阻碍立即移除的依赖关系，在当前资源上下文中说明原因。

进入确认弹层时将键盘焦点置于“取消”，取消后将焦点返回至“卸载”。从资源目录中卸载推荐资料包后，刷新列表并将焦点置于还原后的推荐条目“导入”按钮上。

[离线资源与模型管理](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [分发与按需安装](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
