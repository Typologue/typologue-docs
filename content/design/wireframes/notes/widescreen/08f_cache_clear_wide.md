# Confirm Clear Analysis (Widescreen)

Confirm removal of disposable analysis for the selected scope.

[SVG](../../widescreen/08f_cache_clear_wide.svg) · [Other layout notes](../mobile/08f_cache_clear.md) · [Gallery](../../preview.html#cache-clear)

## Entry and return

- From [文章缓存](08_analysis_cache_wide.md) via `清除解读（全部）`.
- From [管理单篇缓存](08d_cache_article_wide.md) via `清除解读`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 清除 / 取消 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the selected cache view. Refresh sizes after a successful cleanup. |

## Layout and accepted constraints

Keep the affected scope visible in the confirmation dialog.

Show the estimated reclaimable space and retain readable source text, pinned dependencies, progress, favorites and notes. Only a new explicit request can rebuild cleared results.

[Storage management](../../../product/vision-and-prd.md#331-storage-management) · [Storage accounting](../../../architecture/storage-and-backup.md#7-storage-inventory-and-size-accounting)
