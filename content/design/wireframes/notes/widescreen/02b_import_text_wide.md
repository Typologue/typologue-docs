# Import Article — Paste Text (Widescreen)

Create a preview from pasted source text and an explicit learning language.

[SVG](../../widescreen/02b_import_text_wide.svg) · [Other layout notes](../mobile/02b_import_text.md) · [Gallery](../../preview.html#import-text)

## Entry and return

- From [发现与导入](02_discover_articles_wide.md) via `导入文本`.
- From [导入课文（文件）](02c_import_file_wide.md) via `粘贴文本`.
- From [导入课文（网址）](02d_import_url_wide.md) via `粘贴文本`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 本地文件 | [导入课文（文件）](02c_import_file_wide.md) |
| 文章网址 | [导入课文（网址）](02d_import_url_wide.md) |
| 学习语言 | [选择学习语言](04e_learning_language_wide.md) |
| 导入课文 | [摘要准备中](06b_article_overview_pending_wide.md) |
| 取消 / 返回 | [发现与导入](02_discover_articles_wide.md) |

## Layout and accepted constraints

Keep the text field wide enough to verify punctuation and line breaks.

Keep the typed text local and show errors in place. Preserve the input when changing the language picker. Use the original checked-in excerpt in this example.

Use an equal-width mode selector and Cancel and Import action row. Keyboard entry focuses Back. Returning to Discover restores the import action, search, source filter and scroll position.

[Discover and import](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [Article operations](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
