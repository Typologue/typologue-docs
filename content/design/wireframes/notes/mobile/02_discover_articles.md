# Discover and Import (Portrait)

Find saved-source articles or start a local text or URL import.

[SVG](../../mobile/02_discover_articles.svg) · [Other layout notes](../widescreen/02_discover_articles_wide.md) · [Gallery](../../preview.html#discover)

## Entry and return

- From [我的练习](01e_practice_library.md) via `发现课文`.
- From [导入课文（粘贴）](02b_import_text.md) via `取消 / 返回`.
- From [导入课文（文件）](02c_import_file.md) via `取消 / 返回`.
- From [导入课文（网址）](02d_import_url.md) via `取消 / 返回`.
- From [筛选资讯来源](02e_source_filter.md) via `选择来源 / 取消`.

This view belongs to the app’s [shared navigation](../../README.md#shared-navigation-and-overlays).

| Control or event | Destination and behavior |
| --- | --- |
| 打开课文 / 开始练习（预览） | [课文概览](06_article_overview.md) |
| 打开未生成摘要的课文 | [摘要准备中](06b_article_overview_pending.md) |
| 导入文本 | [导入课文（粘贴）](02b_import_text.md) |
| 输入文章网址 | [导入课文（网址）](02d_import_url.md) |
| 日语 | [选择学习语言](04e_learning_language.md) |
| 青空文庫 | [筛选资讯来源](02e_source_filter.md) |
| 搜索课文 | Same screen. Update the article list in place. |
| 管理离线副本 | [移除离线副本](02g_offline_copy.md) for an imported public article. |
| 下载离线副本 | [离线副本已移除](02h_removed_copy.md). Recover the public article in its original result. |

## Layout and accepted constraints

Use a single column of result cards with their available source openings. Selecting a card opens the article's own overview.

Keep curated article excerpts traceable to checked-in sources. Search stays in this page. A pasted URL finds a saved article by its requested or redirected address. Submitting it opens the local revision or focuses Download offline copy if the body was removed. An unfamiliar URL opens the import form. Keep the pasted value when returning from the overview. A long work requires a portion preview before starting.

Show the configured difficulty and UTC publication date when the feed provides them. For passages prepared for study, show the available sentence count beside the author.

A saved feed article occupies one result under its original source filter and opens from local storage. Retain the saved publication date, difficulty and source attribution when the headline rotates out of the feed.

[Discover and import](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [Article operations](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
