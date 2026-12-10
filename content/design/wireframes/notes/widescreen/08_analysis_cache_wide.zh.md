# 文章缓存（宽屏）

对比各篇文章的缓存占用大小，并对单篇文章或全部缓存执行清理操作。

[SVG](../../widescreen/08_analysis_cache_wide.svg) · [另一布局说明](../mobile/08_analysis_cache.md) · [界面图库](../../preview.html#cache)

## 进入与返回

- 从[存储管理](08b_storage_manager_wide.md)通过 `管理文章缓存` 进入。

当下方操作返回调用方时，回到来源页面并保留其选中状态与滚动位置。

| 控件或事件 | 去向与行为 |
| --- | --- |
| 管理（指定文章） | [管理单篇缓存](08d_cache_article_wide.md) |
| 精简缓存（全部） | [确认精简缓存](08e_cache_slim_wide.md) |
| 清除解读（全部） | [确认清除解读](08f_cache_clear_wide.md) |
| 返回 | [存储管理](08b_storage_manager_wide.md) |

## 布局与已采纳约束

将各篇文章卡片并排排列，并在下方放置全局缓存操作。

显示每篇文章及各组成部分的占用大小，包括分词与分句边界、衍生解读结果以及输入方案。将实际已占用字节数与可回收空间明确区分开来，并保留持久化的个人学习记录。

[存储管理](../../../product/vision-and-prd.md#331-storage-management) · [存储空间统计](../../../architecture/storage-and-backup.md#7-storage-inventory-and-size-accounting)
