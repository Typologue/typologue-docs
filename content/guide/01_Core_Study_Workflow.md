# Core Study Workflow

Using the Japanese café dialogue *お茶をください* and Natsume Soseki's novel *吾輩は猫である* as examples, this guide walks through choosing a text, previewing it, typing with inline support, switching into Focus Mode, and planning daily portions of a long book.

## Picking a Text in Practice or Discover

Launching Typologue opens `My Practice` by default:

- Continue studying at the top pins your most recent unfinished text and shows which sentence you stopped on; clicking `Resume practice` jumps straight back to your exact word and typed prefix.
- Studied articles lists completed lessons with their completion dates and a `Review` button to revisit the text, vocabulary, and grammar anytime.
- Available passages and Long works below list texts you have not started yet for your active learning language.

To browse difficulty tags, character counts, estimated reading times, opening lines, and summaries, open `Discover` from the navigation bar:

![Discover articles screen with search, source filters, import button, and article cards](../screenshots/web-discover-wide.png)

On widescreen layouts, clicking a card opens a side-by-side preview pane showing the summary, length, estimated reading time, and a direct `Start practice` or `Choose a study portion` button:

![Widescreen Discover preview panel in the Flutter client](../screenshots/flutter-discover-wide.png)

## Reading Before Typing: Article Overview

Selecting a short lesson opens `Article overview` first so you can take in the full dialogue or passage before typing:

- Click the speaker icon beside the passage to listen to the entire lesson offline (using native recordings or pre-synthesized audio when bundled).
- On the right, the summary outlines the passage in the target language and your configured reference languages, with its own speaker button and expandable cited source lines when model-generated.
- Click `Start practice` (pinned above the bottom navigation bar on portrait phones) when you are ready to begin typing.

![Article overview in widescreen layout](../screenshots/web-overview-tea-wide.png)

![Article overview in portrait layout](../screenshots/web-overview-tea-portrait.png)

## Standard Study Mode: Typing with Audio, Lookup, and Grammar

Standard Study Mode places a paper-like typing sheet beside your live reference panels (or folds the panels cleanly into tabs below the passage on phones):

![Standard Study Mode in widescreen with live lenient Japanese romaji hints](../screenshots/web-study-tea-lenient-wide.png)

![Standard Study Mode in portrait layout](../screenshots/web-study-tea-portrait.png)

### Everyday Controls

- Type right away with the large top sliding key strip: No need to click an input field first — simply start pressing keys. Directly above the passage, a large monospace sliding strip displays the focus sentence's real-time key sequence (up to `6` letters on portrait phones and `12` letters on widescreen desktops): accepted keys appear in dark ink, the next key to press is bold, accented, and underlined in the center, and letters nearing clipped left or right edges fade smoothly in opacity while the active word inside the passage highlights in soft lavender.
- Automatic punctuation skipping: `Auto-skip punctuation` is on by default so the cursor glides past periods (`。`), commas (`、`), and quotation marks automatically. Turn it off under `Settings -> General typing` if you prefer typing punctuation yourself.
- Instant word lookup and kanji components: Click any word in the active sentence to inspect its reading, offline dictionary definitions, and source citations in the `Words` panel. For Japanese words with kanji, the panel also shows `KanjiVG` component groups alongside `KANJIDIC2` stroke counts, *on* readings, *kun* readings, and meanings; click `View word` for the full detail page.
- Contextual audio: Click the speaker icon on the passage sheet (`Alt+S`) to hear the current sentence, or the speaker beside the headword (`Alt+W`) to hear that word alone.
- Nighttime dark theme: Switch to `Dark` under `Settings -> Appearance` for a low-glare charcoal sheet:

![Standard Study Mode in dark theme](../screenshots/web-study-tea-dark-wide.png)

## Lenient Japanese Romaji and System IME Support

In Japanese `Direct romaji input` mode, Typologue enables full IME-grade lenient romaji matching by default so you can type naturally without memorizing one rigid romanization table:

- Mix Hepburn, Kunrei-shiki, and Nihon-shiki freely: `ち` accepts `chi` or `ti`, `し` accepts `shi` or `si`, `つ` accepts `tsu` or `tu`, `ふ` accepts `fu` or `hu`, and `しゃ` accepts `sha`, `sya`, or `shya`.
- Sokuon (`っ`) and small-kana decomposition: `いらっしゃいませ` accepts `irasshaimase`, `irassyaimase`, or explicit small-kana spellings such as `iraltusyaimase` and `iraxtusyaimase`. As soon as you type `iraltusy`, the sliding focus strip above the passage switches smoothly to `iraltusyaimase`, centers on `a`, and gently fades boundary letters as the window advances.
- Smart `ん` handling: Before ordinary consonants (such as `すみません` or `せんぱい`), either single `n` or double `nn` works; before vowels, `y`-row kana, or at word end, type `nn` to mark the syllable break clearly.
- Strict mode or native OS IME: Turn off `Lenient matching` under `Settings -> Japanese` if you want to drill a single fixed spelling, or switch `Input method` to `Japanese input method editor (IME)` to compose kana and kanji through Mozc, macOS Japanese IME, or Windows MS-IME.

## Focus Mode: Single-Sheet Immersion

Click `Focus Mode` in the top right of Standard Study Mode (or press `F11`) to hide navigation rails, side panels, timers, and numeric `CPM` / accuracy counters, leaving a single quiet page and a thin numberless progress bar:

![Focus Mode in widescreen on Web](../screenshots/web-focus-tea-wide.png)

![Focus Mode in portrait on Web](../screenshots/web-focus-tea-portrait.png)

![Focus Mode in widescreen on Flutter](../screenshots/flutter-focus-tea-wide.png)

- Switching between Standard Study Mode and Focus Mode preserves every typed character and partial word prefix in place.
- Clicking any word opens a compact inline word lookup card right inside the reading sheet without leaving Focus Mode.
- Click `Exit Focus Mode` or press `Esc` at any time to bring your panels back.

## Reading Long Classics in Daily Portions

For full-length books such as *吾輩は猫である* (9,106 sentences) or *猫の事務所* (221 sentences), click `Choose a study portion` from `Practice` or `Discover` to open the portion planner:

![Long-work portion selector for Soseki's I Am a Cat with chapter navigation](../screenshots/web-portion-soseki-wide.png)

![Long-work portion selector in portrait layout](../screenshots/web-portion-soseki-portrait.png)

1. Choose your target size: Adjust `Target characters` (or words) at the top and click `Apply`. Enabling `Prefer slightly above the target` rounds up to the next natural sentence end; leaving it off rounds down.
2. Jump chapters or preview bilingually: Use the `Chapter` menu to jump across chapters, and toggle `Single language` / `Bilingual` to view aligned sentence translations for the visible scroll window before committing.
3. Drag or step the boundaries: Drag the `Start` and `End` handles — or use `Start - / +` and `End - / +` — to adjust by complete sentences while surrounding context remains visible in gray. The footer updates sentence count, character count, personal time estimate, and overall book coverage live.
4. Confirm and continue tomorrow: Click `Restore suggestion` anytime to revert to the recommended slice, or `Start studying` to lock in your portion. Once finished, opening the book next time automatically suggests the next unread portion.
