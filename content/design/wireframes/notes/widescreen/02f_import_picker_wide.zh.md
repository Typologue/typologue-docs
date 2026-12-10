# 选择课文文件（宽屏）

展示本地课文导入时的系统文件选择器衔接界面。

[SVG](../../widescreen/02f_import_picker_wide.svg) · [其他布局说明](../mobile/02f_import_picker.md) · [图库](../../preview.html#import-picker)

## 进入与返回

- 从 [导入课文（文件）](02c_import_file_wide.md) 通过 `选择文件` 进入。

当下方操作返回调用方时，返回至来源界面，并保留其选中状态与滚动位置。

| 控件或事件 | 目标与行为 |
| --- | --- |
| 选择课文文件 / 取消 | [导入课文（文件）](02c_import_file_wide.md) |

## 布局与已确认约束

使用桌面端系统打开文件对话框。

线框图用于标明所需的衔接状态，实际运行应调用支持相应课文文件类型的宿主选择器。取消操作会保留当前选中项、滚动位置以及已选章节，并将键盘焦点返回至“选择文件”。

[发现与导入](../../../product/vision-and-prd.md#32-discover--import-articles-view-02_discover_articlessvg--02_discover_articles_widesvg) · [课文操作](../../../architecture/engine-protocol.md#2-article-lookup-and-resource-operations)
