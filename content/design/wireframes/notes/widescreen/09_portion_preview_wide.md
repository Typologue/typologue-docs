# Long-Work Portion Preview (Widescreen)

Preview and edit a long-work study range before beginning a new portion.

[SVG](../../widescreen/09_portion_preview_wide.svg) · [Other layout notes](../mobile/09_portion_preview.md) · [Gallery](../../preview.html#portion-preview)

## Entry and return

- From [双语选段](09b_portion_preview_bilingual_wide.md) via `单语`.
- From [课文概览](06_article_overview_wide.md) via `开始练习（长文新片段）`.
- From [摘要准备中](06b_article_overview_pending_wide.md) via `开始练习（长文新片段）`.
- From [长文片段完成](05f_portion_complete_wide.md) via `选择下一段`.

Use the originating view for Back or Cancel when an action below routes to the caller. Preserve its selection and scroll position.

| Control or event | Destination and behavior |
| --- | --- |
| 双语 | [双语选段](09b_portion_preview_bilingual_wide.md) |
| 设置参考语言 | [参考语言](04d_reference_languages_wide.md). Offer this when the work has no active reference language. Save or Back returns to the same draft and reading position. |
| 开始学习 | [常规精读](01_typing_practice_wide.md) |
| 恢复建议 | Same screen. Use the latest validated suggestion and keep already saved progress. |
| 返回 | [Originating screen](../../README.md#shared-navigation-and-overlays). Return to the originating overview or completed portion. |

The long-work entry in My Practice and the selected work's Discover preview can also open this editor. Back restores the list position, selected work, and Discover preview scroll. Use the Back control as the first keyboard focus in the editor and restore the originating entry after keyboard Back.

## Layout and accepted constraints

Starting a fresh range from the current bundled edition uses its reviewed reading plan. A resumed range keeps the reading plan pinned by its original work revision.

The draft displays the complete source works through overlapping text windows. Scrolling across a window edge keeps the currently visible source sentence in place and retains the exact selection. Dragging an inline marker snaps to a complete sentence, and holding it at the viewport edge continues scrolling. The endpoint buttons and arrow keys on a focused marker move by one sentence. Chapter jumps and explicit browse actions start at the first source sentence in the requested window and retain the current draft. Keep the activated control available for repeated keyboard navigation. At either end, focus the available browse direction.

Keep one generously sized source sheet and keyboard-operable handles.

Show the fully typed and traversed totals in the footer when they differ. Place any skipped, automatic, or undetermined status beneath its original source sentence.

When the work is fully traversed, open with an empty draft at the first remaining skipped sentence. The row's select action creates an editable one-sentence draft and retains the reading position. Confirming an already completed range opens a fresh run of that range.

Use the same header as the bilingual preview. Center the back arrow and its 48 by 48 logical pixel target vertically against the visible glyphs of `选择学习片段`.

Start from saved progress and recommend an end on the configured side of the target. Both handles snap to whole sentences and can include earlier reading. Prefer coherent paragraph endings. Use dark selected text and readable gray context. Time follows the selected length.

If saved progress changes before confirmation, keep the draft and scroll position. Show `学习进度已刷新，请重新确认选段。` beside the updated footer totals and keep the learner in the editor until they confirm again. After keyboard activation, return focus to the confirmation control.

[Practice and responsive layouts](../../../product/vision-and-prd.md#3-views-and-responsive-layout-specifications) · [Daily study and portion preview](../../../subsystems/segmented-study-and-pace.md#2-daily-amount-and-portion-boundaries)
