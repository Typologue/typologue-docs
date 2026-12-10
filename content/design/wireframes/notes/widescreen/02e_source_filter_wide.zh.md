# 筛选资讯来源（宽屏）

选择现有的来源筛选条件或打开资讯来源管理。

[SVG](../../widescreen/02e_source_filter_wide.svg) · [其他布局说明](../mobile/02e_source_filter.md) · [画廊预览](../../preview.html#source-filter)

## 进入与返回

- 从 [发现与导入](02_discover_articles_wide.md) 通过 `青空文庫` 进入。

当下方操作需要返回调用方时，应返回来源界面，并保留其当前选中状态与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 选择来源 / 取消 | [发现与导入](02_discover_articles_wide.md) |
| 管理资讯来源 | [资讯来源](04k_feed_manager_wide.md) |

## 布局与已确认约束

打开居中的选择器，并在当前来源行显示勾选标记。选择某一行后立即应用筛选并关闭选择器。无论完成选择还是取消，均将焦点返回至触发控件。

将筛选作用域限定在发现与导入页。选择器关闭时复用所选来源标识，并保留搜索词与学习语言状态。

当来自本地目录的对应语言可选项到达时，同步更新已打开的选择器。从 `管理资讯来源` 返回时恢复一次选择器及其滚动位置；关闭选择器或切换学习语言的操作优先于延迟到达的目录响应。

“自定义导入”汇总展示粘贴文本、本地文件、EPUB 章节以及通过网址导入的文章；已移除离线副本的网址导入文章仍在该选项下保持可见。订阅源文章则保留其原始来源选项。

为当前所选学习语言展示维基百科精选来源，并在韩语选择器中展示 KBS WORLD Radio 韩语娱乐订阅源。选择任一来源后刷新以更新其头条列表。

[发现与导入](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [课文操作](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
