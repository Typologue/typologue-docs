# 管理朗读语音包（宽屏）

管理从目录或存储列表中选择的已安装日语朗读语音。

[SVG](../../widescreen/03e_voice_pack_wide.svg) · [其他布局说明](../mobile/03e_voice_pack.md) · [图库](../../preview.html#voice-pack)

## 进入与返回

- 从 [离线资源](03_resource_manager_wide.md) 通过 `管理（日语朗读语音）` 进入。
- 从 [存储管理](08b_storage_manager_wide.md) 通过 `查看日语朗读语音` 进入。

当下方操作返回调用方时，返回至来源界面，并保留其选中状态与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 导入更新 | [选择资源文件](03h_resource_file_picker_wide.md)，并将该语音包标识带入校验流程。 |
| 卸载 | [确认卸载资源](03g_remove_resource_wide.md) |
| 返回 | [来源界面](../../README.md#shared-navigation-and-overlays)。返回至打开此资源的目录或存储列表。 |
| 试听 | 留在本界面。播放本地语音示例。 |

## 布局与已确认约束

将所有发行版详情与对应操作保持在资源工作区内。

标明朗读语言与语音类型，并显示应用自有的已安装体积。通过相邻的扬声器按钮播放语音示例。

在 Linux 方案草案中，详情页会列出该发行版收录的语言并提供经过验证的句子试听。更新与卸载操作由所属的语言资料包统一处理。

对于托管神经语音，同一详情页会展示语言、运行时、已安装体积以及该语音对应的扬声器试听按钮。“导入更新”要求语言匹配。版本切换后，桌面端通过重启应用生效，移动端在原地重载引擎生效。当发行版处于未激活状态时允许卸载。桌面端设置（`app/README.md`） · 移动端设置（`app/README.md`）

[资源与模型管理](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [分发与安装](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
