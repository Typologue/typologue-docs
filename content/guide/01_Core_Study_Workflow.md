# 01. Core Study Workflow: Picking Lessons, Typing, Lenient Input, and Long-Work Portions

Using the built-in Japanese situational dialogue *お茶をください* and Natsume Sōseki's public-domain novel *吾輩は猫である* as examples, this chapter walks through the complete workflow from choosing a lesson to finishing an immersive study session.

## 1.1 Choosing a Lesson: Starting from "My Practice" or "Discover Articles"

When you launch Typologue, it opens to **My Practice** by default:

- **Continue studying** at the top automatically pins your last unfinished lesson and shows the exact sentence you stopped on. Click **Resume practice** to jump straight back to the exact word and keystroke where you left off.
- **Studied articles** in the middle records the completion date of each finished lesson. Click **Review** at any time to revisit the full text, words, and grammar.
- **Available passages** and **Long works** below list lessons you have not started yet for your current learning language.

If you want to browse richer metadata (difficulty level, character count, estimated time, opening preview, and summary), click **Discover** in the left navigation bar to open **Discover articles**:

![Discover articles screen showing search, language filters, import entry, and short-lesson/long-work cards](../screenshots/web-discover-wide.png)

In the Flutter widescreen or split-pane preview layout, clicking any article card expands a preview pane directly on the right, showing the summary, sentence count, estimated time, and one-click **Start practice** / **Choose a study portion** buttons:

![Split-pane preview panel on the right side of Discover articles](../screenshots/flutter-discover-wide.png)

## 1.2 Read Before You Type: Article Overview

Click any short lesson to open the **Article overview** screen. Here you can read through the full text structure, speaker turns, and reading annotations before typing:

- Click the speaker icon in the top-right corner of the passage to listen to the entire article offline (built-in lessons prioritize native recordings or pre-synthesized audio).
- On the right, **Course pack summary** outlines the main idea of the lesson in both the target language and your reference languages (such as Chinese or English), and can also be read aloud separately.
- When you are ready, click **Start practice** (on mobile portrait screens, this button stays pinned above the bottom navigation bar for easy access) to begin typing practice.

![Article overview screen in widescreen layout](../screenshots/web-overview-tea-wide.png)

![Article overview screen in portrait layout](../screenshots/web-overview-tea-portrait.png)

## 1.3 Standard Study Mode: Listening, Looking Up Words, and Checking Grammar as You Type

In Standard Study Mode, the workspace is divided into a top progress bar, a paper-style typing sheet on the left, and a study reference pane on the right (on mobile portrait screens, this automatically folds into an **Article summary** trigger at the top and **Words** / **Grammar** tabs below):

![Standard Study Mode in widescreen layout with live lenient Japanese romaji hints](../screenshots/web-study-tea-lenient-wide.png)

![Standard Study Mode in portrait layout](../screenshots/web-study-tea-portrait.png)

### Everyday Typing and Study Tips

- **Start typing immediately**: You do not need to click an input box first—just press keys on your keyboard to begin. The active word is highlighted in soft lavender with continuous key hints directly underneath; keys you have already typed darken, while the next expected key is underlined.
- **Punctuation handling**: **Auto-skip punctuation** is enabled by default, so after you finish typing a word, the cursor automatically glides past periods (`。`), commas (`、`), quotation marks, and other punctuation to preserve a smooth reading rhythm. If you prefer to type punctuation manually, turn this off under **Settings -> General typing**.
- **Click-to-lookup and kanji breakdown**: Click any word in the current sentence to immediately display its reading, offline dictionary definitions, and source links in the **Words** panel on the right. For Japanese words containing kanji, the panel also expands KanjiVG component decompositions alongside KANJIDIC2 stroke counts, *on* readings, and *kun* readings. Click **View word** to open the dedicated word detail screen.
- **On-demand audio**: Click the speaker icon in the top-right corner of the typing sheet to hear the entire current sentence, or click the speaker icon next to the word on the right to hear that word alone (both can also be triggered with keyboard shortcuts).
- **Switch to dark theme**: For nighttime reading, switch to the dark theme under **Settings -> Appearance**; the practice sheet automatically adapts to an eye-friendly, low-contrast charcoal background:

![Standard Study Mode in dark theme](../screenshots/web-study-tea-dark-wide.png)

## 1.4 Lenient Japanese Romaji Matching and System IME Switching

