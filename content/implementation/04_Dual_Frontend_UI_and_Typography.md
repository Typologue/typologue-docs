# 04. Dual-Frontend Implementation, Typography Engine, and Headless Visual Regression

Typologue maintains two frontends in parallel—Web (TypeScript + Vite) and Flutter (Dart + CanvasKit/Skia)—sharing the same Rust core engine and the same Chinese/English internationalization catalog (`app/shared/i18n/`). This chapter documents the dual-frontend code structure, responsive layout strategy, CJK ruby annotation and orphan-prevention punctuation typography engine, theming system, and automated headless visual regression mechanism.

## 4.1 Dual-Frontend Architecture Comparison and Shared Logic Reuse

| Dimension | Web Frontend (`app/web/`) | Flutter Frontend (`app/flutter/`) |
| --- | --- | --- |
| Rendering Pipeline | Native HTML5 DOM + framework-free lightweight templates + CSS Grid/Flexbox (14,130 lines) | Dart widget tree + CanvasKit/Skia cross-platform consistent rasterization (27,976 lines) |
| Shared Input Preview | Loads `app/web/public/typologue-input-preview.js` directly | `app/flutter/lib/input_preview.dart` mirrors the isomorphic algorithm and maintains unit-test parity |
| Keyboard & IME Capture | `typologue-study-keyboard.js` coordinates direct typing with hidden/explicit IME input fields | `FocusNode` + conditional transparent `TextField` (switching between direct physical key passthrough and touch/IME input) |
| Smooth Caret Animation | Web Animations API (`movePassageCaret`, 90 ms `ease-out`, honoring the reduced-motion preference) | `PassageCaret` custom rendering overlay with smooth interpolation |
| Bundle Characteristics | Lightweight native WebView shell with no extra rendering engine or CJK fonts bundled, yielding the smallest binary size | Bundled Flutter CanvasKit renderer and Noto Sans CJK fonts for pixel-level consistency across platforms |

The two frontends maintain strict 1:1 parity in information architecture: widescreen layouts (`$\ge 768\text{ px}$`) use a left navigation rail paired with a two-column or multi-column card main area; portrait layouts (`$< 768\text{ px}$`) switch to a 5-item bottom navigation bar (Practice / Discover / Favorites / Resources / Settings), while long action pages (such as "Start practice" in Article Overview) pin their primary CTA to the bottom so it is never obscured by the bottom navigation bar.

## 4.2 CJK Ruby Annotation and Punctuation Clustering Typography Engine

The most common visual defects in foreign-language reading and typing interfaces include orphaned periods (`。`) at the start of a line, floating romaji hovering above kana-only words with empty vertical gaps, oversized whitespace breaks between speaker labels and body text, and vertical line jitter when lenient typing hints switch. Typologue implements deterministic typography algorithms across both Web and Flutter to eliminate all of these issues.

### 1. Non-Breaking Trailing Punctuation Clustering

- Web (`app/web/src/reading.ts`): `isTrailingPunctuation` matches all CJK and Latin trailing punctuation characters (`。、！？．，：；」』）】〉》〕・…”’.,!?;:)]`), and `groupTrailingPunctuation` wraps each word unit together with one or more immediately following trailing punctuation marks inside `<span class="reading-cluster">` (`display: inline-flex; flex-wrap: nowrap; align-items: flex-end;`).
- Flutter (`app/flutter/lib/reading.dart`): `groupTrailingPunctuationWidgets` binds the final fragment of an adjacent word item and its trailing punctuation widgets into a non-wrapping `Row(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.end)`.
- Result: At any viewport width or zoom level, line wraps always occur between words—`ください。` wraps as a single indivisible unit without ever stranding an orphaned period.

### 2. Collapsing Empty Ruby Tracks and Eliminating Baseline Gaps

