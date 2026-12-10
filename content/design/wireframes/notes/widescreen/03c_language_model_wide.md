# Manage Local Language Model (Widescreen)

Manage the installed 课文解读模型 selected from the catalog or storage.

[SVG](../../widescreen/03c_language_model_wide.svg) · [Other layout notes](../mobile/03c_language_model.md) · [Gallery](../../preview.html#language-model)

## Entry and return

- From [离线资源](03_resource_manager_wide.md) via `管理（课文解读模型）`.
- From [存储管理](08b_storage_manager_wide.md) via `查看课文解读模型`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 导入更新 | [选择资源文件](03h_resource_file_picker_wide.md). Filter the picker to compatible model companions. |
| 卸载 | [确认卸载资源](03g_remove_resource_wide.md) |
| 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the catalog or storage list that opened this resource. |

## Layout and accepted constraints

Keep all release details in the resource workspace with matching actions.

Describe the local model and the summary, vocabulary and grammar work it serves. Keep bytes distinct from model memory use.

The desktop build shows measured weights, runners, and support files for each imported companion. The detail provides import update, next-launch selection, restart, and uninstall controls for the release.

[Resource and model management](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [Distribution and installation](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
