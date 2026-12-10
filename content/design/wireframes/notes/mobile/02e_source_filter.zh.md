# 筛选资讯来源（竖屏）

选择既有的来源筛选项，或打开资讯来源管理页面。

[SVG](../../mobile/02e_source_filter.svg) · [横屏布局说明](../widescreen/02e_source_filter_wide.md) · [预览画廊](../../preview.html#source-filter)

## 进入与返回

- 从 [发现与导入](02_discover_articles.md) 通过`青空文庫`进入。

当下列操作路由至调用方时，使用来源视图作为返回或取消目标，并保留其选中状态与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 选择来源 / 取消 | [发现与导入](02_discover_articles.md) |
| 管理资讯来源 | [资讯来源](04k_feed_manager.md) |

## 布局与已采纳约束

使用触控友好的选择器，在当前来源旁显示勾选标记，并提供独立的取消与管理按钮。选中某个来源后立即生效并关闭选择器。

将筛选范围限定于发现页。选择器关闭后复用所选来源标识，并保留搜索词与学习语言状态。

当本地目录返回对应语言的来源选项时，动态更新打开中的选择器。从“资讯来源”管理页返回时恢复该选择器及先前的滚动位置一次。关闭选择器或切换学习语言的操作优先于延迟到达的目录响应。

“自定义导入”归集了粘贴文本、本地文件、EPUB 章节以及通过网址导入的文章；已移除离线副本的网址文章仍保留在该分组下。资讯流文章则保留其原始来源分组。

为当前所选学习语言显示维基百科精选来源，并在韩语选择器中显示 KBS WORLD Radio 韩语娱乐资讯源。选中上述任一来源后自动刷新以更新头条列表。

[发现与导入](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [文章检索与资源操作](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
