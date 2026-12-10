# Import Article — Article URL (Portrait)

Review an article URL and its learning language before extraction.

[SVG](../../mobile/02d_import_url.svg) · [Other layout notes](../widescreen/02d_import_url_wide.md) · [Gallery](../../preview.html#import-url)

## Entry and return

- From [发现与导入](02_discover_articles.md) via `输入文章网址`.
- From [导入课文（粘贴）](02b_import_text.md) via `文章网址`.
- From [导入课文（文件）](02c_import_file.md) via `文章网址`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 粘贴文本 | [导入课文（粘贴）](02b_import_text.md) |
| 本地文件 | [导入课文（文件）](02c_import_file.md) |
| 学习语言 | [选择学习语言](04e_learning_language.md) |
| 获取课文 | [摘要准备中](06b_article_overview_pending.md) |
| 取消 / 返回 | [发现与导入](02_discover_articles.md) |

## Layout and accepted constraints

Place the URL input above the language selection and submission controls.

Accept supported public article URLs through the agreed ingestion path. Preserve the form on a failed extraction and use the validated original passage as the study source.

Show an access message and the original publisher link when the publisher denies the request or asks readers to confirm its terms on its website. Use the ordinary retry message for transport failures.

After a failed extraction, focus Fetch Article for retry. Back or Cancel restores the Discover search field for a submitted address or the article's original action for a feed entry.

[Discover and import](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [Article operations](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
