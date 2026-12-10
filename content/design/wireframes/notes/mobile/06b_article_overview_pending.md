# Summary Pending (Portrait)

Open an article before its overview is available.

[SVG](../../mobile/06b_article_overview_pending.svg) · [Other layout notes](../widescreen/06b_article_overview_pending_wide.md) · [Gallery](../../preview.html#pending)

## Entry and return

- From [发现与导入](02_discover_articles.md) via `打开未生成摘要的课文`.
- From [导入课文（粘贴）](02b_import_text.md) via `导入课文`.
- From [导入课文（文件）](02c_import_file.md) via `导入课文`.
- From [导入课文（网址）](02d_import_url.md) via `获取课文`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 摘要已就绪 | [课文概览](06_article_overview.md) |
| 开始练习 | [常规精读](01_typing_practice.md) |
| 开始练习（长文新片段） | [长文选段](09_portion_preview.md) |
| 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the originating list or session. |

## Layout and accepted constraints

When a language-pack summary exists, show it under its source label during local generation. Replace it with the generated summary when ready and append each completed translation. Keep `开始练习` usable throughout.

Reserve a compact pending area under the passage.

Keep the pinned Japanese reading layers visible according to the learner's kana and romaji settings while the summary is preparing. The illustration shows the kana layer.

Keep the full-width Start action above bottom navigation while the source and summary scroll. Results can grow in place, and the last reading line can scroll above Start. Limit long-work analysis to the accepted portion.

Once the summary is ready, show each pending translation at its position in the [课文概览](06_article_overview.md) reference order while keeping any ready translation visible.

[Practice and responsive layouts](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [Daily study and portion preview](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)