In Japanese **Direct romaji input** mode, Typologue enables the full lenient Japanese romaji matching rules bundled in the base language pack by default, letting you type smoothly according to your own habits without conforming to a single romanization system:

- **Freely mix Hepburn, Kunrei-shiki, and Nihon-shiki**: For example, `ち` accepts `chi` / `ti`, `し` accepts `shi` / `si`, `つ` accepts `tsu` / `tu`, `ふ` accepts `fu` / `hu`, and `しゃ` accepts `sha` / `sya` / `shya`.
- **Sokuon (small っ) and explicit small-kana sequences**: For example, `いらっしゃいませ` accepts `irasshaimase` or `irassyaimase`, as well as explicit small-kana sequences such as `iraltusyaimase` or `iraxtusyaimase`. As you type the prefix `iraltusy`, the live hint underneath dynamically adapts to `iraltusyaimase` and prompts you to press `a` next.
- **Smart disambiguation for moraic nasal `ん`**: Before ordinary consonants (such as `すみません` or `せんぱい`), both single `n` and double `nn` are accepted; before vowels, at the end of a word, or before `y`-row kana, type `nn` to mark the boundary clearly.
- **Strict mode and system IME**: If you want to practice one strict romanization style, turn off **Lenient matching** under **Settings -> Japanese options**. If you prefer using your operating system's native Japanese kana/kanji IME (such as Mozc, macOS Japanese IME, or Windows MS-IME), switch **Input method** in the same section to **Japanese input method editor (IME)**, and a dedicated composition bar will appear at the bottom.

## 1.5 Focus Mode: Distraction-Free Immersive Reading and Typing

Click the **Focus Mode** button in the top-right corner of Standard Study Mode to hide the sidebar navigation, the right-hand Words/Grammar panel, and the top CPM / accuracy / error counters, leaving only a clean passage sheet and a subtle progress line along the top:

![Focus Mode in widescreen layout on Web](../screenshots/web-focus-tea-wide.png)

![Focus Mode in portrait layout on Web](../screenshots/web-focus-tea-portrait.png)

![Focus Mode in widescreen layout on Flutter](../screenshots/flutter-focus-tea-wide.png)

In Focus Mode:

- All typing progress stays synchronized in real time with Standard Study Mode—switching between modes never loses a single typed character.
- If you encounter an unfamiliar word, you can still click it to open a lightweight temporary word-lookup overlay that closes cleanly without breaking your flow.
- Click **Exit Focus Mode** in the top-right corner or press `Esc` at any time to return to Standard Study Mode.

## 1.6 Long-Work Portion Study: Read Complete Classics at Your Own Pace

For full public-domain literary works running to hundreds or thousands of sentences (such as *吾輩は猫である* with 9,106 sentences or *猫の事務所* with 221 sentences), click **Choose a study portion** from **My Practice** or **Discover articles** to open the interactive portion planner:

![Long-work portion selector for Natsume Sōseki's 吾輩は猫である with chapter jumping](../screenshots/web-portion-soseki-wide.png)

![Long-work portion selector in portrait layout](../screenshots/web-portion-soseki-portrait.png)

How to use it:

1. **Set the session amount**: Adjust **Target characters** at the top and click **Apply** (or keep the daily study amount from Settings). When **Prefer slightly above the target** is turned on, Typologue rounds up to the next natural sentence boundary; when turned off, it rounds down.
2. **Chapter jumping and bilingual preview**: For multi-chapter works, use the **Chapter** dropdown to jump directly to a specific chapter. Click **Single language** / **Bilingual** in the top-right corner to view sentence-by-sentence translations inside the preview pane as needed, helping you decide whether the selected passage fits your session.
3. **Fine-tune the boundaries freely**: In the preview pane, the soft lavender highlight marks your selected portion while the gray text above and below shows surrounding context. You can drag the lavender **Start** / **End** handles directly, or click the `Start - / +` and `End - / +` buttons below to adjust by whole sentences. The status bar at the bottom updates the sentence count, character count, estimated time based on your personal typing pace, and cumulative progress across the entire work in real time.
4. **Start and continue smoothly**: Click **Restore suggestion** at any time to revert to the system-recommended boundaries. Once satisfied, click **Start studying** to begin practicing that portion. After you finish it, the next time you open the work, Typologue automatically recommends the next portion starting from the following sentence.
