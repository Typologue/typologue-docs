# Storage Management (Widescreen)

Inspect local data totals and open details for individual resources or article caches.

[SVG](../../widescreen/08b_storage_manager_wide.svg) · [Other layout notes](../mobile/08b_storage_manager.md) · [Gallery](../../preview.html#storage)

## Entry and return

- From [离线资源](03_resource_manager_wide.md) via `存储管理 / 查看存储明细`.
- From [设置（日语）](04_settings_wide.md) via `存储管理`.
- From [设置（英语）](04c_settings_english_wide.md) via `存储管理`.
- From [设置（韩语）](04r_settings_korean_wide.md) via `存储管理`.
- From [其他本地数据](08c_storage_other_wide.md) via `返回`.
- From [文章缓存](08_analysis_cache_wide.md) via `返回`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position. Return keyboard focus to the control that opened the detail. If a refresh removes that item, show its unavailable status and keep Back available.

| Control or event | Destination and behavior |
| --- | --- |
| 查看日语资料包 | [管理语言资料包](03b_language_pack_wide.md) |
| 查看课文解读模型 | [管理本地语言模型](03c_language_model_wide.md) |
| 查看日语译中文模型 | [管理翻译模型](03d_translation_model_wide.md) |
| 查看日语朗读语音 | [管理朗读语音包](03e_voice_pack_wide.md) |
| 查看系统朗读语音 | [系统朗读语音](03k_system_speech_wide.md), when the host has a playable voice. |
| 管理文章缓存 | [文章缓存](08_analysis_cache_wide.md) |
| 查看文章缓存行 | [管理单篇缓存](08d_cache_article_wide.md) |
| 查看其他本地数据 | [其他本地数据](08c_storage_other_wide.md) |
| 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the resource catalog or settings entry. |

## Layout and accepted constraints

Show resources and article caches in separate columns under the same overview.

Give every item a size in consistent decimal units. Use a proportional segmented bar, with names and amounts in the legend. Keep small categories readable and count shared bytes once.

[Storage management](../../../product/vision-and-prd.md#331-storage-management) · [Storage accounting](../../../architecture/storage-and-backup.md#7-storage-inventory-and-size-accounting)
