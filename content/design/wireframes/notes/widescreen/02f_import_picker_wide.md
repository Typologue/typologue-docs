# Choose Article File (Widescreen)

Show the system file-picker handoff for local article import.

[SVG](../../widescreen/02f_import_picker_wide.svg) · [Other layout notes](../mobile/02f_import_picker.md) · [Gallery](../../preview.html#import-picker)

## Entry and return

- From [导入课文（文件）](02c_import_file_wide.md) via `选择文件`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 选择课文文件 / 取消 | [导入课文（文件）](02c_import_file_wide.md) |

## Layout and accepted constraints

Use the desktop system open-file dialog.

The drawing identifies the required handoff state. Use the actual host picker with supported article file types. Cancel preserves the selection, scroll position and any chosen chapter, and returns keyboard focus to Choose File.

[Discover and import](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [Article operations](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
