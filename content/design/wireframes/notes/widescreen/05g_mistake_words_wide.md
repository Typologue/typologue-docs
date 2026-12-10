# Mistake Words (Widescreen)

Retry a word from the learner's committed mistakes and inspect its original occurrences.

[SVG](../../widescreen/05g_mistake_words_wide.svg) · [Other layout notes](../mobile/05g_mistake_words.md) · [Gallery](../../preview.html#mistake-words)

## Entry and return

- From [我的练习](01e_practice_library_wide.md) via `错词练习`. Use observations in the selected learning language.
- From the `课文` tab of [课文回顾](05_completion_summary_wide.md) via `错词练习`. Use the reviewed passage revision.
- From [长文片段完成](05f_portion_complete_wide.md) via `错词练习`. Use the accepted range.

| Control or event | Destination and behavior |
| --- | --- |
| 返回 / Esc | Restore the originating Practice, review or completion view and its scroll position. Keyboard return restores focus to the original action. |
| Row in 出现课文 | [错词原句](05h_mistake_source_wide.md). Open the exact occurrence and keep the current question. |
| 检查 / Enter | Check the input against the source's saved input profile. Show the result here. |
| 显示可用输入 | Reveal the accepted input after an incorrect answer. Keep the current answer editable. |
| 下一个词 / 跳过此词 | Advance within this drill. The final word leads to the result on this screen. |

## Layout and accepted constraints

Keep the word, input and source list in one reading column beside the navigation rail. The illustrated Japanese item uses the observed `吾輩` from the opening of *I Am a Cat*, its reading `わがはい`, and the accepted direct input `wagahai`. Show the Japanese IME input label for a word captured under that profile.

On keyboard entry, focus Back and keep that focus while loading the first word.

Any completed current passage or portion can open a scoped drill. Mistakes from earlier attempts remain available after a clean redo. Show the empty message on this route when the entire scope has no mistakes. A finished drill shows the answered count and a restart action here. Checking, skipping and restarting use drill state. Practice checkpoints and recorded mistakes stay intact.

[Mistake drill protocol](../../../architecture/engine-protocol.md#22-draft-mistake-drill-binding) · Published sample source (`resources/language-packs/definitions/ja/corpus/README.md`)
