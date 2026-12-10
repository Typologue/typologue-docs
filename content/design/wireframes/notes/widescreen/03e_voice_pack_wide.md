# Manage Voice Pack (Widescreen)

Manage the installed 日语朗读语音 selected from the catalog or storage.

[SVG](../../widescreen/03e_voice_pack_wide.svg) · [Other layout notes](../mobile/03e_voice_pack.md) · [Gallery](../../preview.html#voice-pack)

## Entry and return

- From [离线资源](03_resource_manager_wide.md) via `管理（日语朗读语音）`.
- From [存储管理](08b_storage_manager_wide.md) via `查看日语朗读语音`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 导入更新 | [选择资源文件](03h_resource_file_picker_wide.md). Carry the pack identity into validation. |
| 卸载 | [确认卸载资源](03g_remove_resource_wide.md) |
| 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the catalog or storage list that opened this resource. |
| 试听 | Same screen. Play the local preview. |

## Layout and accepted constraints

Keep all release details in the resource workspace with matching actions.

Identify language and voice type, and show the app-owned installed size. Play the voice sample through the adjacent speaker.

In the Linux draft, the details list the release's recorded languages and provide verified sentence previews. The owning language pack handles updates and uninstallation.

For a managed neural voice, the same detail shows the language, runtime, installed size and the speaker for this exact voice. Import Update requires a matching language. Apply a changed selection by restarting the desktop app or reloading the mobile engine in place. Allow removal when the release is inactive. Desktop setup (`app/README.md`) · Mobile setup (`app/README.md`)

[Resource and model management](../../../product/vision-and-prd.md#33-offline-resource--model-manager-03_resource_managersvg--03_resource_manager_widesvg) · [Distribution and installation](../../../subsystems/local-analysis.md#32-distribution-and-on-demand-installation)
