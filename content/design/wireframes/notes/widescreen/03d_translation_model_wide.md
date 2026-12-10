# Manage Translation Model (Widescreen)

Manage the installed 日语译中文模型 selected from the catalog or storage.

[SVG](../../widescreen/03d_translation_model_wide.svg) · [Other layout notes](../mobile/03d_translation_model.md) · [Gallery](../../preview.html#translation-model)

## Entry and return

- From [离线资源](03_resource_manager_wide.md) via `管理（日语译中文模型）`.
- From [存储管理](08b_storage_manager_wide.md) via `查看日语译中文模型`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 导入更新 | [选择资源文件](03h_resource_file_picker_wide.md). Carry the translation model kind and the current direction into validation. |
| 卸载 | [确认卸载资源](03g_remove_resource_wide.md) |
| 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the catalog or storage list that opened this resource. |

## Layout and accepted constraints

Keep all release details in the resource workspace with matching actions.

Show the language direction and current installed bytes. Keep language availability independent of the learner’s reference priority.

The native Linux, macOS, Windows and translation-enabled mobile clients expose Import Update, version selection and Uninstall for an imported release. Apply a selection change by restarting the desktop app or reloading the Android, iOS or iPadOS engine in place. Stop using a selected release and apply the change to release its files before uninstalling. Externally configured unpacked desktop models have an inspection view. The shared translation entry links to the local language model and counts the shared files once.

[Resource and model management](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [Distribution and installation](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
