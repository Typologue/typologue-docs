# Web and Flutter Frontends and Typography

Typologue maintains two complete frontends — Web (`TypeScript` + `Vite`) and Flutter (`Dart` + `CanvasKit` / `Skia`) — on top of the same Rust engine and English / Simplified Chinese UI catalogs (`app/shared/i18n/`). This chapter covers how the two frontends stay aligned, how both eliminate CJK ruby and punctuation layout glitches, and how keyboard focus and visual regressions are verified.

## Comparing the Two Frontends

| Aspect | Web Frontend (`app/web/`) | Flutter Frontend (`app/flutter/`) |
| --- | --- | --- |
| Rendering stack | Native HTML5 DOM + framework-free templates + CSS Grid / Flexbox (14,130 lines) | Dart widget tree + CanvasKit / Skia rasterization (27,976 lines) |
| Instant typing preview | Loads `app/web/public/typologue-input-preview.js` directly | Mirrors the isomorphic state machine in `app/flutter/lib/input_preview.dart` with shared unit tests |
| Keyboard and IME handling | `typologue-study-keyboard.js` coordinates direct keystrokes with hidden/explicit IME fields | `FocusNode` tree + conditional `TextField` switching between hardware keys and touch/IME composition |
| Caret animation | Web Animations API (`movePassageCaret`, $90\text{ ms}$ `ease-out`, honoring reduced motion) | Custom `PassageCaret` overlay with smooth within-line interpolation |
| Packaging trade-off | Smallest installer footprint and native OS font rendering | Bundles CanvasKit and `Noto Sans CJK` for pixel-identical layout across every OS and WebView version |

Both frontends share the same responsive breakpoint: widescreen windows ($\ge 768\text{ px}$) show a left navigation rail beside multi-column cards or side-by-side reference panes, while portrait screens ($< 768\text{ px}$) switch to a five-tab bottom bar and pin primary actions (such as `Start practice` in Article Overview) above the bar.

## CJK Ruby and Punctuation Layout Algorithms

Foreign-language typing views commonly suffer from four layout bugs: orphaned periods (`。`) wrapping onto the start of a new line, romaji floating awkwardly high above kana-only words, huge vertical gaps between dialogue speaker labels and passage lines, and vertical line jitter when dynamic romaji hints change length. Both Web and Flutter solve all four deterministically:

### 1. Non-Breaking Trailing Punctuation Clusters

- Web (`app/web/src/reading.ts`): `isTrailingPunctuation` matches CJK and Latin closing punctuation (`。、！？．，：；」』）】〉》〕・…”’.,!?;:)]`), and `groupTrailingPunctuation` wraps each word and its trailing punctuation inside an indivisible `<span class="reading-cluster">` (`display: inline-flex; flex-wrap: nowrap; align-items: flex-end`).
- Flutter (`app/flutter/lib/reading.dart`): `groupTrailingPunctuationWidgets` binds the final fragment of a word with its trailing punctuation inside a non-wrapping `Row(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.end)`.
- Effect: Line wraps always fall between words — `ください。` moves to the next line together and never leaves an orphaned period at the start of a line.

### 2. Collapsed Empty Ruby Tracks and Zero Baseline Drift

- Collapsing unused annotation rows: Web `.reading-core` uses a `15px 16px auto` grid (romaji / kana / base text) and switches to `.no-kana` (`15px 0px auto`) or `.no-romaji` (`0px 16px auto`) when a layer is empty; Flutter's `ReadingWord` allocates a $16\text{ px}$ slot only when non-empty. Romaji above kana-only words (`いらっしゃいませ`, `ください`) sits snug against the kana instead of hovering $16\text{ px}$ in mid-air.
- Fixing CSS `inline-grid` baseline struts: Because CSS aligns an `inline-grid`'s baseline to its first row (`.reading-romaji`), wrapping it in `inline-block` let inherited `line-height` push words down by $27\text{--}50\text{ px}$ below speaker labels (`店員` / `客`). Switching `.reading-group` to `display: inline-flex; align-items: flex-end` eliminated the strut, keeping the speaker-to-romaji gap at a tight `5.81 px` in both Standard Study and Focus Mode.
- Top-of-passage sliding focus typing strip: Instead of placing tiny $11\text{--}12\text{ px}$ inline key hints below passage words, both Web (`window.typologueInputPreview.slidingWindow` + `.focus-typing-strip`) and Flutter (`TypingSequenceWindow.compute` + `FocusTypingStrip`) render a dedicated large fixed-height monospace strip (`26 px` / `<= 6` letters on portrait phones; `28–36 px` / `<= 12` letters on widescreen desktops) above the passage lines in both Standard Study Mode and Focus Mode. The sliding window centers around the active key at full opacity while smoothly attenuating boundary letters (`0.24` / `0.56` / `0.80`) when clipped, yielding zero vertical passage jitter when lenient Japanese romaji switches dynamically between `irasshaimase` and `iraltusyaimase`.

