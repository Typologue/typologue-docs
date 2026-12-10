# Confirm Resource Uninstall (Portrait)

Confirm uninstall of the exact installed release selected on a management screen.

[SVG](../../mobile/03g_remove_resource.svg) · [Other layout notes](../widescreen/03g_remove_resource_wide.md) · [Gallery](../../preview.html#resource-remove)

## Entry and return

- From [管理语言资料包](03b_language_pack.md) via `卸载`.
- From [管理本地语言模型](03c_language_model.md) via `卸载`.
- From [管理翻译模型](03d_translation_model.md) via `卸载`.
- From [管理朗读语音包](03e_voice_pack.md) via `卸载`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 取消 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the selected resource detail. |
| 卸载 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the catalog or storage after inventory refresh. |

## Layout and accepted constraints

Use a confirmation above the resource page with separate actions.

Show the selected resource and installed size. Preserve text, progress, favorites and notes. Explain any dependency that prevents immediate removal in the resource context.

Focus Cancel on entry and return focus to Uninstall after canceling. When uninstalling a recommended pack from the resource catalog, refresh the list and focus Import on the restored recommendation.

[Resource and model management](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [Distribution and installation](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
