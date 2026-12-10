# Rebuild Analysis (Widescreen)

Show the explicit rebuild of the selected passage’s derived cache.

[SVG](../../widescreen/08g_cache_rebuild_wide.svg) · [Other layout notes](../mobile/08g_cache_rebuild.md) · [Gallery](../../preview.html#cache-rebuild)

## Entry and return

- From [管理单篇缓存](08d_cache_article_wide.md) via `重新解析`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 完成 / 取消解析 | [管理单篇缓存](08d_cache_article_wide.md) |
| 返回 | [管理单篇缓存](08d_cache_article_wide.md) |

## Layout and accepted constraints

Show progress in the article-cache workspace.

Run locally and keep effort scoped to the selected range. Keep existing personal data and publish validated results as they finish. Preserve ready work on cancel.

If a progress request fails after a task starts, request cancellation for that task. A failed cancellation leaves its last measured progress and Cancel action available. Leaving with Cancel retries the same task.

Count fully prepared sentences with all applicable translations and contextual results ready. Report partial results and the number of incomplete sentences when work settles. Keep the chosen range visible throughout.

[Storage management](../../../product/vision-and-prd.md#331-storage-management) · [Storage accounting](../../../architecture/storage-and-backup.md#7-storage-inventory-and-size-accounting)
