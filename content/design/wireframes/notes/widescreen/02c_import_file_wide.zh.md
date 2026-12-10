# 导入课文（文件）（宽屏）

选择本地纯文本、Markdown 或符合条件的 EPUB 章节来源。

[SVG](../../widescreen/02c_import_file_wide.svg) · [其他布局说明](../mobile/02c_import_file.md) · [画廊预览](../../preview.html#import-file)

## 进入与返回

- 从 [导入课文（粘贴）](02b_import_text_wide.md) 通过 `本地文件` 进入。
- 从 [导入课文（网址）](02d_import_url_wide.md) 通过 `本地文件` 进入。
- 从 [选择课文文件](02f_import_picker_wide.md) 通过 `选择课文文件 / 取消` 进入。

当下方操作需要返回调用方时，应返回来源界面，并保留其当前选中状态与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 粘贴文本 | [导入课文（粘贴）](02b_import_text_wide.md) |
| 文章网址 | [导入课文（网址）](02d_import_url_wide.md) |
| 学习语言 | [选择学习语言](04e_learning_language_wide.md) |
| 选择文件 | [选择课文文件](02f_import_picker_wide.md) |
| 导入课文 | [摘要准备中](06b_article_overview_pending_wide.md) |
| 取消 / 返回 | [发现与导入](02_discover_articles_wide.md) |

## 布局与已确认约束

在导入面板中展示支持的输入格式及已选文件信息。

选择符合条件的 EPUB 文件时，在文件名下方增加章节选择器。选项按出版物的阅读顺序排列，当压缩包内明确标示章节名称时显示已发布的章节名；若某章节缺少明确的导航标题，则使用本地文件名主干。

由宿主环境提供本地文件句柄。打开课文概览时保留标题与来源标识；遇到不支持或无法读取的内容时在原地报错，而不清空当前表单。

将语言选择器置于文件面板上方。若替换文件被拒绝，则保留此前的文件与章节选择；取消或被拒绝时将键盘焦点返回至 `选择文件`，打开 EPUB 后则将焦点移至章节选择器。

[发现与导入](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [课文操作](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
