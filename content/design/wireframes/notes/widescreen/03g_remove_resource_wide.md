# Confirm Resource Uninstall (Widescreen)

Confirm uninstall of the exact installed release selected on a management screen.

[SVG](../../widescreen/03g_remove_resource_wide.svg) · [Other layout notes](../mobile/03g_remove_resource.md) · [Gallery](../../preview.html#resource-remove)

## Entry and return

- From [管理语言资料包](03b_language_pack_wide.md) via `卸载`.
- From [管理本地语言模型](03c_language_model_wide.md) via `卸载`.
- From [管理翻译模型](03d_translation_model_wide.md) via `卸载`.
- From [管理朗读语音包](03e_voice_pack_wide.md) via `卸载`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 取消 | [Originating screen](../../README.md). Return to the selected resource detail. |
| 卸载 | [Originating screen](../../README.md). Return to the catalog or storage after inventory refresh. |

## Layout and Interaction

Use a centered confirmation and restore focus on cancel.

Show the selected resource and installed size. Preserve text, progress, favorites and notes. Explain any dependency that prevents immediate removal in the resource context.

Focus Cancel on entry and return focus to Uninstall after canceling. When uninstalling a recommended pack from the resource catalog, refresh the list and focus Import on the restored recommendation.

[Resource and model management](../../../study-and-interface.md) · [Distribution and installation](../../../analysis-and-models.md)
