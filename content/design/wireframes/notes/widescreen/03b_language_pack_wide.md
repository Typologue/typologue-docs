# Manage Language Pack (Widescreen)

Manage the installed 日语资料包 selected from the catalog or storage.

[SVG](../../widescreen/03b_language_pack_wide.svg) · [Other layout notes](../mobile/03b_language_pack.md) · [Gallery](../../preview.html#language-pack)

## Entry and return

- From [离线资源](03_resource_manager_wide.md) via `管理（日语资料包）`.
- From [存储管理](08b_storage_manager_wide.md) via `查看日语资料包`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 导入更新 | [选择资源文件](03h_resource_file_picker_wide.md). Carry the pack identity into validation. |
| 使用此版本 / 使用内置资料包 | Same screen. Verify the selected release and record it for the next launch. |
| 重启并使用资料包 | [My Practice](01e_practice_library_wide.md). Open the chosen release with the same study data. |
| 卸载 | [确认卸载资源](03g_remove_resource_wide.md) |
| 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the catalog or storage list that opened this resource. |

## Layout and accepted constraints

Keep all release details in the resource workspace with matching actions.

Show the installed language data and its size. Treat the pack as independently distributed material.

Populate Contents from this release's manifest. Show the current and next-launch states together when they both apply.

Show which release the current window uses and which release is selected for the next launch. The bundled pack remains available as a fallback. Uninstall applies to inactive imported releases.

[Resource and model management](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [Distribution and installation](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
