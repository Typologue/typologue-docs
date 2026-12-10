# 离线资源（竖屏）

浏览并管理本地资料、模型与朗读语音，或导入在应用外部获取的文件。

[SVG](../../mobile/03_resource_manager.svg) · [另一布局说明](../widescreen/03_resource_manager_wide.md) · [图库](../../preview.html#resources)

## 进入与返回

- 从[设置（日语）](04_settings.md)通过 `语言包与模型` 进入。
- 从[设置（英语）](04c_settings_english.md)通过 `语言包与模型` 进入。
- 从[设置（韩语）](04r_settings_korean.md)通过 `语言包与模型` 进入。
- 从[课文解读设置](04j_analysis_settings.md)通过 `语言包与模型` 进入。

本页面属于应用的[共享导航](../../README.md#shared-navigation-and-overlays)。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 返回（从设置或课文解读进入时） | 返回来源设置页面，并恢复其学习语言、滚动位置与键盘焦点。 |
| 管理（日语资料包） | [管理语言资料包](03b_language_pack.md) |
| 管理（课文解读模型） | [管理本地语言模型](03c_language_model.md) |
| 管理（日语译中文模型） | [管理翻译模型](03d_translation_model.md) |
| 管理（日语朗读语音） | [管理朗读语音包](03e_voice_pack.md) |
| 查看（系统朗读语音） | 当宿主系统具备可播放的语音时，进入[系统朗读语音](03k_system_speech.md)。 |
| 导入资源 / 导入（推荐资料包） | [选择资源文件](03h_resource_file_picker.md) |
| 存储管理 / 查看存储明细 | [存储管理](08b_storage_manager.md) |

## 布局与已确认约束

从随附的发布目录中展示韩语入门推荐资源，显示其已公布的归档文件大小，并调用限定范围的文件选择器。当该发布版本已安装时，在已安装卡片上显示实测占用大小。

将高度为 32 逻辑像素的“管理”按钮置于“已安装”标签下方，保留至少 8 逻辑像素的可见间距，并提供 44 逻辑像素的触控热区。

为已安装条目显示实测占用大小，并在目录中标明已公布的源文件大小。本地导入时先打开宿主文件选择器，随后在预览中分别显示实测源文件字节数与预估安装占用大小。采用独立分发方式，并在离线状态下复用已安装资源。

[离线资源与模型管理](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [分发与按需安装](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