### 3. Fragment-Level Wrapping on Narrow Screens

When a multi-kanji word with verified `readingFragments` exceeds a narrow phone viewport, Web's `observeReadings` and Flutter's `ReadingWord.layout` split the word cleanly across its aligned fragments while preserving caret anchoring, active highlights, and tap-to-lookup behavior.

## Shared Light and Dark Themes

Web CSS custom properties and Flutter's `StudyPalette` (`app/flutter/lib/appearance.dart`) use identical color tokens across light (`#f5f4f9` canvas, `#fcfaf7` paper, `#ffffff` cards, `#e2dfeb` borders, `#5141b8` accent) and dark (`#171622` canvas, `#25222c` paper, `#211f2d` cards, `#49435b` borders, `#bfb3ff` accent) themes, with unified $9\text{ px}$ input/button radii, high-contrast `#8e8da2` unchecked switch tracks in light mode, `IntrinsicHeight` equal-height Discover rows in Flutter, isolated `#remote-llm-page` form state in Web (`app/web/src/remote-llm.ts`), and explicit `TypologueCJK` dropdown font inheritance in Flutter (`app/flutter/lib/remote_llm.dart`).

## Side-by-Side Screenshots Across Layouts and Frontends

### Article Overview (Widescreen and Portrait)

![Web Article Overview (Widescreen)](../screenshots/web-overview-tea-wide.png)

![Web Article Overview (Portrait)](../screenshots/web-overview-tea-portrait.png)

### Focus Mode (Web Widescreen, Web Portrait, and Flutter Widescreen)

![Web Focus Mode (Widescreen)](../screenshots/web-focus-tea-wide.png)

![Web Focus Mode (Portrait)](../screenshots/web-focus-tea-portrait.png)

![Flutter Focus Mode (Widescreen)](../screenshots/flutter-focus-tea-wide.png)

### Portrait Standard Study and Dark Theme

![Web Standard Study Mode (Portrait)](../screenshots/web-study-tea-portrait.png)

![Web Standard Study Mode in Dark Theme](../screenshots/web-study-tea-dark-wide.png)

### Settings Across Frontends (Light, Dark, and Portrait)

![Web Settings in Light Theme](../screenshots/web-settings-wide.png)

![Flutter Settings in Light Theme](../screenshots/flutter-settings-wide.png)

![Web Settings in Dark Theme](../screenshots/web-settings-dark-wide.png)

![Flutter Settings in Dark Theme](../screenshots/flutter-settings-dark-wide.png)

![Flutter Settings in Portrait](../screenshots/flutter-settings-portrait.png)

### Discover, Import, and Favorites Parity

![Web Discover Articles](../screenshots/web-discover-wide.png)

![Flutter Discover Articles with Split Preview](../screenshots/flutter-discover-wide.png)

![Web Import Article](../screenshots/web-import-wide.png)

![Flutter Import Article](../screenshots/flutter-import-wide.png)

![Web Favorites and Notes](../screenshots/web-personal-favorites-wide.png)

![Flutter Favorites](../screenshots/flutter-personal-wide.png)

### Remote API Profiles and Model Routing

![Flutter Article Analysis Settings](../screenshots/flutter-analysis-settings-wide.png)

![Web API Profile Editor (Portrait)](../screenshots/web-api-profile-editor-portrait.png)

![Web Model Routing (Portrait)](../screenshots/web-model-routing-portrait.png)

![Flutter Model Routing (Portrait)](../screenshots/flutter-model-routing-portrait.png)

## Keyboard Focus Restoration and Automated Layout Checks

- Deterministic focus maps: Web tracks `data-study-focus` return anchors and Flutter maintains keyed `FocusNode` tables so returning from `Language elements`, `Original sentence`, note editors, or pickers restores both keyboard focus and scroll offset, while `:root.standard-study { scroll-padding-block-end: var(--compact-navigation-space); }` keeps focused controls clear of the bottom bar even at `200%` browser zoom.
- Headless verification: `app/scripts/smoke_linux.py` exercises native WebKitGTK windows alongside Chrome and Firefox, and `app/scripts/capture_docs_screenshots.py` refreshes all 47 screenshots in `content/screenshots/` while asserting pixel-level layout invariants (`speakerToRomajiGap < 10 px`, `baseToPunctDiff <= 1.0 px`).