- Collapsing empty tracks: On Web, `.reading-core` defaults to a three-row grid of `15px 16px auto` (romaji / kana / base text), attaching `.no-kana` (`15px 0px auto`) and `.no-romaji` (`0px 16px auto`) for kana-only or romaji-free items; on Flutter, `ReadingWord` renders a 16 px slot only when the corresponding annotation is non-empty. Romaji above kana-only words (such as `いらっしゃいませ`, `すみません`, and `ください`) sits directly against the base text instead of floating 16 px above it.
- Eliminating Web `inline-grid` baseline strut gaps: The CSS specification defines an `inline-grid`'s baseline at its first grid row (`.reading-romaji`). When the parent `.reading-group` used `display: inline-block`, the `line-height` of the inner anonymous line box (`1` in Standard Study Mode, or inheriting `.line`'s `2.15`, i.e., `90.8 px`, in Focus Mode) pushed the entire word block downward by 27–50 px, causing severe visual disconnection between speaker labels (`店員` / `客`) and the body text. Changing `.reading-group` to `display: inline-flex; align-items: flex-end;` completely removes this anonymous line-box baseline strut, tightening the measured speaker-to-romaji gap to an exact `5.81 px` in both Standard Study Mode and Focus Mode.
- 0 px punctuation baseline alignment and zero-jitter hint slot: Every typeable word item and trailing punctuation mark reserves an identical `18 px` bottom key-hint slot (`.reading-keyline` paired with `.reading-cluster > .unit:not(.reading-item) { margin-bottom: 18px; }` on Web, and `SizedBox(height: 18)` on Flutter). Measured baseline divergence between punctuation and word bottoms is `0.000 px`, and vertical shift when live hints switch between `irasshaimase` and `iraltusyaimase` is `0.000 px`.

### 3. Automatic Fragment-Level Wrapping for Long Words

When a single long word (containing multiple `readingFragments`) exceeds the container width on a narrow mobile screen, Web's `observeReadings` (`reading.ts`) and Flutter's `ReadingWord.layout` (`reading.dart`) automatically split and wrap the word along semantic reading fragments while preserving caret positioning, highlight states, and keyboard/click word-lookup semantics. If an individual fragment still overflows an extremely narrow viewport, it degrades gracefully into a locally horizontally scrollable container while retaining a clipped caret indicator.

## 4.3 Cross-Frontend Visual Consistency and Unified Theming System

The Web and Flutter frontends stay strictly aligned across theme palettes, control styling, and layout details:

- Light and dark dual-theme palette: Web CSS variables and Flutter's `StudyPalette` (`app/flutter/lib/appearance.dart`) share identical semantic color values (light theme: background `#f5f4f9`, paper surface `#fcfaf7`, card `#ffffff`, soft border `#e2dfeb`, primary accent `#5141b8`; dark theme: background `#171622`, paper surface `#25222c`, card `#211f2d`, border `#49435b`, primary accent `#bfb3ff` / action color `#6651c2`).
- Unified Flutter control theming: `StudyPalette._theme()` centrally declares `outline` / `outlineVariant`, `inputDecorationTheme` (9 px corner radius, surface fill color, and soft borders), `outlinedButtonTheme` (consistent 9 px corner radius and body text color), and `switchTheme` (ensuring unchecked switches in light mode use a `#8e8da2` track with a white thumb for clear contrast, matching Web switches 1:1).
- Card and form layout parity: Removed the 790 px maximum width cap on widescreen "My Practice"; updated Flutter's "Discover articles" view to use `IntrinsicHeight` equal-height rows to prevent uneven cards; standardized bold headings across the top three Settings cards and aligned "Interface language / Appearance" horizontally in a single row on both frontends; set `alignLabelWithHint: true` for top-aligned labels on the multi-line "Original text" field in the Import view; and removed redundant inner double borders on the segmented tabs in Favorites.
- Dual-frontend engineering details for the Remote LLM workspace: On Web, the dedicated modular controller `app/web/src/remote-llm.ts` owns `#remote-llm-page`, explicitly excludes `#remote-llm-page` inside the global `app.addEventListener("change")` handler so form edits never trigger full-app re-renders, and suppresses background refreshes while `api-profile-editor` is actively being edited so user input is never overwritten. On Flutter, `RemoteLlmWorkspace` in `app/flutter/lib/remote_llm.dart` hosts all 3 subviews, with dropdown controls explicitly inheriting the `TypologueCJK` font family via `Theme.of(context).textTheme.bodyMedium?.copyWith(...)` to prevent Chinese text inside CanvasKit dropdown menus from falling back to a default font lacking CJK glyphs.

