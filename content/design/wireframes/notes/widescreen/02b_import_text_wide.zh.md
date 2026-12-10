# 导入课文（粘贴）（宽屏）

根据粘贴的原文文本及显式指定的学习语言创建课文预览。

[SVG](../../widescreen/02b_import_text_wide.svg) · [其他布局说明](../mobile/02b_import_text.md) · [画廊预览](../../preview.html#import-text)

## 进入与返回

- 从 [发现与导入](02_discover_articles_wide.md) 通过 `导入文本` 进入。
- 从 [导入课文（文件）](02c_import_file_wide.md) 通过 `粘贴文本` 进入。
- 从 [导入课文（网址）](02d_import_url_wide.md) 通过 `粘贴文本` 进入。

当下方操作需要返回调用方时，应返回来源界面，并保留其当前选中状态与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 本地文件 | [导入课文（文件）](02c_import_file_wide.md) |
| 文章网址 | [导入课文（网址）](02d_import_url_wide.md) |
| 学习语言 | [选择学习语言](04e_learning_language_wide.md) |
| 导入课文 | [摘要准备中](06b_article_overview_pending_wide.md) |
| 取消 / 返回 | [发现与导入](02_discover_articles_wide.md) |

## 布局与已确认约束

保持文本输入框足够宽敞，便于核对标点符号与换行位置。

将输入文本保留在本地，并在原地显示错误提示。切换学习语言选择器时保留已输入内容。本示例使用仓库内已校验的原始摘录。

使用等宽的模式切换栏以及 `取消` 与 `导入课文` 操作行。通过键盘进入时焦点位于 `返回`；返回发现与导入界面时恢复导入操作按钮、搜索词、来源筛选与滚动位置。

[发现与导入](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [课文操作](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
