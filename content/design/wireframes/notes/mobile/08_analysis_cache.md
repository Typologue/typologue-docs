# Article Cache (Portrait)

Compare article sizes and choose cache actions for an article or the entire cache.

[SVG](../../mobile/08_analysis_cache.svg) · [Other layout notes](../widescreen/08_analysis_cache_wide.md) · [Gallery](../../preview.html#cache)

## Entry and return

- From [存储管理](08b_storage_manager.md) via `管理文章缓存`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 管理（指定文章） | [管理单篇缓存](08d_cache_article.md) |
| 精简缓存（全部） | [确认精简缓存](08e_cache_slim.md) |
| 清除解读（全部） | [确认清除解读](08f_cache_clear.md) |
| 返回 | [存储管理](08b_storage_manager.md) |

## Layout and accepted constraints

Stack the two article cards and place all-cache actions below them.

Show each article and component size, including tokenization and sentence boundaries, derived analysis and input plans. Keep occupied bytes distinct from reclaimable space. Preserve durable records.

[Storage management](../../../product/vision-and-prd.md#331-storage-management) · [Storage accounting](../../../architecture/storage-and-backup.md#7-storage-inventory-and-size-accounting)
