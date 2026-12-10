# Confirm Cache Slimming (Portrait)

Confirm slimming generated analysis for one article or the whole selected cache.

[SVG](../../mobile/08e_cache_slim.svg) · [Other layout notes](../widescreen/08e_cache_slim_wide.md) · [Gallery](../../preview.html#cache-slim)

## Entry and return

- From [文章缓存](08_analysis_cache.md) via `精简缓存（全部）`.
- From [管理单篇缓存](08d_cache_article.md) via `精简缓存`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 精简 / 取消 | [Originating screen](../../README.md). Return to the caller’s article or cache list and refresh sizes on success. |

## Layout and Interaction

Give the destructive action and Cancel separate touch targets.

Show the exact scope and estimated reclaimable bytes. Slimming retains compact element anchors and protects the source, progress, favorites and notes.

[Storage management](../../../study-and-interface.md) · [Storage accounting](../../../storage-and-backup.md)