## 4.4 Responsive and Cross-Frontend Live Screenshot Comparison

### Article Overview (Widescreen and Portrait)

![Web Article Overview (Widescreen)](../screenshots/web-overview-tea-wide.png)

![Web Article Overview (Portrait)](../screenshots/web-overview-tea-portrait.png)

### Focus Mode (Web Widescreen, Web Portrait, and Flutter Widescreen)

![Web Focus Mode (Widescreen)](../screenshots/web-focus-tea-wide.png)

![Web Focus Mode (Portrait)](../screenshots/web-focus-tea-portrait.png)

![Flutter Focus Mode (Widescreen)](../screenshots/flutter-focus-tea-wide.png)

### Mobile Portrait Standard Study Mode and Dark Theme Study

![Web Standard Study Mode (Portrait)](../screenshots/web-study-tea-portrait.png)

![Web Standard Study Mode in Dark Theme (Widescreen)](../screenshots/web-study-tea-dark-wide.png)

### Settings Screen Parity Across Frontends (Light, Dark, and Portrait)

![Web Settings in Light Theme (Widescreen)](../screenshots/web-settings-wide.png)

![Flutter Settings in Light Theme (Widescreen)](../screenshots/flutter-settings-wide.png)

![Web Settings in Dark Theme (Widescreen)](../screenshots/web-settings-dark-wide.png)

![Flutter Settings in Dark Theme (Widescreen)](../screenshots/flutter-settings-dark-wide.png)

![Flutter Settings (Portrait)](../screenshots/flutter-settings-portrait.png)

### Import, Discover, and Favorites Screen Parity Across Frontends

![Web Discover Articles](../screenshots/web-discover-wide.png)

![Flutter Discover Articles with Split Preview](../screenshots/flutter-discover-wide.png)

![Web Import Article](../screenshots/web-import-wide.png)

![Flutter Import Article](../screenshots/flutter-import-wide.png)

![Web Favorites and Note Details](../screenshots/web-personal-favorites-wide.png)

![Flutter Favorites Tab](../screenshots/flutter-personal-wide.png)

### Remote API Profiles, Editor, and Model Routing (Widescreen and Portrait Parity)

![Flutter Article Analysis Settings Entry](../screenshots/flutter-analysis-settings-wide.png)

![Web API Profile Editor (Mobile Portrait)](../screenshots/web-api-profile-editor-portrait.png)

![Web Model Routing (Mobile Portrait)](../screenshots/web-model-routing-portrait.png)

![Flutter Model Routing (Mobile Portrait)](../screenshots/flutter-model-routing-portrait.png)

## 4.5 Keyboard Focus State Machine and Headless Visual Regression

Both frontends maintain explicit focus-restoration anchors for keyboard-only users (Web uses `data-study-focus` attributes paired with a focus restoration map; Flutter uses a `FocusNode` map indexed by semantic business keys):

- When navigating from Article Review into "Language elements" or "Original sentence" context and then pressing "Back", focus returns precisely to the triggering button and the list's scroll position is restored.
- In narrow-screen Standard Study Mode at 200% browser zoom, Web applies `:root.standard-study { scroll-padding-block-end: var(--compact-navigation-space); }` to prevent focused grammar buttons from being covered by the bottom navigation bar.
- Headless testing and screenshot verification loop: `app/scripts/smoke_linux.py` (13,593 lines) drives real Tauri WebKitGTK windows alongside Chrome and Firefox browsers to verify all critical interactions; `app/scripts/capture_docs_screenshots.py` automatically captures all 47 core screens (including widescreen and portrait views of remote API profiles, the profile editor, connection verification, and model routing) and overwrites `docs/screenshots/` in place, combining DOM geometry assertions (such as `speakerToRomajiGap < 10 px` and `baseToPunctDiff <= 1.0 px`) to enforce typography quality as a release gate.
