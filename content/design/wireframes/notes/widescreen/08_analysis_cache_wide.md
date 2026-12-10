# Article Cache (Widescreen)

Compare article sizes and choose cache actions for an article or the entire cache.

[SVG](../../widescreen/08_analysis_cache_wide.svg) · [Other layout notes](../mobile/08_analysis_cache.md) · [Gallery](../../preview.html#cache)

## Entry and return

- From [存储管理](08b_storage_manager_wide.md) via `管理文章缓存`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 管理（指定文章） | [管理单篇缓存](08d_cache_article_wide.md) |
| 精简缓存（全部） | [确认精简缓存](08e_cache_slim_wide.md) |
| 清除解读（全部） | [确认清除解读](08f_cache_clear_wide.md) |
| 返回 | [存储管理](08b_storage_manager_wide.md) |

## Layout and accepted constraints

Place article cards side by side with library-wide actions below.

Show each article and component size, including tokenization and sentence boundaries, derived analysis and input plans. Keep occupied bytes distinct from reclaimable space. Preserve durable records.

[Storage management](../../../product/vision-and-prd.md#331-storage-management) · [Storage accounting](../../../architecture/storage-and-backup.md#7-storage-inventory-and-size-accounting)
