# 导入课文（文件）（竖屏）

选择本地纯文本、Markdown 或符合条件的 EPUB 章节来源。

[SVG](../../mobile/02c_import_file.svg) · [横屏布局说明](../widescreen/02c_import_file_wide.md) · [预览画廊](../../preview.html#import-file)

## 进入与返回

- 从 [导入课文（粘贴）](02b_import_text.md) 通过`本地文件`进入。
- 从 [导入课文（网址）](02d_import_url.md) 通过`本地文件`进入。
- 从 [选择课文文件](02f_import_picker.md) 通过`选择课文文件 / 取消`进入。

当下列操作路由至调用方时，使用来源视图作为返回或取消目标，并保留其选中状态与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 粘贴文本 | [导入课文（粘贴）](02b_import_text.md) |
| 文章网址 | [导入课文（网址）](02d_import_url.md) |
| 学习语言 | [选择学习语言](04e_learning_language.md) |
| 选择文件 | [选择课文文件](02f_import_picker.md) |
| 导入课文 | [摘要准备中](06b_article_overview_pending.md) |
| 取消 / 返回 | [发现与导入](02_discover_articles.md) |

## 布局与已采纳约束

将文件选择器与语言选择器设为各自独立的触控目标。

符合条件的 EPUB 文件会在文件名下方增加章节选择器。选项按出版物的阅读顺序排列，并在归档包含目录标题时显示已发布的章节名称；对于缺少明确导航标题的章节，则使用本地文件名主干作为名称。

宿主环境提供本地文件句柄。打开概览页时保留标题与来源标识。遇到不支持或无法读取的内容时就地报错，而不丢弃表单草稿。

将语言选择器置于文件面板上方。当新替换的文件被拒绝时，保留先前的已选文件与章节。取消或拒绝选择时将键盘焦点返回至“选择文件”按钮；成功打开 EPUB 时将焦点移至章节选择器。

[发现与导入](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [文章检索与资源操作](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
