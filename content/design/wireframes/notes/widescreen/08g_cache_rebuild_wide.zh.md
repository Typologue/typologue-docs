# 重新解析（宽屏）

展示对所选篇目衍生缓存的显式重建过程。

[SVG](../../widescreen/08g_cache_rebuild_wide.svg) · [另一布局说明](../mobile/08g_cache_rebuild.md) · [界面图库](../../preview.html#cache-rebuild)

## 进入与返回

- 从[管理单篇缓存](08d_cache_article_wide.md)通过 `重新解析` 进入。

当下方操作返回调用方时，回到来源页面并保留其选中状态与滚动位置。

| 控件或事件 | 去向与行为 |
| --- | --- |
| 完成 / 取消解析 | [管理单篇缓存](08d_cache_article_wide.md) |
| 返回 | [管理单篇缓存](08d_cache_article_wide.md) |

## 布局与已采纳约束

在单篇缓存工作区内展示解析进度。

全程在本地运行，并将计算开销限定在所选范围内。保留既有个人学习数据，并在每项经过校验的结果完成时即时发布。取消时保留已完成的结果。

若任务启动后进度查询失败，则请求取消该任务。取消失败时保留最近一次测得的进度，并保持“取消解析”操作可用；退出并点击“取消解析”会重试对同一任务的取消。

统计全部适用译文与上下文结果均已就绪的完整句子数量。当任务结束时，报告部分完成的结果及未完成句子数。全程保持所选范围可见。

[存储管理](../../../product/vision-and-prd.md#331-storage-management) · [存储空间统计](../../../architecture/storage-and-backup.md#7-storage-inventory-and-size-accounting)
