# 管理语言资料包（竖屏）

管理从资源目录或存储管理中选中的已安装日语资料包。

[SVG](../../mobile/03b_language_pack.svg) · [另一布局说明](../widescreen/03b_language_pack_wide.md) · [图库](../../preview.html#language-pack)

## 进入与返回

- 从[离线资源](03_resource_manager.md)通过 `管理（日语资料包）` 进入。
- 从[存储管理](08b_storage_manager.md)通过 `查看日语资料包` 进入。

当下方操作需要返回调用方时，返回来源页面，并保留其当前选中项与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 导入更新 | [选择资源文件](03h_resource_file_picker.md)。将当前资料包标识传入校验流程。 |
| 使用此版本 / 使用内置资料包 | 停留于当前页面。校验所选版本并将其记录为下次启动使用。 |
| 重启并使用资料包 | [我的练习](01e_practice_library.md)。在保留同一份学习数据的前提下启用所选版本。 |
| 卸载 | [确认卸载资源](03g_remove_resource.md) |
| 返回 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回打开此资源的资源目录或存储列表。 |

## 布局与已确认约束

使用独立详情页，并将“导入更新”与“卸载”作为分离的操作入口。

展示已安装的语言数据及其占用大小，并将资料包视为独立分发的资源材料。

根据该发布版本的清单填充“包含内容”列表。当“当前使用”与“下次启动使用”状态同时适用时，一并展示两者。

明确显示当前窗口正在使用的版本以及为下次启动选择的版本。内置资料包始终保留作为兜底版本；“卸载”仅适用于当前未启用的已导入版本。

[离线资源与模型管理](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [分发与按需安装](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
