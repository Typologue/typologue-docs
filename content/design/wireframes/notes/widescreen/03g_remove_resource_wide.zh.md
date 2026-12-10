# 确认卸载资源（宽屏）

确认卸载在管理界面中选中的具体已安装发行版。

[SVG](../../widescreen/03g_remove_resource_wide.svg) · [其他布局说明](../mobile/03g_remove_resource.md) · [图库](../../preview.html#resource-remove)

## 进入与返回

- 从 [管理语言资料包](03b_language_pack_wide.md) 通过 `卸载` 进入。
- 从 [管理本地语言模型](03c_language_model_wide.md) 通过 `卸载` 进入。
- 从 [管理翻译模型](03d_translation_model_wide.md) 通过 `卸载` 进入。
- 从 [管理朗读语音包](03e_voice_pack_wide.md) 通过 `卸载` 进入。

当下方操作返回调用方时，返回至来源界面，并保留其选中状态与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 取消 | [来源界面](../../README.md#shared-navigation-and-overlays)。返回至所选资源的详情页。 |
| 卸载 | [来源界面](../../README.md#shared-navigation-and-overlays)。在刷新清单后返回至资源目录或存储管理界面。 |

## 布局与已确认约束

采用居中确认弹窗，并在取消时恢复焦点。

显示所选资源及其已安装体积。保留课文、学习进度、收藏与笔记。若存在阻止立即移除的依赖关系，在资源上下文中说明原因。

进入时默认聚焦“取消”，取消后将焦点返回至“卸载”。从资源目录卸载推荐资料包后，刷新列表并将焦点置于重新显示的推荐项的“导入”按钮上。

[资源与模型管理](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [分发与安装](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
