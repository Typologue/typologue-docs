# Import Article — Local File (Portrait)

Select a local text, Markdown or eligible EPUB chapter source.

[SVG](../../mobile/02c_import_file.svg) · [Other layout notes](../widescreen/02c_import_file_wide.md) · [Gallery](../../preview.html#import-file)

## Entry and return

- From [导入课文（粘贴）](02b_import_text.md) via `本地文件`.
- From [导入课文（网址）](02d_import_url.md) via `本地文件`.
- From [选择课文文件](02f_import_picker.md) via `选择课文文件 / 取消`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 粘贴文本 | [导入课文（粘贴）](02b_import_text.md) |
| 文章网址 | [导入课文（网址）](02d_import_url.md) |
| 学习语言 | [选择学习语言](04e_learning_language.md) |
| 选择文件 | [选择课文文件](02f_import_picker.md) |
| 导入课文 | [摘要准备中](06b_article_overview_pending.md) |
| 取消 / 返回 | [发现与导入](02_discover_articles.md) |

## Layout and accepted constraints

Keep the file picker and language chooser as separate touch targets.

An eligible EPUB adds a chapter selector below the filename. Choices follow the publication's reading order and show published chapter names when the archive identifies them. Use the local filename stem for a chapter without a clear navigation title.

The host supplies a local file handle. Keep title and source identity when opening the overview. Report unsupported or unreadable content without discarding the form.

Place the language selector above the file panel. A rejected replacement keeps the previous file and chapter. Return keyboard focus to Choose File on cancellation or rejection and to the chapter selector when an EPUB opens.

[Discover and import](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [Article operations](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
