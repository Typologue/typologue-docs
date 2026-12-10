# 管理朗读语音包（竖屏）

管理从资源目录或存储管理中选中的已安装日语朗读语音。

[SVG](../../mobile/03e_voice_pack.svg) · [另一布局说明](../widescreen/03e_voice_pack_wide.md) · [图库](../../preview.html#voice-pack)

## 进入与返回

- 从[离线资源](03_resource_manager.md)通过 `管理（日语朗读语音）` 进入。
- 从[存储管理](08b_storage_manager.md)通过 `查看日语朗读语音` 进入。

当下方操作需要返回调用方时，返回来源页面，并保留其当前选中项与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 导入更新 | [选择资源文件](03h_resource_file_picker.md)。将当前语音包标识传入校验流程。 |
| 卸载 | [确认卸载资源](03g_remove_resource.md) |
| 返回 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回打开此资源的资源目录或存储列表。 |
| 试听 | 停留于当前页面，播放本地语音示例。 |

## 布局与已确认约束

使用独立详情页，并将“导入更新”与“卸载”作为分离的操作入口。

标明所属语言与语音类型，并显示应用归属的已安装占用大小。点击旁边的扬声器按钮可播放语音示例。

在 Linux 方案草案中，每种可用语言都会试听来自该语音包版本的句子录音；如需更新或卸载，需打开其所属的语言资料包详情页。

对于托管的神经网络语音，同一详情页会显示语言、运行时、已安装大小以及该语音对应的朗读音色；“导入更新”要求导入包与当前语言一致。可通过重启桌面应用或就地重载移动端引擎使切换选择生效，并在该版本处于未启用状态时允许移除。桌面端配置（`app/README.md`） · 移动端配置（`app/README.md`）

[离线资源与模型管理](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [分发与按需安装](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
