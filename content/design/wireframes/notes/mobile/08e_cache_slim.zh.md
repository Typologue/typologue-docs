# 确认精简缓存（竖屏）

确认对单篇文章或当前所选全部缓存执行生成解读精简操作。

[SVG](../../mobile/08e_cache_slim.svg) · [另一布局说明](../widescreen/08e_cache_slim_wide.md) · [线稿图库](../../preview.html#cache-slim)

## 进入与返回

- 从[文章缓存](08_analysis_cache.md)通过 `精简缓存（全部）` 进入。
- 从[管理单篇缓存](08d_cache_article.md)通过 `精简缓存` 进入。

当下方操作返回调用方时，按原来源视图执行返回或取消，并保留其当前选中项与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 精简 / 取消 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回调用方的单篇或全部缓存列表，并在精简成功后刷新占用大小。 |

## 布局与已采纳约束

为清理确认操作与“取消”提供独立的触控目标。

显示准确的作用范围与预估可回收字节数。精简操作会保留紧凑的要素锚点，并保护课文原文、学习进度、收藏与笔记。

[存储管理](../../../product/vision-and-prd.md#331-storage-management) · [存储计量](../../../architecture/storage-and-backup.md#7-storage-inventory-and-size-accounting)
