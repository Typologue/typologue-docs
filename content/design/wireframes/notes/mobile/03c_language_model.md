# Manage Local Language Model (Portrait)

Manage the installed 课文解读模型 selected from the catalog or storage.

[SVG](../../mobile/03c_language_model.svg) · [Other layout notes](../widescreen/03c_language_model_wide.md) · [Gallery](../../preview.html#language-model)

## Entry and return

- From [离线资源](03_resource_manager.md) via `管理（课文解读模型）`.
- From [存储管理](08b_storage_manager.md) via `查看课文解读模型`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 导入更新 | [选择资源文件](03h_resource_file_picker.md). Filter the picker to compatible model companions. |
| 卸载 | [确认卸载资源](03g_remove_resource.md) |
| 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the catalog or storage list that opened this resource. |

## Layout and accepted constraints

Use a dedicated screen with separate Import Update and Uninstall actions.

Describe the local model and the summary, vocabulary and grammar work it serves. Keep bytes distinct from model memory use.

The desktop build shows measured weights, runners, and support files for each imported companion. Import an update from the model detail. Use the selection and restart controls to switch releases. Uninstall an inactive release from the same detail.

[Resource and model management](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [Distribution and installation](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
