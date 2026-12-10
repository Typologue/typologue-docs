# 离线资源（宽屏）

浏览并管理本地资料、模型与语音，或导入从应用外部获取的文件。

[SVG](../../widescreen/03_resource_manager_wide.svg) · [其他布局说明](../mobile/03_resource_manager.md) · [图库](../../preview.html#resources)

## 进入与返回

- 从 [设置（日语）](04_settings_wide.md) 通过 `语言包与模型` 进入。
- 从 [设置（英语）](04c_settings_english_wide.md) 通过 `语言包与模型` 进入。
- 从 [设置（韩语）](04r_settings_korean_wide.md) 通过 `语言包与模型` 进入。
- 从 [课文解读设置](04j_analysis_settings_wide.md) 通过 `语言包与模型` 进入。

本界面属于应用的 [共享导航](../../README.md#shared-navigation-and-overlays)。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 返回（从设置或课文解读进入时） | 返回至来源设置界面，并恢复其学习语言、滚动位置与键盘焦点。 |
| 管理（日语资料包） | [管理语言资料包](03b_language_pack_wide.md) |
| 管理（课文解读模型） | [管理本地语言模型](03c_language_model_wide.md) |
| 管理（日语译中文模型） | [管理翻译模型](03d_translation_model_wide.md) |
| 管理（日语朗读语音） | [管理朗读语音包](03e_voice_pack_wide.md) |
| 查看（系统朗读语音） | 当宿主设备存在可播放语音时，打开 [系统朗读语音](03k_system_speech_wide.md)。 |
| 导入资源 / 导入（推荐资料包） | [选择资源文件](03h_resource_file_picker_wide.md) |
| 存储管理 / 查看存储明细 | [存储管理](08b_storage_manager_wide.md) |

## 布局与已确认约束

从随附的发行目录中展示韩语入门推荐资源，显示其已发布的归档文件大小，并使用限定范围的文件选择器。该发行版安装后，在已安装卡片上显示实测占用空间大小。

将语言资料包与模型及语音分组展示，并在每张卡片上保持体积与安装状态清晰可读。

为已安装条目显示实测占用体积，并在目录中标注已发布的文件体积。本地导入时打开宿主文件选择器，随后显示实测源文件字节数与预估安装体积。采用独立分发机制，并离线复用已安装的资源。

[资源与模型管理](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [分发与安装](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
