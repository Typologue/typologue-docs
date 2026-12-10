# 管理语言资料包（宽屏）

管理从目录或存储列表中选择的已安装日语资料包。

[SVG](../../widescreen/03b_language_pack_wide.svg) · [其他布局说明](../mobile/03b_language_pack.md) · [图库](../../preview.html#language-pack)

## 进入与返回

- 从 [离线资源](03_resource_manager_wide.md) 通过 `管理（日语资料包）` 进入。
- 从 [存储管理](08b_storage_manager_wide.md) 通过 `查看日语资料包` 进入。

当下方操作返回调用方时，返回至来源界面，并保留其选中状态与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 导入更新 | [选择资源文件](03h_resource_file_picker_wide.md)，并将该资料包标识带入校验流程。 |
| 使用此版本 / 使用内置资料包 | 留在本界面。校验所选发行版并记录供下次启动时使用。 |
| 重启并使用资料包 | [我的练习](01e_practice_library_wide.md)。保留原有学习数据并打开所选发行版。 |
| 卸载 | [确认卸载资源](03g_remove_resource_wide.md) |
| 返回 | [来源界面](../../README.md#shared-navigation-and-overlays)。返回至打开此资源的目录或存储列表。 |

## 布局与已确认约束

将所有发行版详情与对应操作保持在资源工作区内。

展示已安装的语言数据及其占用大小，将该资料包视为独立分发的资源。

根据该发行版的清单填充“资料内容”。当当前运行状态与下次启动状态同时适用时，一并展示。

标明当前窗口正在使用的发行版以及下次启动选用的发行版。内置资料包始终可作为兜底选项。卸载操作仅适用于未处于激活状态的已导入发行版。

[资源与模型管理](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [分发与安装](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
