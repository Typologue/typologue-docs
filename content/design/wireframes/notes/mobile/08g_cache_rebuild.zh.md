# 重新解析（竖屏）

展示对所选课文派生缓存的显式重建过程。

[SVG](../../mobile/08g_cache_rebuild.svg) · [另一布局说明](../widescreen/08g_cache_rebuild_wide.md) · [线稿图库](../../preview.html#cache-rebuild)

## 进入与返回

- 从[管理单篇缓存](08d_cache_article.md)通过 `重新解析` 进入。

当下方操作返回调用方时，按原来源视图执行返回或取消，并保留其当前选中项与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 完成 / 取消解析 | [管理单篇缓存](08d_cache_article.md) |
| 返回 | [管理单篇缓存](08d_cache_article.md) |

## 布局与已采纳约束

将解析进度与取消操作保持在同一工作区内可见。

仅在本地运行，并将计算范围限定在所选范围内。保留已有的个人数据，随校验完成逐步发布结果；取消时保留已就绪的成果。

若任务启动后进度请求失败，对该任务发起取消请求。取消失败时保留上次测得的进度与“取消”操作可用；通过“取消”离开时重试同一任务。

统计所有适用译文与上下文解读均已就绪的完整句数。任务结束时报告部分完成结果及未完成句数，并在全过程中保持所选范围可见。

[存储管理](../../../product/vision-and-prd.md#331-storage-management) · [存储计量](../../../architecture/storage-and-backup.md#7-storage-inventory-and-size-accounting)
