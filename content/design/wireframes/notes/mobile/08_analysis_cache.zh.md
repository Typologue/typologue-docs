# 文章缓存（竖屏）

对比各篇文章的缓存占用大小，并对单篇文章或全部缓存执行清理操作。

[SVG](../../mobile/08_analysis_cache.svg) · [另一布局说明](../widescreen/08_analysis_cache_wide.md) · [线稿图库](../../preview.html#cache)

## 进入与返回

- 从[存储管理](08b_storage_manager.md)通过 `管理文章缓存` 进入。

当下方操作返回调用方时，按原来源视图执行返回或取消，并保留其当前选中项与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 管理（指定文章） | [管理单篇缓存](08d_cache_article.md) |
| 精简缓存（全部） | [确认精简缓存](08e_cache_slim.md) |
| 清除解读（全部） | [确认清除解读](08f_cache_clear.md) |
| 返回 | [存储管理](08b_storage_manager.md) |

## 布局与已采纳约束

纵向堆叠两张文章缓存卡片，并将面向全部缓存的操作置于卡片下方。

显示每篇文章及其各组成部分的大小，包括分词与句界、派生解读与输入计划。严格区分已占用字节与可回收空间，并完整保留持久化记录。

[存储管理](../../../product/vision-and-prd.md#331-storage-management) · [存储计量](../../../architecture/storage-and-backup.md#7-storage-inventory-and-size-accounting)
