# Import Article — Local File (Widescreen)

Select a local text, Markdown or eligible EPUB chapter source.

[SVG](../../widescreen/02c_import_file_wide.svg) · [Other layout notes](../mobile/02c_import_file.md) · [Gallery](../../preview.html#import-file)

## Entry and return

- From [导入课文（粘贴）](02b_import_text_wide.md) via `本地文件`.
- From [导入课文（网址）](02d_import_url_wide.md) via `本地文件`.
- From [选择课文文件](02f_import_picker_wide.md) via `选择课文文件 / 取消`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 粘贴文本 | [导入课文（粘贴）](02b_import_text_wide.md) |
| 文章网址 | [导入课文（网址）](02d_import_url_wide.md) |
| 学习语言 | [选择学习语言](04e_learning_language_wide.md) |
| 选择文件 | [选择课文文件](02f_import_picker_wide.md) |
| 导入课文 | [摘要准备中](06b_article_overview_pending_wide.md) |
| 取消 / 返回 | [发现与导入](02_discover_articles_wide.md) |

## Layout and accepted constraints

Show supported inputs and selected file information in the import panel.

An eligible EPUB adds a chapter selector below the filename. Choices follow the publication's reading order and show published chapter names when the archive identifies them. Use the local filename stem for a chapter without a clear navigation title.

The host supplies a local file handle. Keep title and source identity when opening the overview. Report unsupported or unreadable content without discarding the form.

Place the language selector above the file panel. A rejected replacement keeps the previous file and chapter. Return keyboard focus to Choose File on cancellation or rejection and to the chapter selector when an EPUB opens.

[Discover and import](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [Article operations](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
