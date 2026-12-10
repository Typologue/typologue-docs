# Discover and Import (Widescreen)

Find saved-source articles or start a local text or URL import.

[SVG](../../widescreen/02_discover_articles_wide.svg) · [Other layout notes](../mobile/02_discover_articles.md) · [Gallery](../../preview.html#discover)

## Entry and return

- From [我的练习](01e_practice_library_wide.md) via `发现课文`.
- From [导入课文（粘贴）](02b_import_text_wide.md) via `取消 / 返回`.
- From [导入课文（文件）](02c_import_file_wide.md) via `取消 / 返回`.
- From [导入课文（网址）](02d_import_url_wide.md) via `取消 / 返回`.
- From [筛选资讯来源](02e_source_filter_wide.md) via `选择来源 / 取消`.

This view belongs to the app’s [shared navigation](../../README.md#shared-navigation-and-overlays).

| Control or event | Destination and behavior |
| --- | --- |
| 打开课文 / 开始练习（预览） | [课文概览](06_article_overview_wide.md) |
| 预览 | Same screen. Select a result and update the adjacent side panel. |
| 朗读摘要 | Same screen. Play the selected revision's editorial summary with its recording or an available local voice. |
| 打开未生成摘要的课文 | [摘要准备中](06b_article_overview_pending_wide.md) |
| 导入文本 | [导入课文（粘贴）](02b_import_text_wide.md) |
| 输入文章网址 | [导入课文（网址）](02d_import_url_wide.md) |
| 日语 | [选择学习语言](04e_learning_language_wide.md) |
| 青空文庫 | [筛选资讯来源](02e_source_filter_wide.md) |
| 搜索课文 | Same screen. Update the article list in place. |
| 管理离线副本 | [移除离线副本](02g_offline_copy_wide.md) for an imported public article. |
| 下载离线副本 | [离线副本已移除](02h_removed_copy_wide.md). Recover the public article in its original result. |

## Layout and accepted constraints

Use separate result cards with the available source opening. Fit up to three columns before a selection. Reflow the cards alongside the selected article preview and keep the result accessible. Selecting the same card closes its preview.

Read the opening, counts, and optional editorial summary for the exact local revision. A feed preview shows its existing publisher metadata until the learner opens the article. A work preview leads to portion planning.

Keep the localized speaker next to the summary title. Stop the recording and discard a pending reply when the selected preview changes, becomes hidden or closes. The preview and speaker leave the practice checkpoint unchanged.

When preview content arrives, keep keyboard focus on the control the learner is using. The opening action stays focused when a summary and its speaker appear above it. From the article overview, keyboard Back returns to that opening action.

Keep curated article excerpts traceable to checked-in sources. Search stays in this page. A pasted URL finds a saved article by its requested or redirected address. Submitting it opens the local revision or focuses Download offline copy if the body was removed. An unfamiliar URL opens the import form. Keep the pasted value when returning from the overview. A long work requires a portion preview before starting.

Show the configured difficulty and UTC publication date when the feed provides them. For passages prepared for study, show the available sentence count beside the author.

A saved feed article occupies one result under its original source filter. Its pane can show the saved opening, counts and typing estimate after the headline rotates out of the feed.

[Discover and import](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [Article operations](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
