# Source Filter (Widescreen)

Select an existing source filter or open source management.

[SVG](../../widescreen/02e_source_filter_wide.svg) · [Other layout notes](../mobile/02e_source_filter.md) · [Gallery](../../preview.html#source-filter)

## Entry and return

- From [发现与导入](02_discover_articles_wide.md) via `青空文庫`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 选择来源 / 取消 | [发现与导入](02_discover_articles_wide.md) |
| 管理资讯来源 | [资讯来源](04k_feed_manager_wide.md) |

## Layout and accepted constraints

Open a centered chooser with a checkmark on the current source. Choosing a row applies it and closes the chooser. Return focus to the trigger on selection or cancellation.

Scope filtering to discovery. Reuse selected source identity and keep search and learning-language state when the chooser closes.

Update the open chooser as choices for its language arrive from the local catalog. Returning from Manage Sources restores the chooser and its scroll position once. Dismissing the chooser or switching language takes precedence over a late catalog reply.

Custom imports brings together pasted text, local files, EPUB chapters and articles imported by URL. A removed URL copy stays available under this choice. Feed articles keep their original source choice.

Show the Wikipedia featured source for the selected learning language. Show KBS WORLD Radio's Korean entertainment feed in the Korean chooser. Refresh after choosing either source to update its headlines.

[Discover and import](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [Article operations](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
