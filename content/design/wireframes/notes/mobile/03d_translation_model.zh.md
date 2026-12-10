# 管理翻译模型（竖屏）

管理从资源目录或存储管理中选中的已安装日语译中文模型。

[SVG](../../mobile/03d_translation_model.svg) · [另一布局说明](../widescreen/03d_translation_model_wide.md) · [图库](../../preview.html#translation-model)

## 进入与返回

- 从[离线资源](03_resource_manager.md)通过 `管理（日语译中文模型）` 进入。
- 从[存储管理](08b_storage_manager.md)通过 `查看日语译中文模型` 进入。

当下方操作需要返回调用方时，返回来源页面，并保留其当前选中项与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 导入更新 | [选择资源文件](03h_resource_file_picker.md)。将翻译模型类型与当前翻译方向传入校验流程。 |
| 卸载 | [确认卸载资源](03g_remove_resource.md) |
| 返回 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回打开此资源的资源目录或存储列表。 |

## 布局与已确认约束

使用独立详情页，并将“导入更新”与“卸载”作为分离的操作入口。

显示翻译语言方向与当前已安装字节数。语言模型的可用性应独立于学习者的参考语言优先级设置。

原生 Linux、macOS、Windows 以及支持翻译的移动端客户端均会为已导入版本提供“导入更新”、版本选择与“卸载”操作。可通过重启桌面应用或就地重载 Android、iOS、iPadOS 引擎使版本切换生效；卸载前需先停止使用所选版本并应用更改以释放相关文件。对于外部配置的解包桌面端模型，提供只读检查视图；共享的翻译条目会链接至本地语言模型，且共享文件大小仅计算一次。

[离线资源与模型管理](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [分发与按需安装](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
