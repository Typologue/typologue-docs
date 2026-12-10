# 管理本地语言模型（宽屏）

管理从目录或存储列表中选择的已安装课文解读模型。

[SVG](../../widescreen/03c_language_model_wide.svg) · [其他布局说明](../mobile/03c_language_model.md) · [图库](../../preview.html#language-model)

## 进入与返回

- 从 [离线资源](03_resource_manager_wide.md) 通过 `管理（课文解读模型）` 进入。
- 从 [存储管理](08b_storage_manager_wide.md) 通过 `查看课文解读模型` 进入。

当下方操作返回调用方时，返回至来源界面，并保留其选中状态与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 导入更新 | [选择资源文件](03h_resource_file_picker_wide.md)，并将选择器筛选范围限定为兼容的模型配套包。 |
| 卸载 | [确认卸载资源](03g_remove_resource_wide.md) |
| 返回 | [来源界面](../../README.md#shared-navigation-and-overlays)。返回至打开此资源的目录或存储列表。 |

## 布局与已确认约束

将所有发行版详情与对应操作保持在资源工作区内。

说明该本地模型及其服务的摘要、单词与语法解析任务。磁盘占用字节数应与模型运行时内存占用区分展示。

桌面端构建会为每个已导入的配套包显示实测权重、运行器及支持文件体积。详情页为该发行版提供导入更新、下次启动版本选择、重启及卸载控件。

[资源与模型管理](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [分发与安装](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
