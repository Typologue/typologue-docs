# 管理本地语言模型（竖屏）

管理从资源目录或存储管理中选中的已安装课文解读模型。

[SVG](../../mobile/03c_language_model.svg) · [另一布局说明](../widescreen/03c_language_model_wide.md) · [图库](../../preview.html#language-model)

## 进入与返回

- 从[离线资源](03_resource_manager.md)通过 `管理（课文解读模型）` 进入。
- 从[存储管理](08b_storage_manager.md)通过 `查看课文解读模型` 进入。

当下方操作需要返回调用方时，返回来源页面，并保留其当前选中项与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 导入更新 | [选择资源文件](03h_resource_file_picker.md)。将文件选择器过滤为兼容的模型配套包。 |
| 卸载 | [确认卸载资源](03g_remove_resource.md) |
| 返回 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回打开此资源的资源目录或存储列表。 |

## 布局与已确认约束

使用独立详情页，并将“导入更新”与“卸载”作为分离的操作入口。

说明本地模型及其承担的摘要、单词与语法解读任务，并明确区分磁盘占用字节数与模型运行时的内存占用。

桌面端构建版本会为每个已导入的模型配套包分别显示实测权重、运行器及支持文件大小。可通过模型详情页导入更新，使用版本选择与重启控件切换版本，并在同一详情页中卸载未启用的版本。

[离线资源与模型管理](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [分发与按需安装](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
