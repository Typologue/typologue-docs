# 发现与导入（竖屏）

查找已保存来源的文章，或发起本地文本或网址导入。

[SVG](../../mobile/02_discover_articles.svg) · [横屏布局说明](../widescreen/02_discover_articles_wide.md) · [预览画廊](../../preview.html#discover)

## 进入与返回

- 从 [我的练习](01e_practice_library.md) 通过`发现课文`进入。
- 从 [导入课文（粘贴）](02b_import_text.md) 通过`取消 / 返回`进入。
- 从 [导入课文（文件）](02c_import_file.md) 通过`取消 / 返回`进入。
- 从 [导入课文（网址）](02d_import_url.md) 通过`取消 / 返回`进入。
- 从 [筛选资讯来源](02e_source_filter.md) 通过`选择来源 / 取消`进入。

此视图属于应用的 [共享导航](../../README.md#shared-navigation-and-overlays)。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 打开课文 / 开始练习（预览） | [课文概览](06_article_overview.md) |
| 打开未生成摘要的课文 | [摘要准备中](06b_article_overview_pending.md) |
| 导入文本 | [导入课文（粘贴）](02b_import_text.md) |
| 输入文章网址 | [导入课文（网址）](02d_import_url.md) |
| 日语 | [选择学习语言](04e_learning_language.md) |
| 青空文庫 | [筛选资讯来源](02e_source_filter.md) |
| 搜索课文 | 当前界面。就地更新课文列表。 |
| 管理离线副本 | [移除离线副本](02g_offline_copy.md)，用于管理已导入的公开课文。 |
| 下载离线副本 | [离线副本已移除](02h_removed_copy.md)。在原结果条目中恢复该公开课文。 |

## 布局与已采纳约束

采用单列结果卡片布局并展示其可用来源入口；选择卡片会打开对应课文自身的概览页。

确保精选课文节选可追溯至仓库内置来源。搜索停留在本页内执行。粘贴网址时，会按请求地址或跳转后的最终地址匹配已保存课文；提交已知地址会打开本地版本，或在正文已移除时聚焦至“下载离线副本”；提交未知地址则会打开网址导入表单。从概览页返回时保留已粘贴的网址。长篇作品需先经过选段预览才可开始学习。

当资讯源提供了预设难度与 UTC 发布日期时加以展示。对于已完成学习准备的课文，在作者旁显示可用句数。

已保存的资讯文章在其原始来源筛选下仅占一条结果，并从本地存储打开。当头条从资讯源轮换下架后，仍保留已保存的发布日期、难度与来源署名。

[发现与导入](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [文章检索与资源操作](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
