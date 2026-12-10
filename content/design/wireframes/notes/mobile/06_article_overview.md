# Article Overview (Portrait)

Show verified source text and a cached one-sentence summary before entering practice.

[SVG](../../mobile/06_article_overview.svg) · [Other layout notes](../widescreen/06_article_overview_wide.md) · [Gallery](../../preview.html#overview)

## Entry and return

- From [常规精读](01_typing_practice.md) via `查看课文摘要`.
- From [语法准备中](01d_typing_grammar_pending.md) via `查看摘要`.
- From [当前句子](01f_study_sentence.md) via `查看摘要`.
- From [当前单词](01g_study_word.md) via `查看摘要`.
- From [摘要准备中](06b_article_overview_pending.md) via `摘要已就绪`.
- From [发现与导入](02_discover_articles.md) via `打开课文 / 开始练习（预览）`.
- From [课文原句](05e_passage_occurrence.md) via `打开课文概览`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

Keyboard entry from My Practice or the Discover article card focuses Back. Keyboard Back restores the originating article row or card. If the overview was opened from the widescreen Discover panel, restore focus to the equivalent portrait card.

From [课文回顾](05_completion_summary.md), `下一课` opens the course successor in this layout. Back restores the review position and the keyboard entry control. Start opens the successor's own practice checkpoint.

An overview opened from an original sentence reads the exact source revision. Back restores the original sentence's scroll position and `打开课文概览` focus. The passage, summary and playback controls remain available in this reading view.

| Control or event | Destination and behavior |
| --- | --- |
| 开始练习 | [常规精读](01_typing_practice.md). Use this for a short piece or resume an accepted range. |
| 开始练习（长文新片段） | [长文选段](09_portion_preview.md) |
| 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to discovery, the original sentence or the active practice session. |
| 朗读 | Same screen. Play the adjacent passage or summary. |
| 重试英语译文 | Same screen. Retry the English translation of the displayed validated summary. |
| 原文依据 | Expand or collapse the cited original sentences inside the summary card. |

## Layout and accepted constraints

The passage speaker uses `Read this portion aloud` for an accepted long-work range.

Stack the original excerpt and summary in a scrolling column. Keep the full-width Start action above bottom navigation and allow the last reading line to scroll above it.

Readings and titles come from the saved source. Summaries follow reference priority. For short pieces, Start creates or reactivates the practice run after the learner has read the overview. Long works enter the portion editor. An unfinished portion resumes from its exact checkpoint.

The illustration shows the kana layer. Render the pinned Japanese word readings with the learner's kana and romaji settings, including when this overview opens from an original sentence or from Next Lesson.

Show the source control when the generated summary has valid citations. Open the cited sentences in the order supplied by the summary and read them from the displayed article revision or accepted range. Keep the disclosure open through translation updates and viewport changes. The illustration shows the expanded state.

For a speaker-labeled dialogue, place the speaker's name above the first sentence of each turn. The passage speaker plays the original conversation recording when the pack includes it.

Keep the validated Japanese summary and ready Chinese translation visible when the English translation fails. Place the retry action in the English row. Replace it with that language's pending status during the retry and with its translation when ready. Offer a language-specific preparation action when generation of a missing translation requires an explicit request. A keyboard retry or preparation keeps focus on that language's pending row and eventual result or retry action. If the learner moves focus during preparation, leave it at their chosen control. Keep the Start action available. [Summary translation requirements](../../../subsystems/local-analysis.md#2-workloads-and-model-boundaries)

In the Linux draft, an available passage recording plays first. Otherwise play the sentences of the selected article or accepted portion in order when all spoken sentences have local audio. The summary speaker reads the displayed original-language summary. Leaving the overview stops its playback.

[Practice and responsive layouts](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [Daily study and portion preview](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)
