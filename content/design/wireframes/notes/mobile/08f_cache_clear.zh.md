# 确认清除解读（竖屏）

确认移除所选范围内可丢弃的解读结果。

[SVG](../../mobile/08f_cache_clear.svg) · [另一布局说明](../widescreen/08f_cache_clear_wide.md) · [线稿图库](../../preview.html#cache-clear)

## 进入与返回

- 从[文章缓存](08_analysis_cache.md)通过 `清除解读（全部）` 进入。
- 从[管理单篇缓存](08d_cache_article.md)通过 `清除解读` 进入。

当下方操作返回调用方时，按原来源视图执行返回或取消，并保留其当前选中项与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 清除 / 取消 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回所选缓存视图；在清理成功后刷新占用大小。 |

## 布局与已采纳约束

将清除确认页面与精简确认页面做出明确区分。

显示预估可回收空间，并保留可读原文、固定依赖项、学习进度、收藏与笔记。已清除的结果仅在发起新的显式请求后才会重建。

[存储管理](../../../product/vision-and-prd.md#331-storage-management) · [存储计量](../../../architecture/storage-and-backup.md#7-storage-inventory-and-size-accounting)
