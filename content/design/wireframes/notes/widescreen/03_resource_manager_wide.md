# Offline Resources (Widescreen)

Browse and manage local materials, models and voices, or import a file obtained outside the app.

[SVG](../../widescreen/03_resource_manager_wide.svg) · [Other layout notes](../mobile/03_resource_manager.md) · [Gallery](../../preview.html#resources)

## Entry and return

- From [设置（日语）](04_settings_wide.md) via `语言包与模型`.
- From [设置（英语）](04c_settings_english_wide.md) via `语言包与模型`.
- From [设置（韩语）](04r_settings_korean_wide.md) via `语言包与模型`.
- From [课文解读设置](04j_analysis_settings_wide.md) via `语言包与模型`.

This view belongs to the app’s [shared navigation](../../README.md#shared-navigation-and-overlays).

| Control or event | Destination and behavior |
| --- | --- |
| 返回（从设置或课文解读进入时） | Return to the originating settings screen and restore its learning language, scroll position and keyboard focus. |
| 管理（日语资料包） | [管理语言资料包](03b_language_pack_wide.md) |
| 管理（课文解读模型） | [管理本地语言模型](03c_language_model_wide.md) |
| 管理（日语译中文模型） | [管理翻译模型](03d_translation_model_wide.md) |
| 管理（日语朗读语音） | [管理朗读语音包](03e_voice_pack_wide.md) |
| 查看（系统朗读语音） | [系统朗读语音](03k_system_speech_wide.md), when the host has a playable voice. |
| 导入资源 / 导入（推荐资料包） | [选择资源文件](03h_resource_file_picker_wide.md) |
| 存储管理 / 查看存储明细 | [存储管理](08b_storage_manager_wide.md) |

## Layout and accepted constraints

Show the Korean starter recommendation from the bundled release catalog. Display its published archive length and use the scoped file picker. When the release is installed, show its measured occupied size on the installed card.

Group language packs separately from models and voices. Keep size and install status readable on each card.

Show the measured occupied size for installed entries and label published file sizes in the catalog. Open the host picker for local import, then show measured source bytes and the estimated installation size. Use independent distribution and reuse installed resources offline.

[Resource and model management](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [Distribution and installation](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
