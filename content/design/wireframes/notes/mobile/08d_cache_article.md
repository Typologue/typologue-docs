# Manage Article Cache (Portrait)

Inspect and manage the selected article’s derived data.

[SVG](../../mobile/08d_cache_article.svg) · [Other layout notes](../widescreen/08d_cache_article_wide.md) · [Gallery](../../preview.html#cache-article)

## Entry and return

- From [存储管理](08b_storage_manager.md) via `查看文章缓存行`.
- From [文章缓存](08_analysis_cache.md) via `管理（指定文章）`.
- From [重新解析](08g_cache_rebuild.md) via `完成 / 取消解析, 返回`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 精简缓存 | [确认精简缓存](08e_cache_slim.md) |
| 清除解读 | [确认清除解读](08f_cache_clear.md) |
| 重新解析 | [重新解析](08g_cache_rebuild.md) |
| 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the article-cache list or storage overview. |

## Layout and accepted constraints

Stack size, record groups and the scoped actions.

Keep parsing, generated results and input-plan amounts separate. Protect references held by checkpoints and personal study records. Rebuild only the chosen range.

[Storage management](../../../product/vision-and-prd.md#331-storage-management) · [Storage accounting](../../../architecture/storage-and-backup.md#7-storage-inventory-and-size-accounting)
