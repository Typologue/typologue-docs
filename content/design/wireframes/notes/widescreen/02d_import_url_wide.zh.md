# 导入课文（网址）（宽屏）

在提取正文前核对文章网址及其学习语言。

[SVG](../../widescreen/02d_import_url_wide.svg) · [其他布局说明](../mobile/02d_import_url.md) · [画廊预览](../../preview.html#import-url)

## 进入与返回

- 从 [发现与导入](02_discover_articles_wide.md) 通过 `输入文章网址` 进入。
- 从 [导入课文（粘贴）](02b_import_text_wide.md) 通过 `文章网址` 进入。
- 从 [导入课文（文件）](02c_import_file_wide.md) 通过 `文章网址` 进入。

当下方操作需要返回调用方时，应返回来源界面，并保留其当前选中状态与滚动位置。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 粘贴文本 | [导入课文（粘贴）](02b_import_text_wide.md) |
| 本地文件 | [导入课文（文件）](02c_import_file_wide.md) |
| 学习语言 | [选择学习语言](04e_learning_language_wide.md) |
| 获取课文 | [摘要准备中](06b_article_overview_pending_wide.md) |
| 取消 / 返回 | [发现与导入](02_discover_articles_wide.md) |

## 布局与已确认约束

使用宽幅网址输入框，并保持相同的取消与提交状态。

通过已约定的摄取路径接收受支持的公开文章网址。提取失败时保留表单内容，并将经校验的原文章作为学习来源。

当发布方拒绝请求或要求读者在其网站上确认条款时，显示访问限制说明及原始发布方链接；遇到传输故障时使用常规重试提示。

提取失败后，将焦点移至 `获取课文` 以便重试。点击 `返回` 或 `取消` 时，若来源为已提交的地址则恢复发现与导入界面的搜索框焦点，若来源为订阅源条目则恢复该文章的原始操作焦点。

[发现与导入](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [课文操作](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
