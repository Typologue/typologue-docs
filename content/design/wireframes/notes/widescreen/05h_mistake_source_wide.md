# Mistake Source (Widescreen)

Inspect the exact source occurrence for the word in the current drill.

[SVG](../../widescreen/05h_mistake_source_wide.svg) · [Other layout notes](../mobile/05h_mistake_source.md) · [Gallery](../../preview.html#mistake-source)

## Entry and return

- From [错词练习](05g_mistake_words_wide.md) via an `出现课文` row. Both language-wide and passage drills use this dialog.

| Control or event | Destination and behavior |
| --- | --- |
| 返回 / Esc | Dismiss the dialog, restore focus to the originating row and retain the current answer, input hint, feedback and progress. |

## Layout and accepted constraints

Center the dialog over the drill workspace. Place the source title in its header and Back in its footer. Focus Back on keyboard entry and preserve focus when the source finishes loading. Highlight the anchored sentence and display nearby sentences from the same revision in source order. Include available neighbors outside the accepted study portion. Scroll the source body to bring the highlight into view. Show `原句不可用。` beside the retained excerpt when the occurrence cannot be resolved.

The illustrated highlighted sentence is `吾輩は猫である。`. The next line is `名前はまだ無い。`, from the same opening passage.

[Mistake drill protocol](../../../architecture/engine-protocol.md#22-draft-mistake-drill-binding) · Published sample source (`resources/language-packs/definitions/ja/corpus/README.md`)
