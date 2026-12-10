# Confirm Cache Slimming (Widescreen)

Confirm slimming generated analysis for one article or the whole selected cache.

[SVG](../../widescreen/08e_cache_slim_wide.svg) · [Other layout notes](../mobile/08e_cache_slim.md) · [Gallery](../../preview.html#cache-slim)

## Entry and return

- From [文章缓存](08_analysis_cache_wide.md) via `精简缓存（全部）`.
- From [管理单篇缓存](08d_cache_article_wide.md) via `精简缓存`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 精简 / 取消 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the caller’s article or cache list and refresh sizes on success. |

## Layout and accepted constraints

Use the same scope and estimate in a centered dialog.

Show the exact scope and estimated reclaimable bytes. Slimming retains compact element anchors and protects the source, progress, favorites and notes.

[Storage management](../../../product/vision-and-prd.md#331-storage-management) · [Storage accounting](../../../architecture/storage-and-backup.md#7-storage-inventory-and-size-accounting)
