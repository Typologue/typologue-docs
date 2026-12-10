# 管理翻译模型（宽屏）

管理从目录或存储列表中选择的已安装日语译中文模型。

[SVG](../../widescreen/03d_translation_model_wide.svg) · [其他布局说明](../mobile/03d_translation_model.md) · [图库](../../preview.html#translation-model)

## 进入与返回

- 从 [离线资源](03_resource_manager_wide.md) 通过 `管理（日语译中文模型）` 进入。
- 从 [存储管理](08b_storage_manager_wide.md) 通过 `查看日语译中文模型` 进入。

当下方操作返回调用方时，返回至来源界面，并保留其选中状态与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 导入更新 | [选择资源文件](03h_resource_file_picker_wide.md)，并将翻译模型类型及当前语言方向带入校验流程。 |
| 卸载 | [确认卸载资源](03g_remove_resource_wide.md) |
| 返回 | [来源界面](../../README.md#shared-navigation-and-overlays)。返回至打开此资源的目录或存储列表。 |

## 布局与已确认约束

将所有发行版详情与对应操作保持在资源工作区内。

显示语言方向及当前已安装体积。语言可用性应独立于学习者的参考语言优先级。

原生 Linux、macOS、Windows 以及支持翻译的移动端客户端均会为已导入发行版提供“导入更新”、版本选择和“卸载”操作。桌面端通过重启应用使版本切换生效，Android、iOS 或 iPadOS 端则在原地重载引擎生效。卸载前须先停用所选发行版并使变更生效，以释放其占用文件。外部配置的桌面端未打包模型提供只读查看视图。共享翻译条目链接至本地语言模型，且共享文件仅计入一次体积。

[资源与模型管理](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [分发与安装](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
