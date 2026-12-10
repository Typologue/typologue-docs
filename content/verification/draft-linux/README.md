# Draft 1 Linux Screenshots

These screenshots show the two Linux frontends running in Tauri WebKitGTK. The wide window is 1320 by 880 pixels. Most portrait captures are 390 by 740 pixels. The article overview, Focus Mode and Focus lookup captures are 430 by 920 pixels. The study captures retain partially entered romaji throughout Standard Study, Focus Mode and the Focus lookup. The topic-particle checkpoint shows the `ha (wa)` annotation and the active `ha` key hint. The short-lesson generated-summary captures show actual Qwen3 4B output from 0.1.3. The full-work captures use 0.1.4.

| Screen | Web | Flutter |
| --- | --- | --- |
| My Practice | [Widescreen](web-library-wide.png) | [Widescreen](flutter-library-wide.png) |
| Discover | [Widescreen](web-discover-wide.png) | [Widescreen](flutter-discover-wide.png) |
| Article overview | [Widescreen](web-overview-wide.png) and [portrait](web-overview-portrait.png) | [Widescreen](flutter-overview-wide.png) and [portrait](flutter-overview-portrait.png) |
| Reference languages | [Widescreen](web-references-wide.png) | [Widescreen](flutter-references-wide.png) |
| Topic particle | [Widescreen](web-particle-wide.png) | [Widescreen](flutter-particle-wide.png) |
| Standard Study | [Widescreen](web-study-wide.png) and [portrait](web-study-portrait.png) | [Widescreen](flutter-study-wide.png) and [portrait](flutter-study-portrait.png) |
| Generated summary during study | [Widescreen](web-generated-summary-wide.png) | [Widescreen](flutter-generated-summary-wide.png) |
| Focus Mode | [Widescreen](web-focus-wide.png) and [portrait](web-focus-portrait.png) | [Widescreen](flutter-focus-wide.png) and [portrait](flutter-focus-portrait.png) |
| Focus lookup | [Widescreen](web-focus-lookup-wide.png) and [portrait](web-focus-lookup-portrait.png) | [Widescreen](flutter-focus-lookup-wide.png) and [portrait](flutter-focus-lookup-portrait.png) |
| Passage completion | [Widescreen](web-completion-wide.png) | [Widescreen](flutter-completion-wide.png) |
| Resource sources | [Widescreen](web-resources-wide.png) | [Widescreen](flutter-resources-wide.png) |
| Settings | [Widescreen](web-settings-wide.png) | [Widescreen](flutter-settings-wide.png) |

## Article overview entry and return

The `--overview-entry` native smoke test opened *I Am a Cat* from My Practice on both frontends. The header opened at the top even after scrolling the library. Back restored the originating row to the same position at 430 by 540 pixels. Opening and leaving the overview kept the practice session list empty. Start created one session, accepted partial `wa`, and retained it on return from the Standard Study overview. Discover restored the selected widescreen preview. Its overview left the same saved run paused until Start reactivated it. The Web test also dispatched a page-hide event during the Study overview and verified that Back reactivated the exact session and cursor.

Keyboard entry in both native clients focused Back, and keyboard return focused the original My Practice row or Discover preview control. With the overview open, the test switched between 1320-pixel widescreen and 430-pixel portrait in both directions. Back focused the equivalent Discover card, and Start still resumed the same partial answer. The Web run held a Discover refresh until the overview opened and verified that focus remained on Back after the reply redrew the screen.

At 430 by 540 pixels, both clients kept a full-width Start action above the navigation bar as the last translation scrolled into view above it. The action stayed at the same height during scrolling, and the wider layout placed it below the reading content.

The engine regression reads both source sentences and their speech availability, checks an unchanged library and session list for the unread lesson, and rejects a stale revision. Reading a paused run returns its exact checkpoint while leaving the session list unchanged.

Chromium repeated the widescreen flow with both compiled frontends through the loopback launcher. A preview response held until after navigation to Settings left that screen open and created no session for the unread lesson.

### Summary translation retry

In the `--summary-translation-retry` runs, a deterministic local provider returned an invalid English translation for the summary of an *I Am a Cat* excerpt and failed the first retry. Both frontends retained the Japanese summary and Chinese translation, showed an English retry, and displayed the recovered English text beside the Chinese text. At 390 by 540 pixels, the pending and ready English lines could each scroll above the full-width Start action, which stayed fixed through the update. After cache slimming, reopening the overview allowed the English translation to be prepared on its own. The trace recorded one summary and one Chinese translation across these operations. The practice checkpoint and summary digest stayed unchanged. The engine regression also verifies rejection of a stale digest after the summary is cleared.

Keyboard activation moved focus from the English retry button to its pending row. Repeated failure returned focus to the retry action. A successful attempt kept the same row focused through the pending state, translation and viewport changes between 1320 and 390 pixels. In the overview from a saved sentence, the test moved from the pending row to Back before releasing the reply. Back kept focus when the English translation arrived.

Both native frontends passed this flow with the overview numeral validation enabled. Separate Qwen3 and deterministic engine runs cover accepted decimal quantities and rejection before summary translation starts. [Numeral verification](../phase3-qwen25-linux.md#numerals-in-generated-overviews)

| State | Web | Flutter |
| --- | --- | --- |
| English translation ready to retry | [Widescreen](web-summary-translation-failed-wide.png) and [portrait](web-summary-translation-failed-portrait.png) | [Widescreen](flutter-summary-translation-failed-wide.png) and [portrait](flutter-summary-translation-failed-portrait.png) |
| English translation in progress | [Widescreen](web-summary-translation-pending-wide.png) and [portrait](web-summary-translation-pending-portrait.png) | [Widescreen](flutter-summary-translation-pending-wide.png) and [portrait](flutter-summary-translation-pending-portrait.png) |
| Both translations available | [Widescreen](web-summary-translation-ready-wide.png) and [portrait](web-summary-translation-ready-portrait.png) | [Widescreen](flutter-summary-translation-ready-wide.png) and [portrait](flutter-summary-translation-ready-portrait.png) |

### Summary source sentences

The same native smoke expands Source sentences with the keyboard in the generated summary of the excerpt. The saved citation order is the second sentence followed by the first. Both clients display the two originals in that order with their pinned kana and romaji. The disclosure stays open when the viewport changes and when the linked overview receives its pending translation. Portrait scrolling brings both cited sentences above Start. The learner's practice checkpoint stays the same.

The long-overview engine test accepts a portion whose first sentence is at index 1 of its source article. It resolves both published evidence indexes inside that portion, then restarts the engine after the summary and its translation commit. Reopening returns the same summary, references and translation from disk with no new inference request.

| Expanded source sentences | Web | Flutter |
| --- | --- | --- |
| Article overview | [Widescreen](web-summary-sources-wide.png) and [portrait](web-summary-sources-portrait.png) | [Widescreen](flutter-summary-sources-wide.png) and [portrait](flutter-summary-sources-portrait.png) |

### Chunked whole-article overview

In Linux Chromium, both compiled frontends opened all 23 sentences of VOA Lesson 2 through the loopback daemon. A controlled local runner held the first chunk so the clients could show the language-pack summary and keep Start available. Both clients then displayed the synthesized overview and its Chinese translation after the corresponding commits. The engine regression accepts input while a chunk is pending, checks which sentence ordinals reach each prompt, and reopens the exact summary, translation and checkpoint from disk. The long-work regression verifies that a larger unplanned article schedules no whole-article overview and that an accepted portion supplies only its own sentences.

| State | Web | Flutter |
| --- | --- | --- |
| Preparing the summary | [Portrait](web-whole-overview-pending-portrait.png), [widescreen](web-whole-overview-pending-wide.png) | [Portrait](flutter-whole-overview-pending-portrait.png), [widescreen](flutter-whole-overview-pending-wide.png) |
| Local summary and translation | [Portrait](web-whole-overview-ready-portrait.png), [widescreen](web-whole-overview-ready-wide.png) | [Portrait](flutter-whole-overview-ready-portrait.png), [widescreen](flutter-whole-overview-ready-wide.png) |

The Qwen2.5 1.5B Linux CPU trial submitted both complete VOA lessons. Lesson 1 produced two source-aligned notes and a synthesis that incorrectly described Pete as moving into a new apartment with Anna. A Lesson 2 note misattributed who was new to Washington and truncated the place name. The trial ended with the Lesson 2 synthesis and generated translations still unverified. Both errors passed validation at the time.

After the prompt and grammar change, a Qwen2.5 1.5B replay of Lesson 1 synthesis from its two recorded notes retained Anna alone as the person who moved. A separate replay of the first Lesson 2 chunk preserved the full spelling `D.C.` and still attributed being new to both Jonathan and Anna. The replays tested those specific generation stages. The engine regressions cover complete initialisms, truncated forms, and a second sentence immediately after an initialism.

### English dialogue subjects

With starter revision 31, the pinned Qwen2.5 1.5B AVX2 companion again attributed being new to D.C. to Jonathan and Anna together. The model cited original lines 1 through 4, which identify Anna as the person Pete describes. The new check rejected the opening note in 4.18 seconds from launch to failure. The result contained no summary, and the runner made a single call. [VOA Lesson 2 transcript](https://learningenglish.voanews.com/a/lets-learn-english-lesson-2-hello/3113733.html)

In an offline daemon test with VOA Lesson 2 from starter revision 31, the controlled runner gave the opening note's description of Anna to Jonathan and Anna together. The engine failed the step without storing the note or scheduling translation. Retry accepted the description of Anna alone and committed two notes. The runner then gave the same description to Pete in the final summary. The engine retained the two validated notes, withheld the summary, and retried only synthesis. The corrected summary cited the last utterance and the original description. Its Simplified Chinese translation was the only translation request. Reopening returned both results and the same zero-based source ordinals (`22`, `3`) without calling the runner. The Rust regression exercises the same attribution checks for a short summary, a chunk note, and synthesis from notes.

The pinned Qwen3 4B AVX2 companion with six CPU threads took 10.77 seconds for the opening note, 13.49 seconds for the closing note, and 8.55 seconds for the final synthesis. The engine returned the ready summary after 33.62 seconds. It correctly associated Jonathan with B4 and Anna with C2. Reopening returned the identical summary and citations without inference. The final citation for Anna referred to her heading for C2. The earlier explicit statement of where she lives would support that detail more directly. The closing note had misread who was at C2, an error outside the simple repeated-description check. The final summary omitted that error. [VOA Lesson 2 transcript](https://learningenglish.voanews.com/a/lets-learn-english-lesson-2-hello/3113733.html)

### Direct citations in English dialogue synthesis

With starter revision 31 and Qwen3 4B, the opening note's citations for VOA Lesson 2 included both speakers' statements of their apartment locations. The final step previously took only the first citation from that note. The expanded input included the second citation, Anna's statement in line 11. An initial prompt trial still cited only the ending and inferred a meeting at the apartments. The final prompt kept both apartment numbers and cited lines 10 and 11, along with closing lines 22 and 23. The farewell in line 22 supplies no additional evidence for the locations. The source-context operation resolved each published ordinal to the original line and speaker. [VOA Lesson 2 transcript](https://learningenglish.voanews.com/a/lets-learn-english-lesson-2-hello/3113733.html)

In Lesson 4, the revised summary reports that Anna confirms she has a pen and proposes getting coffee. Its two citations open the exact concluding utterances. Both offline trials reused all committed source notes, and only the new final synthesis called the model. Reopening returned the same text and references with no additional call. The Rust regressions verify reuse of note fingerprints from the earlier engine, source order, deduplication, and the 768-byte limit. [VOA Lesson 4 transcript](https://learningenglish.voanews.com/a/lets-learn-english-lesson-4/3168920.html)

## Local browser mode

Chrome 158.0.8127.107 and Firefox 161.0.1 opened the extracted Linux Web and Flutter archives from a separate working directory. The packaged launcher used the bundled revision 28 starter pack and an explicit profile. All four runs typed `waga` in *I Am a Cat*, changed from widescreen to portrait, waited for an overview update and recovered the same session and partial input after both browser reload and launcher restart. The portrait viewport was 390 pixels wide in Chrome and 500 pixels wide in Firefox. Browser build and launch (`typologue-app: README.md#local-browser-mode`)

The optimized Linux Web archive also passed the Chrome workflow. Its daemon opened the bundled pack using the Ubuntu 22.04 glibc 2.35 loader and libraries.

| Browser | Web | Flutter |
| --- | --- | --- |
| Chrome | [Widescreen](chrome-web-wide.png) and [portrait](chrome-web-portrait.png) | [Widescreen](chrome-flutter-wide.png) and [portrait](chrome-flutter-portrait.png) |
| Firefox | [Widescreen](firefox-web-wide.png) and [portrait](firefox-web-portrait.png) | [Widescreen](firefox-flutter-wide.png) and [portrait](firefox-flutter-portrait.png) |

### Windows and macOS browser archives

The Windows x86-64 cross-build produced a browser TAR containing `typologue-daemon.exe`. Under Wine 10, Windows Node.js 22.15.0 and the Windows daemon served both compiled frontends to Linux Chrome and Firefox. The launcher and profile paths contained spaces and Unicode. All four browser runs exercised typing, portrait layout, overview waits, reload and launcher restart with the same saved checkpoint. The Web archive emitted by the build also passed the Chrome workflow after extraction. Windows-native Chrome and Firefox remain to be checked.

The Web archive for Apple Silicon contained the linked ARM64 daemon with macOS 11.0 as its deployment target. The extracted executable, UI files and starter pack matched the build outputs by SHA-256, and `node launch.mjs --help` resolved from outside the extracted directory. Starting the daemon and using the archive in macOS Chrome and Firefox remain host checks.

### Stabilization candidate 0.1.5

The two Debian packages and two browser archives were built from clean source `3c0198cb6be28cf3f7166457a643f6e97a198f9d`, with the Linux x86_64 glibc 2.35 sysroot and starter release 31. The executables' highest imported glibc symbol level is 2.34. Both Debian packages opened with the host WebKitGTK runtime and passed the native default typing and review workflow on the Japanese and English tracks. The smoke driver used the current reference picker, centered review actions in the Web app, and waited for Flutter's semantic controls to settle after layout changes. Both native frontends imported the selected EPUB through the host and Jammy WebKitGTK. Both also completed all four lines of the starter Korean dialogue on the native host.

The extracted Web and Flutter browser archives launched from a separate working directory and used a profile path containing spaces and Unicode. Chrome 158 and Firefox 161 each displayed both layouts, typed `waga` in *I Am a Cat*, and recovered the same partial input after browser reload and launcher restart. The launcher and runtime reported the exact candidate commit and bundled pack release. [Candidate packages and SHA-256](../../HANDOFF.md#build-checkpoint)

### Post-RC14 build artifact directory rename

On 2026-12-10, the build and verification output root was renamed from `app/.artifacts/` to `app/artifacts/` across `.gitignore`, `app/scripts/`, `app/native/`, and living documentation so packaged deliverables are visible without a leading dot. Earlier verification sections below (`RC1` through `RC14` and historical pack records) remain unaltered as point-in-time evidence; retained `0.1.5-rc.14` candidate archives now reside under `app/artifacts/candidates/0.1.5-rc.14/`.

### Stabilization candidate 0.1.5-rc.14

Both Debian packages and both browser archives come from clean tag `v0.1.5-rc.14` (`4a6edf6d12cc819fcd654a9953f8af3f3240ccef`) built with the Ubuntu 22.04 glibc 2.35 sysroot and verified starter r37 manifest (`2899761501148b6d0bb6928ce82dd103994d2f7f58fa5259d1b0d761636ced88`) carrying all 1,074 payloads, plus the Web and Flutter reading typography and visual parity fixes. All four x86-64 binaries require at most `GLIBC_2.34` and load cleanly under the Jammy glibc 2.35 loader. Both packaged browser archives ran real Chrome 158 keyboard E2E against their embedded starter r37 (`iraltusyaimase` -> sentence 1, 0 errors, exact reload preservation, clean tag `v0.1.5-rc.14`), with the Web run additionally verifying speaker-to-romaji spacing under 10 px and 0 px punctuation baseline offset. All six consolidated candidate archives in `app/.artifacts/candidates/0.1.5-rc.14/` pass `sha256sum --strict --check SHA256SUMS`. Private RC14 build scratch was removed immediately and UI staging/audit cache cleanup reclaimed 88.4 MiB with zero lingering processes. [RC14 checkpoint](../../HANDOFF.md#candidate-015-rc14) · [Reading typography polish](#reading-typography-and-cross-frontend-visual-polish)

### Stabilization candidate 0.1.5-rc.13

Both Debian packages and both browser archives come from clean tag `v0.1.5-rc.13` (`0c7754cda623fa569dc1b5308e6670f8e10285c3`) built with the Ubuntu 22.04 glibc 2.35 sysroot and verified starter r37 manifest (`2899761501148b6d0bb6928ce82dd103994d2f7f58fa5259d1b0d761636ced88`) carrying all 1,074 payloads, including embedded `romaji/japanese-romaji.json` (`ba02bb3f30105a73526121bd3d3c3855c6bc8731d6eb7e2a3f1656c797273cc8`). All four x86-64 binaries require at most `GLIBC_2.34` and load cleanly under the Jammy glibc 2.35 loader. Both packaged browser archives ran real Chrome 158 keyboard E2E against their embedded starter r37 (`iraltusyaimase` -> sentence 1, 0 errors, exact reload preservation, clean tag `v0.1.5-rc.13`). All six consolidated candidate archives in `app/.artifacts/candidates/0.1.5-rc.13/` pass `sha256sum --strict --check SHA256SUMS`. Private RC13 build scratch was removed immediately and `/tmp` + staging cache cleanup reclaimed 14,487,736,320 allocated bytes (13.49 GiB) across 358 items. [RC13 checkpoint](../../HANDOFF.md#candidate-015-rc13) · [Embedded Japanese romaji verification](#embedded-japanese-lenient-romaji-with-r37)

### Stabilization candidate 0.1.5-rc.12

Both Debian packages and both browser archives come from clean tag `v0.1.5-rc.12` (`c5c373f53243952f51dc1fe74ec32e7c35d1d431`) and carry the verified starter r36 manifest (`3cd0b96f0713e9f8e5a592ff4cc5f2947372d209906f86e413589ab5a48807bf`) with all 1,073 payloads. All four x86-64 binaries require at most `GLIBC_2.34` and load cleanly under the Ubuntu 22.04 glibc 2.35 loader. The native Debian packages passed default `ja-zh-CN`, `ja-en` and `en-zh-CN` practice, responsive Overview with delayed saves, typed Korean with eSpeak NG synthesis (57,578-byte WAV advancing to 0.205 s in Web and 0.221 s in Flutter) and actual VOA Lesson 6 MP3 playback (1,729,141 bytes, advancing to 0.311 s and 0.334 s and pausing on Back with unchanged checkpoints). Linux package report (`app/.artifacts/candidates/0.1.5-rc.12/linux/VERIFICATION.md`)

Both browser archives passed Chrome 158 and Firefox 161 checkpoint retention across tab reload and launcher restart, delayed navigation saves in Chrome (both widths) and Firefox (widescreen), and Jammy glibc 2.35 EPUB source and checkpoint fidelity. Both native and browser Flutter packages passed the early-note input recovery checks (`native-wide`, `native-compact`, `native-personal-wide`, and browser `cdp-burst`, `compact-cdp-burst` and `full-cdp-burst`), preserving the exact initial field and persisted text `Keep this sentence from the pinned revision.`. Both browser archives also completed the Japanese café course continuation, exact WAV playback, early keyboard Back and separate checkpoint at 430 and 1,320 pixels, and the RC11-to-RC12 dialogue overview migration regenerated both café overviews with Qwen3 4B while keeping the unlabeled control intact. Private Linux and note scratch cleanup reclaimed 6,100,328,448 allocated bytes (5.68 GiB). Linux evidence (`app/.artifacts/candidates/0.1.5-rc.12/linux/`) · Note input evidence (`app/.artifacts/rc12-note-input-20261210/`) · Café course evidence (`app/.artifacts/rc12-japanese-cafe-20261210/`)

### Stabilization candidate 0.1.5-rc.11

Both Debian packages and both browser archives identify the clean `897543feecbfe65617743f33778a247ddedcec85` tag and verify all 1,008 starter r35 files. The ELF maximum required glibc symbol is `GLIBC_2.34` and the binaries load with Jammy glibc 2.35. The native packages pass default Study, responsive Overview with delayed saves, typed Korean and actual media. Exact Korean system synthesis advanced the 57,578-byte WAV. The Linux Lesson 6 replay played the exact 1,729,141-byte VOA MP3, paused on Back and kept the same practice checkpoint. Flutter verified the recording by opening the current lesson and using its compact Overview entry after a real partial key. Linux package report (`app/.artifacts/candidates/0.1.5-rc.11/linux/VERIFICATION.md`)

The two archives passed Chrome and Firefox checkpoint restore after tab and launcher restart. Chrome verified delayed saves in both layouts and Firefox in widescreen. Both Jammy daemons replayed EPUB source and checkpoint fidelity. Four native and four browser width combinations used the pinned saved-sentence WAV, observed actual playback and verified Back stopped before natural completion. Each restored the original source opener and retained the checkpoint. Flutter's controlled delayed audio replay created zero players after Overview replaced the source. Saved-source RC11 media evidence (`app/.artifacts/rc11-saved-source-20261210/`)

The full native Web Personal replay passed. The broader native Flutter course replay timed out on an earlier transition and the complete native Flutter Personal check reproduced an independently investigated note input defect. Exact-scope runtime results, the broader failed traces and post-cleanup hashes are retained. Linux evidence (`app/.artifacts/candidates/0.1.5-rc.11/linux/`)

### Stabilization candidate 0.1.5-rc.10

The four Linux archives in `app/.artifacts/candidates/0.1.5-rc.10/linux/` come from clean `b33185bdf64de10ad878bc56c8936ce96ac922dd`. Each includes the verified starter r35 manifest and all 1,008 payloads. Four x86-64 binaries passed the Jammy loader checks with maximum `GLIBC_2.34`. The exact archive provenance and checksums are in that directory.

Both native Debian apps passed the default Japanese and English tracks, independent Korean practice and actual VOA Lesson 6 playback. Native Overview exposed the exact 1,729,141-byte MP3 and paused on Back with the same checkpoint. Both browser archives reopened the paused study in Chrome and Firefox after reload and launcher restart. The browser delayed-save matrices and both Jammy EPUB runs retained their exact ordered records and checkpoints. Two initial native Flutter Overview probes used the previous compact button coordinates after the window expanded. The passive responsive and wide-only replays reached the rendered control and passed. [RC10 package checkpoint](../../HANDOFF.md#candidate-015-rc10)

In the exact Web archive, Chrome tab zoom at 200% left 55.52 CSS pixels between the focused locator and bottom navigation at 320 CSS pixels. Enter opened `である`, and Back restored the same focused control. The 68px bottom scroll padding applied only to narrow Standard Study. The precise RC9 and RC10 daemons also used the same r35 input and retained study profile to exercise two conflicting explicit weeks. RC10 withheld both earlier translations, rejected new conflicting responses, and saved faithful retries. Six controlled invocations completed, with no new calls after restart and the same partial checkpoints.

#### Native Flutter Overview after resize

The native RC10 probe recorded the old compact button center at `[215,153]`. At pointer-down the widescreen Overview control occupied approximately `x=202–335`, `y=808–844`, and the old coordinates hit the bare Flutter view. A height-only resize also produced a stale My Practice row. The corrected native driver waits for Flutter's rendered bounds before reading its semantics. Four full replays clicked the current widescreen button, opened the overview, restored the original practice state, and passed ordered saves. The browser paths use their existing checks. Chrome passed both layouts and Firefox passed widescreen, with the same saved checkpoint across archive restart. Raw pointer, resize and viewport evidence is in `app/.artifacts/flutter-overview-resize-rc10-20261210/`.

### Stabilization candidate 0.1.5-rc.9

The two Debian installers and two browser archives from clean `9141d125f8b614a3e74a6cc5a1a1ac4beb69d290` are in `app/.artifacts/candidates/0.1.5-rc.9/linux/`. Each contains the same verified starter r34 manifest and all 779 payloads. All four binaries pass the Jammy loader check with maximum required symbol version `GLIBC_2.34`. The local `VERIFICATION.md` links the four artifacts, exact evidence and reproduction commands.

The two native apps passed their three default tracks, separate Korean practice, original VOA Lesson 5 audio and delayed save ordering. On native Web a held personal-item response during pointer press left the button attached. Releasing in place wrote one change in widescreen and portrait. Dragging out canceled the action. The initial probe checked the old pointer coordinates after layout movement. The corrected probe recorded the real target and saved mutation.

Chrome and Firefox reopened each frontend's practice after reload and launcher restart. Both Jammy daemon runs preserved EPUB provenance and study data. In both layouts the two archived frontends upgraded the exact RC8 Korean profile, retained the initial 54-key checkpoint and finished the new r34 lesson with 106 hardware keypresses and zero errors. In a controlled upgrade the exact Web daemon withheld the earlier Wednesday reference, rejected regenerated Wednesday and cached the corrected Tuesday. Actual Qwen3 4B returned Tuesday in Korean and English in 42.828 seconds, then reopened the same result without new inference. [RC9 package checkpoint](../../HANDOFF.md#candidate-015-rc9)

### Stabilization candidate 0.1.5-rc.8

The two Debian installers and two browser archives from `8f31bfc080bcac0c4bfebac422259a577796b498` are in `app/.artifacts/candidates/0.1.5-rc.8/linux/`. Exact build provenance, all 779 starter r33 payloads and the Jammy 2.35 loader checks passed. Both native clients passed the three default tracks, a separate four-line Korean keyboard run and actual offline VOA Lesson 5 audio. Both archives retained the practice checkpoint after Chrome and Firefox reload and launcher restart. Both Jammy daemon checks retained the edited EPUB and pinned study data.

Native Web passed six Discover address cases and the post-RC7 feed and portion focus checks at 430 and 1320 pixels. Its initial default run stalled while removing an unfamiliar mark. Native WebKitGTK reproduced the product bug by holding the real personal-item reply across pointer down and up on the portrait word detail. The reply replaced and moved the enabled button, and the release produced no engine mutation. The traced and uninstrumented full repeats passed. Flutter's first optional overview smoke timed out during a pointer transition after resize and the fresh repeat completed. Both original failures remain in the candidate evidence.

The exact browser daemons each verified 12 Japanese and five Korean publisher-linked lookups and reapplied them on reopen. Both frontends followed the new Irodori relation using the wide List and portrait Graph. The Web rate replay rejected omitted and substituted rate units and corrected a ready RC7 cache entry while preserving the same checkpoint. The candidate directory retains the detailed logs, reproduction commands and integrity manifests. [RC8 package checkpoint](../../HANDOFF.md#candidate-015-rc8)

### Stabilization candidate 0.1.5-rc.7

The two Debian installers and two browser archives under `app/.artifacts/candidates/0.1.5-rc.7/linux/` come from clean tag commit `e715f890217af7703b6272d6962259b9ba130be3`. Their `SHA256SUMS` verifies all four. Each archive reports its exact build commit and frontend in use and carries all 779 verified built-in starter r33 payloads. The highest required ELF symbol version is `GLIBC_2.34`; the Jammy 2.35 loader resolved all four binaries. The local `VERIFICATION.md` links the package, evidence, reproduction commands and logs for each case.

Both native WebKitGTK installers passed the three default tracks `ja-zh-CN`, `ja-en` and `en-zh-CN` and a separate four-line `ko-zh-CN` dialogue with zero errors at portrait completion and in a dedicated widescreen run. Both paused and resumed ordered input after a held reply and played the real bundled VOA Lesson 5 audio. The Web installer passed six Discover address tests covering a collapsed caret, a backward selection and cold-entry retries at 430 and 1320 pixels. Its first default run timed out at portrait Review removal. A complete traced run and a complete ordinary repeat both passed. The original failure is retained.

Both browser archives passed Chrome and Firefox checkpoint reopen after reload and launcher restart and EPUB replay using the bundled daemon with the Jammy loader. Chrome also exercised stale cache successes and errors, still-current failures and both portion reference modes down to 320 pixels. Each daemon passed 12 publisher-linked Japanese cases and five Korean prospective cases, including pinned source and restart checks. The Web daemon separately selected `ecdict:may:2` with real local Qwen3 4B in 27.041 seconds and reopened the same cached answer. [RC7 package checkpoint](../../HANDOFF.md#candidate-015-rc7)

### Stabilization candidate 0.1.5-rc.6

Both Debian installers and both browser archives came from clean commit `e56226b2694ff4081ac41d1d8b00bde6d4675263`. Each embeds the same 779 starter r33 payloads and its ELF requires at most `GLIBC_2.34`. The Ubuntu 22.04 loader resolved all four programs. Both Debian apps ran with Linux WebKitGTK and only loopback available. They completed `ja-zh-CN`, `ja-en` and `en-zh-CN` and played the exact original VOA Lesson 5 recording, preserved delayed input and pause, and passed the controlled URL retry at both widths.

Both browser archives passed paused session restart at both widths in Chrome 158 and Firefox 161. They preserved the EPUB revision and authored readings when the packaged daemon ran with the Ubuntu 22.04 loader. Chromium verified the delayed cache response, Atom alternate links and publication time, offline article reopen, and shared Settings changes. RC6 still reproduces the native Web search-selection problem during first Discover loading. The exact archives, reports and failed or passing traces are in `app/.artifacts/candidates/0.1.5-rc.6/linux/`. [Cold Discover entry](#cold-discover-url-entry-in-the-rc6-web-package) · [Candidate handoff](../../HANDOFF.md#candidate-015-rc6)

### Stabilization candidate 0.1.5-rc.5

The two Linux Debian installers and two browser TARs came from clean source `897e237acaea4db9d30daa6c76c4cd15e9467dd5`. Their SHA-256 values and full verification are retained under `app/.artifacts/candidates/0.1.5-rc.5/linux/`. Both installers found and verified the built-in starter r33 without any pack override. The packaged WebKitGTK apps ran `ja-zh-CN`, `ja-en` and `en-zh-CN`, moved from VOA Lesson 4 to Lesson 5, played its original MP3 offline and paused playback on return without changing the practice checkpoint.

The packaged native apps held a real successful save reply for at least 1.25 seconds during navigation. They waited for `wag`, then saved `waga` and an independent pause on the same session and plan. Both shipped browser archives passed ordinary checkpoint restart at both widths in Chrome 158 and Firefox 161. The delayed-save check passed both layouts in Chrome and widescreen in Firefox, with matching pause state through browser reload and launcher restart. In Flutter Firefox the driver was set to an 880-pixel content viewport so the summary control was fully visible. The native and browser flows also verified the Typing Statistics heading placement and keyboard return. Native device and browser checks used Linux with Xvfb. The Ubuntu 22.04 loader independently ran both archive daemons and verified EPUB revision and checkpoint fidelity. [Candidate handoff](../../HANDOFF.md#candidate-015-rc5) · [Save regression](#late-typing-acknowledgment-during-navigation)

### Stabilization candidate 0.1.5-rc.4

The four RC4 Linux packages were built from clean commit `fbf2a34a5a0a8a8c3362a1a7f17b2c084ec2b1a0` and verified all 779 bundled r33 files. The packages require glibc symbols through `GLIBC_2.34` and resolve dependencies through the Ubuntu 22.04 loader.

Both native packages automatically loaded their embedded pack on a loopback-only network. Both ran three tracks of keyboard Study, opened Lesson 5 from Lesson 4 at both widths and played the exact source MP3 in WebKitGTK. The Back action stopped playback and preserved the lesson checkpoint. Both browser launchers preserved the exact checkpoint through page reload and launcher restart in Chrome 158.0.8127.107 and Firefox 161.0.1. Under the actual Jammy loader, both archive daemons passed EPUB edit and checkpoint replay. The detailed verification, screenshots and SHA-256 manifest are retained under `app/.artifacts/candidates/0.1.5-rc.4/linux/`.

### Stabilization candidate 0.1.5-rc.3

All four Linux x86-64 archives came from clean commit `c324f18152d0ad6ec5fdf392516693dd5d8bcc57`. Each requires symbols through `GLIBC_2.34` and resolves dependencies with the actual Ubuntu 22.04 loader. Each matched all 661 revision-31 starter payloads. The consolidated local package manifest is under `app/.artifacts/candidates/0.1.5-rc.3/`.

Both extracted installers passed native typing and review on three tracks, EPUB error recovery and chapter ordering, resource picker and restart activation, cache cancellation after a lost progress reply, and recovery after an interrupted storage inventory read. Both also completed native startup using the package-relative resource path. The Flutter installer passed real GTK selection for TXT and EPUB. At both widths, Cancel retained the selected EPUB chapter and returned keyboard focus. The next import saved its exact body, byline and path.

Both extracted browser archives ran in Chrome 158.0.8127.107 and Firefox 161.0.1 and restored the exact partial session after tab reload and launcher restart. Both archive daemons preserved EPUB source metadata, authored ruby and exact progress through edits under the Ubuntu 22.04 loader. The per-package hashes, runtime logs and screenshots are retained beside the local package verification report.

### Stabilization candidate 0.1.5-rc.2

Both Debian packages and browser archives came from clean commit `bec5bf1e115522a1ad94f9ce31316bea281f94f7` and the verified revision-31 starter. All four archives passed SHA-256, manifest payload and Ubuntu 22.04 loader checks. Both native frontends passed default Study and review on three Japanese and English tracks, Focus Mode at both widths, Personal and native ZIP/CSV backup. The native EPUB import passed with the matched Ubuntu 22.04 WebKitGTK engine. During headless native verification the harness restored real X11 window focus after resize and waited for the Flutter source sentence and return scroll position to settle before measuring them.

Both native `--resource-releases` runs used a test release based on the packaged starter and manually selected its archive through the GTK file picker. The runs checked cancellation, preview, installation, activation after restart, fallback to the bundled release, uninstallation and the original saved typing checkpoint. The native backup run also verified invalid input, cancellation, ZIP restore, CSV export and the same preferences after restore.

The extracted Web and Flutter browser launchers passed with Chrome 158 and Firefox 161. In each case both layouts, browser reload and launcher restart retained an exact partial typing checkpoint. Each archived daemon also kept the source metadata, authored reading and partial checkpoint through an unchanged EPUB edit and kept the pinned parse when changing only the title. [Candidate checkpoint](../../HANDOFF.md#candidate-015-rc2)

## Reference and portion action icons

Compiled Web in Chromium 158 with the real r33 daemon showed local Material Icons at 320 × 820, 430 × 820 and 1320 × 880. Reference actions retained their localized names, 44-pixel targets and correct first and last disabled states. Keyboard input moved a reference up and back down, removed it and canceled the change. The named plus and minus actions adjusted the actual *I Am a Cat* range from sentence 1 to sentences 1–2 and back at every width. The captures and run log are in `app/.artifacts/settings-material-r33-20261209/`.

The same three widths passed keyboard activation of the localized inheritance switch. Space kept focus on the control while enabling or disabling the custom slots. Saving an override created the expected Japanese reference list in the engine. A page reload retained the override, and restoring inheritance cleared the stored language-specific reference list. The off and on states are captured in the same evidence directory.

## Speaker controls

Chrome keyboard traversal exposed the localized speaker tooltip at both widths in each frontend. The Web capture shows the active sentence shortcut. The Flutter captures show the overview's article speaker.

| Frontend | Widescreen | Portrait |
| --- | --- | --- |
| Web | [Sentence tooltip](web-speaker-focus-wide.png) | [Sentence tooltip](web-speaker-focus-portrait.png) |
| Flutter | [Article tooltip](flutter-speaker-focus-wide.png) | [Article tooltip](flutter-speaker-focus-portrait.png) |

### Overview speaker hover and keyboard focus

The exact RC10 Web and Flutter browser archives opened *I Am a Cat* in Chrome with starter r35 at 430 × 900 and 1,320 × 900 CSS pixels. The article and summary buttons kept their separate Chinese names and measured 48 × 48. Tab displayed the article tooltip. A real pointer move showed only the summary tooltip while the article button retained keyboard focus. Escape dismissed the visible tooltip and left the article button focused. The four runs retained the focused, hovered and dismissed captures and measured the tooltip pixels outside each button. The local driver, results and captures are in `app/.artifacts/speaker-parity-rc10-20261210/`.

The companion SVG check rasterized all 69 portrait and widescreen pairs with `rsvg-convert`. Each of the 57 depicted playback controls had a centered local path, a distinct 48 × 48 target and an accessible label that matched its title. A further four playback-labeled SVG icons appear inside keyboard shortcut rows. Representative Focus, Discover, voice, completion and saved-note renders are retained with the measurements. Physical touch, platform accessibility and system text scaling remain open.

### Contextual speaker names and keyboard focus

The `--speaker-context` smoke test checked the native Linux Web and Flutter frontends at 1320 and 430 pixels. Word Detail showed the dictionary headword `生れる` and named the playable written form `朗读生れ`. The overview and review for a confirmed range of *I Am a Cat* used `朗读本段`. Each control exposed that exact button name, measured 48 by 48 pixels, and showed its tooltip on keyboard focus. Escape dismissed the tooltip and kept focus on the button. The Web check held a Word Detail response until the button was focused and then verified that the refreshed screen kept its focus and tooltip.

| Frontend | View | Widescreen | Portrait |
| --- | --- | --- | --- |
| Web | Word Detail | [Widescreen](web-speaker-word-wide.png) | [Portrait](web-speaker-word-portrait.png) |
| Web | Portion overview | [Widescreen](web-speaker-portion-overview-wide.png) | [Portrait](web-speaker-portion-overview-portrait.png) |
| Web | Portion review | [Widescreen](web-speaker-portion-review-wide.png) | [Portrait](web-speaker-portion-review-portrait.png) |
| Flutter | Word Detail | [Widescreen](flutter-speaker-word-wide.png) | [Portrait](flutter-speaker-word-portrait.png) |
| Flutter | Portion overview | [Widescreen](flutter-speaker-portion-overview-wide.png) | [Portrait](flutter-speaker-portion-overview-portrait.png) |
| Flutter | Portion review | [Widescreen](flutter-speaker-portion-review-wide.png) | [Portrait](flutter-speaker-portion-review-portrait.png) |

### Completed portion and saved word playback

Both compiled browser frontends resumed and completed a two-sentence *I Am a Cat* range in Chromium through the local daemon and starter revision 31. On the completion sheet the trailing speaker exposed `朗读本段` by keyboard and measured 48 by 48 CSS pixels at widths of 1320 and 430 pixels. Enter selected the exact pinned portion and returned eSpeak NG WAVs for sentences 0 and 1 in order. The completed checkpoint stayed identical after playback. The Web overview also showed the summary speaker tooltip on hover while the previously focused article speaker retained focus. A new keyboard traversal restored the article speaker tooltip.

| Frontend | Widescreen | Portrait |
| --- | --- | --- |
| Web | [Completed range](web-portion-speaker-wide.png) | [Completed range](web-portion-speaker-portrait.png) |
| Flutter | [Completed range](flutter-portion-speaker-wide.png) | [Completed range](flutter-portion-speaker-portrait.png) |

The opt-in Rust daemon test `native_speech_uses_exact_source_and_leaves_practice_unchanged` also covers a saved word whose older snapshot lacks the cached word form. The first playable anchor has the written form `み`, while the other source uses `海`. The query returns both forms keyed by their exact anchor IDs. Both browser frontends showed `朗读み`, exposed a 48-pixel target, and played the same pinned WAV at both widths. An unavailable anchor contributes no playback form. Both frontends also opened a fresh Favorites list when the engine omitted the empty level-options field. [Web saved word](web-saved-speaker-wide.png) · [Flutter saved word](flutter-saved-speaker-portrait.png)

### Discover preview summary speech

The `--discover-summary` smoke test used both native Linux frontends. The previews for *I Am a Cat* and the Irodori greetings supplied their respective packaged summary clips to the player. Switching results, filtering out the visible result, and switching to portrait stopped the recording. A work without an editorial summary stayed available for portion planning. The practice session list stayed unchanged. [Web widescreen](web-discover-wide.png) · [Flutter widescreen](flutter-discover-wide.png)

With starter pack revision 30, the test held the preview for *I Am a Cat* until keyboard focus reached Start practice. Both frontends kept that action focused when the summary and speaker appeared. Enter opened the article overview, and keyboard Back returned to the same preview action. The original Web build moved focus to the speaker at the point where the regression now checks it. Both clients also passed the portrait return, source filter and playback checks with only the loopback interface available.

Through the loopback launcher, Chromium decoded each recording and advanced its media clock with audio output muted. A successful response held until after selecting the second article produced no stale playback. The local Linux voice also synthesized the Korean library dialogue's editorial summary when its pack supplied no recording.

### Discover passage length and typing time

The native `--discover-summary` checks also verify the Discover list's character count and typing estimate for the opening of *I Am a Cat* in portrait and widescreen and for *The Cat Office* in widescreen. The estimate for a long work is shown in hours. Opening a preview keeps the same counts and leaves practice sessions untouched. The engine regression verifies that editing a local article changes the revision used for its list counts and that the estimate matches the ordinary study-time calculation.

| Frontend | Portrait | Widescreen |
| --- | --- | --- |
| Web | [Discover list](web-discover-length-portrait.png) | [Discover list and preview](web-discover-wide.png) |
| Flutter | [Discover list](flutter-discover-length-portrait.png) | [Discover list and preview](flutter-discover-wide.png) |

### Discover cards and source filter

The native `--discover-summary` checks verify two results in the same widescreen row, the pinned opening on the card and reflow into the portrait list. Selecting a wide card opens its preview, and selecting it again closes the preview. Selecting Aozora Bunko in the source chooser displays both bundled editions and stops the summary of a hidden result. Reopening and closing the chooser keeps the current search. The engine regression compares the card opening with the same revision's preview and verifies that browsing leaves practice sessions untouched.

| Frontend | Widescreen results | Source chooser |
| --- | --- | --- |
| Web | [Card grid](web-discover-grid-wide.png) | [Portrait](web-discover-filter-portrait.png), [widescreen](web-discover-filter-wide.png) |
| Flutter | [Card grid](flutter-discover-grid-wide.png) | [Portrait](flutter-discover-filter-portrait.png), [widescreen](flutter-discover-filter-wide.png) |

### Returning from feed management

In Chromium, both compiled frontends opened the source editor from a list longer than one screen. Save and Cancel restored the edited row, list position and keyboard focus. A rejected non-HTTPS address kept both edited field values. Returning to Discover reopened the chooser at its previous scroll position with the search and renamed source selected by ID. Disabling that source restored All Sources while keeping the search.

The loopback `--planning` runs held the local catalog reply while both frontends opened the source chooser. Releasing it added the saved feed and preserved keyboard focus on All Sources. Flutter also reopened the manager's originating chooser while the refresh was held and closed it with a single Escape. Separate 430- and 1320-pixel runs exercised the Japanese Wikipedia entry, switching to Korean before releasing the older Japanese response, and opening the Korean KBS entry in the current catalog.

| Screen | Web | Flutter |
| --- | --- | --- |
| Feed management | [Widescreen](web-feed-manager-wide.png), [portrait](web-feed-manager-portrait.png) | [Widescreen](flutter-feed-manager-wide.png), [portrait](flutter-feed-manager-portrait.png) |
| Feed editor | [Widescreen](web-feed-editor-wide.png), [portrait](web-feed-editor-portrait.png) | [Widescreen](flutter-feed-editor-wide.png), [portrait](flutter-feed-editor-portrait.png) |
| Returned to the source chooser | [Widescreen](web-feed-filter-return-wide.png), [portrait](web-feed-filter-return-portrait.png) | [Widescreen](flutter-feed-filter-return-wide.png), [portrait](flutter-feed-filter-return-portrait.png) |

### Filtering custom imports

In Linux Chromium at 1320 and 430 pixels wide, both compiled frontends offered one Custom imports source and kept pasted text, Markdown, EPUB and a URL article together. The cards retained their source labels. Cancel kept the selected filter. A deterministic HTTPS fixture supplied the URL article and a separate feed article, which remained under its publisher. After removing the URL copy, the same address focused Download offline copy under Custom imports. Recovery fetched its body once. Submitting the saved URL opened its overview without another fetch and returning preserved the search and filter. Practice sessions stayed empty. The `--offline-article-copies` check also groups a pasted passage with a retained URL article and verifies failed recovery and changed revisions.

| View | Web | Flutter |
| --- | --- | --- |
| Custom imports option | [Widescreen](web-custom-imports-filter-wide.png) and [portrait](web-custom-imports-filter-portrait.png) | [Widescreen](flutter-custom-imports-filter-wide.png) and [portrait](flutter-custom-imports-filter-portrait.png) |
| Combined results | [Widescreen](web-custom-imports-results-wide.png) and [portrait](web-custom-imports-results-portrait.png) | [Widescreen](flutter-custom-imports-results-wide.png) and [portrait](flutter-custom-imports-results-portrait.png) |
| Removed URL copy | [Widescreen](web-custom-imports-removed-wide.png) and [portrait](web-custom-imports-removed-portrait.png) | [Widescreen](flutter-custom-imports-removed-wide.png) and [portrait](flutter-custom-imports-removed-portrait.png) |

### Offline sentence and word speech

Both Linux 0.1.4 packages from `f85c12e` used the installed eSpeak NG 1.52.0 voice for an imported Japanese passage. The native runs gave Web Speech an empty voice list and verified actual WebKitGTK playback for the speakers and `Alt+S` and `Alt+W`. The waveform matched the pinned kana for the current sentence, the current word, the review word and its original sentence. An existing pack clip retained byte-for-byte priority. Leaving the passage discarded a delayed reply, and the engine's availability for a known word and the following sentence stayed intact when another word had an unresolved reading. The native runs also opened a Study response without the optional speech capability field.

The Chrome and Firefox runs played the same local audio through the loopback launcher in Standard Study and Focus Mode using both frontends. Playback advanced the media clock and left the typed checkpoint intact. A separate Flutter check used mixed per-address availability and held real replies across view transitions. A Focus toggle kept the requested clip, and returning from Overview discarded the earlier request. The daemon regression also checked English and Korean synthesis, saved word and sentence anchors, and contextual pronunciation after removing a fallback fixture's packaged Japanese particle clip.

| Screen | Web | Flutter |
| --- | --- | --- |
| Standard Study | [Widescreen](web-local-speech-study-wide.png) | [Widescreen](flutter-local-speech-study-wide.png) |
| Focus lookup in Firefox | [Widescreen](web-local-speech-focus-wide.png) | [Widescreen](flutter-local-speech-focus-wide.png) |
| Review word | [Portrait](web-local-speech-review-word-portrait.png) | [Portrait](flutter-local-speech-review-word-portrait.png) |
| Original sentence | [Portrait](web-local-speech-original-sentence-portrait.png) | [Portrait](flutter-local-speech-original-sentence-portrait.png) |

### Japanese pronunciation in new imports

The Linux daemon imported `高校へ行きます。` with starter pack revision 29 and only loopback networking. Study kept `こうこう` and the `koukou` keys, stored `こーこー` for synthesis, and read the particle `へ` as `え`. The sentence and word requests matched the PCM from direct eSpeak NG synthesis of the saved pronunciations. Reopening the profile and restoring its portable backup preserved the waveform, plan ID, and partial typing checkpoint. A Rust regression covered authored ruby overriding the dictionary pronunciation.

Both compiled frontends resumed that checkpoint in offline Chrome. A test voice intercepted local browser speech after the engine returned a synthesis error. The Study speakers sent `こーこーえいきます。` for the sentence and `こーこー` for the current word.

### Offline passage and summary speech

Both Linux 0.1.4 packages from `739839f` read an imported Japanese passage from start to finish in Overview and Completion Review. The native runs disabled the Web Speech voice list. Playback finished the first WAV before the next request, matched the pinned kana for both sentences, and read the displayed summary from a deterministic local analysis fixture. Changing to the Word tab discarded a withheld passage clip. The practice checkpoint remained unchanged during Overview playback.

The engine test confirmed exact packaged article and summary recordings and rejected a generated-summary request for a different selection. A nonzero accepted Aozora range returned the two selected sentences in order. The cached hierarchical summary of a separate 13-sentence range played after daemon restart with zero new inference. Chrome and Firefox also finished both sentence clips and the generated summary through the loopback binding with each compiled frontend. The Firefox runs used an isolated virtual PulseAudio device.

| Screen | Web | Flutter |
| --- | --- | --- |
| Article Overview | [Widescreen](web-overview-speech-wide.png) | [Widescreen](flutter-overview-speech-wide.png) |
| Completion Review | [Portrait](web-overview-speech-review-portrait.png) | [Portrait](flutter-overview-speech-review-portrait.png) |

## Contextual analysis and lexical relations

The contextual captures use a deterministic local provider on an imported Japanese sentence. Both frontends accepted partial input during generation and reused the sourced grammar note in review. A separate Qwen3 4B run selected the attested Tomoshi sense for `猫` and retained the catalog grammar. The lexical captures use the revision 8 dictionary pack with the KRDict near-synonym, antonym, and listed forms for `검은색`. The table shows Web in Chrome and Flutter in the native Linux window. Both frontends ran in both shells.

| Screen | Web | Flutter |
| --- | --- | --- |
| Contextual sentence analysis | [Widescreen](web-contextual-analysis-wide.png) and [portrait](web-contextual-analysis-portrait.png) | [Widescreen](flutter-contextual-analysis-wide.png) and [portrait](flutter-contextual-analysis-portrait.png) |
| Lexical relations in Word Detail | [Widescreen](web-lexical-relations-wide.png) and [portrait](web-lexical-relations-portrait.png) | [Widescreen](flutter-lexical-relations-wide.png) and [portrait](flutter-lexical-relations-portrait.png) |

Both native frontends also resumed a partially typed passage after slimming its cache. The preparation action restored the current sentence's note and left the following sentence and committed input intact.

### Contextual word notes

The Linux `--word-context` runs import the first sentence of *I Am a Cat* with starter pack revision 27. The original Tomoshi definitions appear while the local test provider is pending. Its validated note for `吾輩` appears beside the selected sense in Study and under its source citation in Word Detail in both layouts. Returning preserves the checkpoint. Typing the word and advancing to `は` removes the preceding word's note from the panel. The engine regression reads the same note after reopening the profile and across an overlapping portion. It also verifies that slimming the cache removes the note and keeps the dictionary meanings available. A separate native upgrade check reads a prior grammar overlay before preparing a current-version word note for the same sentence.

With the AVX2 runner on Linux, Qwen3 4B selected Tomoshi `1606640:1` for `吾輩` and returned a Simplified Chinese note about its first-person use. Qwen2.5 1.5B returned valid empty overlays for the tested Soseki, VOA and Melville excerpts. The standard Qwen3 runner reached the 60-second deadline on the two English excerpts.

| View | Web | Flutter |
| --- | --- | --- |
| Usage note in Standard Study | [Widescreen](web-word-note-study-wide.png) and [portrait](web-word-note-study-portrait.png) | [Widescreen](flutter-word-note-study-wide.png) and [portrait](flutter-word-note-study-portrait.png) |
| Usage note in Word Detail | [Widescreen](web-word-note-detail-wide.png) and [portrait](web-word-note-detail-portrait.png) | [Widescreen](flutter-word-note-detail-wide.png) and [portrait](flutter-word-note-detail-portrait.png) |

### Opening the contextual sense from Study

The Linux `--contextual-sense` check imports the opening sentence of *Moby-Dick* using starter pack revision 27. Before the test provider finishes, View Word opens the first ECDICT sense of `call`, a noun. The open detail keeps that sense as the provider selects the verb `call:2`. After returning to Study, both frontends show the context-selected verb, its classifications and its usage note. Opening View Word again displays that exact entry and the existing note while a new read is held at the bridge. Favoriting the verb saves `call:2` and its dictionary gloss. Returning to Study preserves the checkpoint.

| View | Web | Flutter |
| --- | --- | --- |
| Context-selected verb in Standard Study | [Widescreen](web-contextual-sense-study-wide.png) and [portrait](web-contextual-sense-study-portrait.png) | [Widescreen](flutter-contextual-sense-study-wide.png) and [portrait](flutter-contextual-sense-study-portrait.png) |
| Same sense in Word Detail | [Widescreen](web-contextual-sense-detail-wide.png) and [portrait](web-contextual-sense-detail-portrait.png) | [Widescreen](flutter-contextual-sense-detail-wide.png) and [portrait](flutter-contextual-sense-detail-portrait.png) |

### Review preparation and original occurrences

The `--review-context` native runs opened a completed excerpt of *I Am a Cat* after clearing its derived analysis. Grammar Review selected the second sentence, exposed a retry after a rejected response, and displayed the validated note in place. Word Detail then prepared the first sentence and displayed the matching dictionary sense. The fixture recorded only the three requested attempts, and the saved checkpoint stayed identical. The excerpt and stored classifications remained available before and during generation. [Aozora text](https://www.aozora.gr.jp/cards/000148/card789.html)

While the retried second sentence was pending, the native tests switched selection to the first sentence. The completed note appeared on the second sentence's grammar occurrence. Reopening review from My Practice recovered that note from disk with the first sentence selected. The note stayed visible while the first sentence was being prepared. An engine regression checked sparse read-only results, exact indices across overlapping ranges, separate reference languages, rejected windows and cache cleanup.

On reopening the completed passage, the test bridge rejected the first grammar list read with a transient connection error. Both frontends retried the same list and displayed the saved second-sentence note with the first sentence still selected. The test also held a Chinese cache response until the same revision was open with English selected. The English list received its own empty cache response and stayed free of the earlier note after delivery. The cache reads left the model call trace and practice checkpoint unchanged.

The regression also supplies two grammar entries with the same span and verifies that the preparation action follows the selected entry, including after opening its source in portrait. In the vocabulary filter, は occurs in both sentences and is mistyped only in the second. Both clients select the second sentence for the preview and list it first in Word Detail. Each row shows the article title and the exact source sentence with its は emphasized. The favorite and note actions appear above the source rows. Keyboard Source and Back keep focus on that occurrence. Back from Word Detail restores the focused View Word action under Mistyped Words in widescreen and portrait.

The review also selects は and である within the same first sentence. Each grammar example emphasizes its own span and the widescreen preview follows the selection. Opening the widescreen preview by keyboard and narrowing the window while the source is open returns focus to the corresponding grammar row or word action in portrait. Under Mistyped Words, this round trip uses the は in the second sentence and keeps the matching dictionary sense selected.

Both native frontends use the arrow beside the second of two grammar entries with the same source span. The arrow opens the highlighted original sentence in both layouts. Keyboard Back restores focus to the visible arrow, including when the window narrows while the original sentence is open. The Web run also checks the arrow's position at the same width. The contextual analysis action remains below the selected entry on return from the original sentence.

The same two-sentence excerpt shows direct All, First sentence and Second sentence controls in both layouts. Keyboard selection keeps focus on the chosen control, restricts the grammar cards to its sentence, and updates the widescreen source preview. Selecting a curriculum level assigned only to the second sentence leaves both filters available when the first sentence has no matches. All clears the sentence choice and keeps the curriculum level. The 36-sentence `--review-tabs` excerpt uses a sentence picker.

| View | Web | Flutter |
| --- | --- | --- |
| Grammar Review preparation | [Widescreen](web-review-context-grammar-before-wide.png) and [portrait](web-review-context-grammar-before-portrait.png) | [Widescreen](flutter-review-context-grammar-before-wide.png) and [portrait](flutter-review-context-grammar-before-portrait.png) |
| Grammar Review with the result | [Widescreen](web-review-context-grammar-ready-wide.png) and [portrait](web-review-context-grammar-ready-portrait.png) | [Widescreen](flutter-review-context-grammar-ready-wide.png) and [portrait](flutter-review-context-grammar-ready-portrait.png) |
| Saved grammar note alongside a pending sentence | [Widescreen](web-review-context-grammar-retained-wide.png) and [portrait](web-review-context-grammar-retained-portrait.png) | [Widescreen](flutter-review-context-grammar-retained-wide.png) and [portrait](flutter-review-context-grammar-retained-portrait.png) |
| Saved grammar note after a retried cache read | [Widescreen](web-review-context-grammar-recovered-wide.png) and [portrait](web-review-context-grammar-recovered-portrait.png) | [Widescreen](flutter-review-context-grammar-recovered-wide.png) and [portrait](flutter-review-context-grammar-recovered-portrait.png) |
| Grammar span and focused return to its row | [Widescreen](web-review-context-grammar-highlight-wide.png) and [portrait return](web-review-context-grammar-highlight-portrait.png) | [Widescreen](flutter-review-context-grammar-highlight-wide.png) and [portrait return](flutter-review-context-grammar-highlight-portrait.png) |
| Return to the grammar source arrow | [Widescreen](web-review-grammar-locate-wide.png) and [portrait](web-review-grammar-locate-portrait.png) | [Widescreen](flutter-review-grammar-locate-wide.png) and [portrait](flutter-review-grammar-locate-portrait.png) |
| Second sentence filter | [Widescreen](web-review-grammar-sentence-filter-wide.png) and [portrait](web-review-grammar-sentence-filter-portrait.png) | [Widescreen](flutter-review-grammar-sentence-filter-wide.png) and [portrait](flutter-review-grammar-sentence-filter-portrait.png) |
| Mistyped word span and focused return to its row | [Widescreen](web-review-context-word-highlight-wide.png) and [portrait return](web-review-context-word-highlight-portrait.png) | [Widescreen](flutter-review-context-word-highlight-wide.png) and [portrait return](flutter-review-context-word-highlight-portrait.png) |
| Word Detail preparation | [Widescreen](web-review-context-word-before-wide.png) and [portrait](web-review-context-word-before-portrait.png) | [Widescreen](flutter-review-context-word-before-wide.png) and [portrait](flutter-review-context-word-before-portrait.png) |
| Word Detail with the result | [Widescreen](web-review-context-word-ready-wide.png) and [portrait](web-review-context-word-ready-portrait.png) | [Widescreen](flutter-review-context-word-ready-wide.png) and [portrait](flutter-review-context-word-ready-portrait.png) |
| Word Detail with two exact source occurrences | [Widescreen](web-review-context-word-sources-wide.png) and [portrait](web-review-context-word-sources-portrait.png) | [Widescreen](flutter-review-context-word-sources-wide.png) and [portrait](flutter-review-context-word-sources-portrait.png) |
| Original sentence for the mistyped occurrence | [Widescreen](web-review-context-mistyped-source-wide.png) and [portrait](web-review-context-mistyped-source-portrait.png) | [Widescreen](flutter-review-context-mistyped-source-wide.png) and [portrait](flutter-review-context-mistyped-source-portrait.png) |

| Screen | Web | Flutter |
| --- | --- | --- |
| Explicit sentence reanalysis | [Prepare on widescreen](web-contextual-recovery-wide.png) and [result in portrait](web-contextual-recovery-portrait.png) | [Prepare on widescreen](flutter-contextual-recovery-wide.png) and [result in portrait](flutter-contextual-recovery-portrait.png) |

### Passage review tab positions

The native `--review-tabs` runs open a 36-sentence excerpt of *I Am a Cat* from Earlier Practice. The three controls stay visible while the excerpt, vocabulary, or grammar scrolls. Keyboard activation keeps focus on the chosen control. Each tab starts at the top on its first visit. On return, at least two visible entries in each tab are within three pixels of their saved positions. Back restores focus to the same archived row, and both the archived and current checkpoints retain their saved state.

In widescreen, the word and grammar captures show a later selection with its original sentence still visible below the tabs. Opening the original sentence by keyboard focuses the selected source. Back restores focus to the preview action and at least two rows return to their previous positions within three pixels. The grammar preview also opens and returns to the same selection by pointer.

With starter pack revision 19, both native frontends activate the Noun shortcut by keyboard in portrait and widescreen. The part-of-speech selector displays the same choice. Opening a word through its detail arrow and returning preserves the filter and restores focus to that arrow. The shortcut stays active when the Mistyped Words filter gives an empty result, and choosing All restores the full vocabulary.

The exact RC7 Web and Flutter Debian packages repeated the archived Review check with starter r33 under WebKitGTK. Both retained the independent tab positions, pinned original sentences and current and archived checkpoints. Their report is in `app/.artifacts/native-study-review-rc7-20261209/`.

| View | Web | Flutter |
| --- | --- | --- |
| Article | [Widescreen](web-review-tabs-article-wide.png) and [portrait](web-review-tabs-article-portrait.png) | [Widescreen](flutter-review-tabs-article-wide.png) and [portrait](flutter-review-tabs-article-portrait.png) |
| Vocabulary | [Widescreen](web-review-tabs-word-wide.png) and [portrait](web-review-tabs-word-portrait.png) | [Widescreen](flutter-review-tabs-word-wide.png) and [portrait](flutter-review-tabs-word-portrait.png) |
| Noun filter | [Widescreen](web-review-nouns-wide.png) and [portrait](web-review-nouns-portrait.png) | [Widescreen](flutter-review-nouns-wide.png) and [portrait](flutter-review-nouns-portrait.png) |
| Grammar | [Widescreen](web-review-tabs-grammar-wide.png) and [portrait](web-review-tabs-grammar-portrait.png) | [Widescreen](flutter-review-tabs-grammar-wide.png) and [portrait](flutter-review-tabs-grammar-portrait.png) |

### Unfamiliar word control during personal evidence loading

On the exact RC8 native Web package, the delayed real `getPersonalItem` reply replaced the portrait Word Detail controls and moved the enabled unfamiliar button by 101 pixels. Releasing the native pointer at the same coordinate left the mark set and sent no `setReviewUnfamiliar` write. The first ordinary smoke failure and an independent split-pointer trace are retained in the RC8 evidence.

A post-RC8 native Web diagnostic build updated the personal fragments while retaining the original unfamiliar button. At 390 × 740 and 1320 × 880, the held reply still changed the layout. The pointer release reached the same control and wrote `unfamiliar=false` exactly once for the pinned `猫` occurrence. An early capture attempt could still generate a write after dragging outside. The final 390-pixel replay canceled that release and retained the mark. The same final diagnostic passed the inflected and archived Word Detail metadata check, and the scoped personal record refresh passed the native notes and favorites check. Build identity, raw event traces, hashes and captures are in `app/.artifacts/review-unfamiliar-race-r33-20261209/`.

### Vocabulary without a matching definition

The native `--unresolved-review` runs import the opening line of *Moby-Dick* twice. A mistype on the second occurrence of `Ishmael` brings the grouped row into Mistyped Words, with that occurrence first in Word Detail. Both clients show the unavailable definition, favorite the form, open and return from the original sentence by keyboard, and find the same group under Unfamiliar Words after marking it. Practice progress stays intact. The engine regression reopens the profile with the favorite, note, two source anchors, and familiarity mark. It also checks that the same spelling in a different article has a separate identity.

| Frontend | Word Detail |
| --- | --- |
| Web | [Widescreen](web-unresolved-word-wide.png) and [portrait](web-unresolved-word-portrait.png) |
| Flutter | [Widescreen](flutter-unresolved-word-wide.png) and [portrait](flutter-unresolved-word-portrait.png) |

The same runs open Language Elements from review in both widths. A separate studied import repeats the opening line three times. Studied articles shows both `Ishmael` rows with their respective source titles and revisions. Selecting the second import keeps the chosen row visible and opens its source links. Keyboard Back restores focus and the scroll position of the originating link. The engine regression checks the article and studied scope results, original identities, and omission under the noun filter.

| Frontend | Studied articles |
| --- | --- |
| Web | [Widescreen](web-unresolved-elements-wide.png) and [portrait](web-unresolved-elements-portrait.png) |
| Flutter | [Widescreen](flutter-unresolved-elements-wide.png) and [portrait](flutter-unresolved-elements-portrait.png) |

### Sentence analysis notifications

The Linux x86-64 packages from `fffe97b` and both browser builds used starter pack revision 13 with only a loopback interface. A gated local provider held back the contextual result for もし in an imported excerpt of *I Am a Cat*. Both frontends showed the catalog explanation and preparation status, accepted the partial key `m`, and waited without rereading the pending sentence during the same notification request. After changing the reference from Chinese to English, both clients waited for the English job, ignored delivery of the Chinese result, and displayed the English note with the typing cursor intact. The native windows, Chrome and Firefox each exercised wide and portrait layouts. Browser logs confirmed that sentence waits used the authenticated WebSocket. [Original article](https://www.aozora.gr.jp/cards/000148/card789.html)

Both native clients also used real CTranslate2 output in the bilingual work preview and Study. The notification for each observed result led to the matching row and model attribution. The daemon regression confirmed that practice input and a matching wait finish while a wait for an unrelated job remains open. It also confirmed reset after daemon restart and reuse of cached translations. In a separate loopback-only test, Qwen3 4B produced a Simplified Chinese note for もし after 26.74 seconds. The exact-job notification arrived after eight bounded timeouts, and the daemon returned the same note and source span after restarting.

| Screen | Web | Flutter |
| --- | --- | --- |
| Grammar preparation with base evidence | [Widescreen](web-sentence-events-grammar-pending-wide.png) | [Widescreen](flutter-sentence-events-grammar-pending-wide.png) |
| Contextual note after changing reference | [Portrait](web-sentence-events-grammar-ready-portrait.png) | [Widescreen](flutter-sentence-events-grammar-ready-wide.png) |
| Sentence-aligned offline translation | [Widescreen](web-sentence-events-translation-wide.png) | [Widescreen](flutter-sentence-events-translation-wide.png) |

## Korean dictionary grades

Both frontends completed an imported four-word Korean passage and filtered the resulting vocabulary by each of the four KRDict grades. The wide captures show the intermediate filter with `가난`. The portrait captures retain the explicitly ungraded entry `가늘어지다`. The runs used the revision 9 expanded pack in the native Linux windows and in Chrome.

| Screen | Web | Flutter |
| --- | --- | --- |
| Vocabulary review | [Widescreen](web-korean-grade-wide.png) and [portrait](web-korean-grade-portrait.png) | [Widescreen](flutter-korean-grade-wide.png) and [portrait](flutter-korean-grade-portrait.png) |

## Immediate typing feedback

The browser test withheld the first input request before it reached the engine. Both frontends painted the accepted `n` and underlined the upcoming `e` in `neko` in Focus Mode, including after changing the viewport width. The engine checkpoint stayed at the previous state until the request was released. The replay tests also verified error feedback, queued retry and skip, and recovery from a checkpoint changed by a second writer.

| Frontend | Widescreen | Portrait |
| --- | --- | --- |
| Web | [Pending input](web-instant-typing-wide.png) | [Pending input](web-instant-typing-portrait.png) |
| Flutter | [Pending input](flutter-instant-typing-wide.png) | [Pending input](flutter-instant-typing-portrait.png) |

### Mistyped-word feedback

The native `--reading-layout` check held a practice save before it reached the engine with `n` already accepted in `neko`. Web and Flutter showed the red tint in widescreen Standard Study and portrait Focus Mode. The normal highlight returned while the save was held. Releasing the save recorded one error and preserved the same session, sentence, word and prefix. The reply left the expired tint clear.

| Mode | Web | Flutter |
| --- | --- | --- |
| Widescreen Standard Study | [Rejected input](web-mistyped-word-wide.png) | [Rejected input](flutter-mistyped-word-wide.png) |
| Portrait Focus Mode | [Rejected input](web-mistyped-word-focus-portrait.png) | [Rejected input](flutter-mistyped-word-focus-portrait.png) |

### Roadmap Fuji sentence

The exact RC11 Web and Flutter Chrome archives imported the one sentence printed in the Phase 1 criterion into fresh offline profiles. Both frontends displayed the pinned kana readings for `世界`, `雪`, `富士山` and `有名` at viewport widths 430 and 1,320. The first two real Roman keys activated `世界`. Alt+S played the same 2.826-second local WAV in all four runs. Playback left the partial cursor unchanged. Paced input then completed all 38 planned keys in the same session with zero errors. The completion screens show 100 percent accuracy, 18 characters, 10 words and one completed sentence alongside elapsed time and pace. [Exact sentence and acceptance criterion](../../design/product/roadmap.md#phase-1-responsive-typing-core--enginebridge-skeleton-mvp) · Four replay logs and captures (`app/.artifacts/rc11-fuji-sentence-20261210/VERIFICATION.md`)

The complete publisher article and its physical Android portrait check remain open.

## Keeping the typing target in view

Linux Chromium opened a saved excerpt of *I Am a Cat* through Continue in both compiled frontends at 1320 and 430 pixels wide. The resumed target was visible in Standard Study. After scrolling away, the final key of a sentence revealed `吾輩` and its full `wagahai` hint while the save was still held before the engine. The portrait navigation rail stayed below the target. A second manual scroll stayed in place after the matching save arrived. Typing in Focus Mode brought the target back into view. Both frontends repeated the checks with VOA Lesson 2 in portrait.

| Mode | Web | Flutter |
| --- | --- | --- |
| Standard Study | [Widescreen](web-caret-standard-wide.png) and [portrait](web-caret-standard-portrait.png) | [Widescreen](flutter-caret-standard-wide.png) and [portrait](flutter-caret-standard-portrait.png) |
| Focus Mode | [Widescreen](web-caret-focus-wide.png) and [portrait](web-caret-focus-portrait.png) | [Widescreen](flutter-caret-focus-wide.png) and [portrait](flutter-caret-focus-portrait.png) |

### Typing spaces after resume

In Linux Chromium at 1320 and 430 pixels wide, both frontends typed the first letter of *Moby-Dick*, paused in My Practice, and resumed the same run. `Space` after `Call` advanced the saved cursor to `me` while Study stayed open. Typing the rest of the excerpt completed the run with both spaces accepted and zero errors. The article revision check repeats the flow for an earlier revision and verifies the keyboard return from its completed review. The Focus Mode check uses `Tab` and `Space` to activate the mode button and verifies that the saved cursor stays in place. Flutter also passed the Japanese IME and shifted Dubeolsik checks.

| View | Web | Flutter |
| --- | --- | --- |
| Next word after the resumed space | [Widescreen](web-resume-space-wide.png) and [portrait](web-resume-space-portrait.png) | [Widescreen](flutter-resume-space-wide.png) and [portrait](flutter-resume-space-portrait.png) |

## Keyboard shortcuts

Both browser frontends were checked in Chromium at 1320 by 880 and 430 by 650 pixels. Tab moved from the populated capture field to Cancel and Save while retaining the chord. Escape left the saved binding intact. A concurrent change to the word playback shortcut made the pending skip shortcut conflict. Both editors retained the chord, exposed the conflict, accepted a different chord, and returned keyboard focus to the edited row after saving. The newly saved skip shortcut preserved the concurrent word playback setting.

| Screen | Web | Flutter |
| --- | --- | --- |
| Keyboard shortcuts | [Widescreen](web-shortcuts-wide.png) and [portrait](web-shortcuts-portrait.png) | [Widescreen](flutter-shortcuts-wide.png) and [portrait](flutter-shortcuts-portrait.png) |
| Capture shortcut | [Widescreen](web-shortcuts-capture-wide.png) and [portrait](web-shortcuts-capture-portrait.png) | [Widescreen](flutter-shortcuts-capture-wide.png) and [portrait](flutter-shortcuts-capture-portrait.png) |

## Focus Mode controls

The `--focus-mode` smoke test exercised both native Linux frontends at both widths with *I Am a Cat*. It completed the first sentence, entered part of the second and verified that the retry button reset that sentence while preserving the run, previous progress and accumulated errors. Both the lookup action and the active word opened the lookup within the sheet. `Alt+W` sent the exact bundled word clip to the audio player. Two presses of `Esc` closed the lookup and restored the Standard Study controls with the same checkpoint and translation visibility. Both frontends passed the same checks through the loopback launcher in Chromium. In Chromium, `Tab` reached the lookup control and Enter opened it at both widths in each frontend.

The native keyboard regression used starter pack revision 17 on both frontends at both widths. `Tab` and Enter reached the mode and lookup controls and the current word. Keyboard activation focused the close control while the definition was held at the engine bridge. Typing another key and releasing the definition kept the control focused. Closing with Enter or `Esc` returned focus to the opener. The next `Esc` selected the mode button in Standard Study. In portrait, Start typing focused the direct-input field and `Tab` retried the sentence. The independent `--input-profile` runs exercised Japanese IME composition and pinned resume.

With starter revision 31, the compiled browser frontends exercised all three Escape levels at widths of 1320 and 430 pixels. With the lookup speaker focused, the first Escape dismissed its tooltip and kept the button focused. The next Escape closed the lookup, and the following Escape restored Standard Study. The partial Japanese input, attempt metrics and translation visibility survived the sequence. Before the fix, the first Escape dismissed the lookup in both frontends.

The post-RC4 Web smoke also moves the real Chromium pointer over the lookup speaker while the typing field has keyboard focus. The RC4 browser frontend bypasses the visible tooltip and leaves the lookup. The rebuilt Web frontend consumes the first Escape at the tooltip, keeps the field focused, and preserves the lookup and the exact partial Japanese checkpoint. The complete `--focus-mode` flow passed at 1320 × 880 and 430 × 920 with the RC4 daemon and starter r33. The keyboard-focused three-step sequence also passed.

| State | Web | Flutter |
| --- | --- | --- |
| Keyboard focus after a definition arrives | [Portrait](web-focus-lookup-keyboard-portrait.png), [widescreen](web-focus-lookup-keyboard-wide.png) | [Portrait](flutter-focus-lookup-keyboard-portrait.png), [widescreen](flutter-focus-lookup-keyboard-wide.png) |

### Pinned Focus Mode header

Linux Chromium exercised both compiled frontends with a nine-sentence excerpt of *I Am a Cat* at 1320, 430 and 320 pixels wide. Scrolling away from the active word kept the title, progress line and exit button visible. A pointer click in widescreen or a touch tap in portrait returned to Standard Study with the same checkpoint. Esc returned keyboard focus to the visible Standard Study mode button. Back in Focus Mode, the next key brought the active word and hint into view below the header while the save was withheld from the engine. The existing Focus smoke test also passed for both frontends in Chromium widescreen and portrait.

| State | Web | Flutter |
| --- | --- | --- |
| Browsing later sentences | [Widescreen](web-focus-pinned-wide.png), [portrait](web-focus-pinned-portrait.png) | [Widescreen](flutter-focus-pinned-wide.png), [portrait](flutter-focus-pinned-portrait.png) |
| Typing returns to the active word | [Widescreen](web-caret-focus-wide.png), [portrait](web-caret-focus-portrait.png) | [Widescreen](flutter-caret-focus-wide.png), [portrait](flutter-caret-focus-portrait.png) |

## Standard Study sentence and portrait panels

The native `--study-panels` runs used starter pack revision 17 with *I Am a Cat*. Widescreen showed the selected sentence in the right inspector. Portrait placed the summary entry above the passage and the sentence, word and grammar tabs immediately below it. Returning from the summary preserved the sentence tab. The source action opened the first sentence in the original article, and Back restored the selected panel and its scroll position. Both frontends preserved the partial `n` in `neko` through the round trip. Continuing to type advanced the panel to the second source sentence and its Chinese translation.

The current-sentence captures use starter pack revision 19 in both native Linux clients. They show the pinned furigana and romaji over the read-only source. In both frontends at both widths, keyboard navigation to the original sentence and back preserved the partially typed word, and typing the remaining keys updated the panel and its translation. Earlier Chromium loopback checks exercised furigana alone, romaji alone and plain source text using the saved display preferences. A forced narrow measure in Web confirmed that 吾 and 輩 kept their aligned reading fragments.

The native `--study-panels` runs collapse and reopen the translation from the keyboard with focus on the same control. The reference chooser marks the current choice, and Tab and printable keys in the chooser leave the practice checkpoint intact. Selecting English, returning to Chinese and dismissing with Escape keep focus on the reference control and preserve the partial `n` in `neko`. The test exercises both clients at 430 and 1320 pixels wide.

Both frontends displayed two component rows for 吾輩, hid the section when typing reached は, and showed the sourced grouping for 猫 while `n` was partially entered. The component table reproduced byte-for-byte from the pinned XML. The revision 27 word panel captures show focus after returning from Word Detail, with the KANJIDIC2 section visible above View Word. Kanji component data and reproduction (`typologue-resources: README.md#kanji-components`)

| View | Web | Flutter |
| --- | --- | --- |
| Current sentence | [Portrait](web-current-sentence-portrait.png), [widescreen](web-current-sentence-wide.png) | [Portrait](flutter-current-sentence-portrait.png), [widescreen](flutter-current-sentence-wide.png) |
| Study reference chooser | [Portrait](web-study-reference-picker-portrait.png), [widescreen](web-study-reference-picker-wide.png) | [Portrait](flutter-study-reference-picker-portrait.png), [widescreen](flutter-study-reference-picker-wide.png) |
| Current word and kanji components | [Portrait](web-study-word-panel-portrait.png), [widescreen](web-study-word-panel-wide.png) | [Portrait](flutter-study-word-panel-portrait.png), [widescreen](flutter-study-word-panel-wide.png) |
| Portrait grammar | [Portrait](web-study-grammar-panel-portrait.png) | [Portrait](flutter-study-grammar-panel-portrait.png) |

### Retrying a failed Study translation

The native `--study-panels` run with starter pack revision 29 imports the opening of *I Am a Cat* and saves `wa` in the first word. A controlled translation failure exposes Retry translation. Keyboard activation sends exactly one explicit request per attempt for sentence 0, the pinned revision and Simplified Chinese. The control gives focus to the pending status and then to the returned translation in both layouts. The saved typing position and error count stay the same.

Rust regressions queue a dedicated-provider retry while the translation worker is paused and retry a failed shared model result for a nonzero-start portion. Ordinary reads retain the failure. Explicit retry coalesces pending work, uses the same sentence address, and reuses a result already committed under that address. An overlapping portion reads the translated sentence from the same cache.

| Failed sentence translation | Web | Flutter |
| --- | --- | --- |
| Retry action | [Portrait](web-study-translation-retry-portrait.png), [widescreen](web-study-translation-retry-wide.png) | [Portrait](flutter-study-translation-retry-portrait.png), [widescreen](flutter-study-translation-retry-wide.png) |

### KANJIDIC2 character reference

The native `--kanji-reference` checks open *I Am a Cat* with the revision 26 starter and expanded packs. They verify that 吾 and 輩 appear in written order, は has no character section, and 猫 shows 11 strokes, ビョウ, ねこ and the English meaning `cat`. Inspecting an earlier word, changing layouts and entering Focus Mode preserve the partial `n` in `neko`. Focus lookup stays compact. A separate accepted portion returns one record for 代 in 代る代る under both Japanese reference languages. [Aozora Bunko edition](https://www.aozora.gr.jp/cards/000148/files/789_14547.html) [KANJIDIC2 source format](https://www.edrdg.org/kanjidic/kanjidic2_dtdh.html)

Both dictionaries contain 13,108 character records that match the pinned source fields. SQLite uses the primary key for the character lookup. Both packs passed integrity and foreign-key checks. They reused the prior audio after comparing the lessons and verifying its existing checksums. Both Linux frontends passed in portrait and widescreen with the starter pack, in widescreen with the expanded pack, and with the previous revision 25 starter pack.

| View | Web | Flutter |
| --- | --- | --- |
| Character reference and visual components | [Portrait](web-kanjidic-portrait.png), [widescreen](web-kanjidic-wide.png) | [Portrait](flutter-kanjidic-portrait.png), [widescreen](flutter-kanjidic-wide.png) |

## Keyboard navigation to the original sentence

The Linux `--study-panels` runs use keyboard traversal and Enter to open the highlighted sentence in *I Am a Cat*. The source sentence receives visible keyboard focus. Back from Article Overview returns focus to `打开课文概览`. Back from the source restores the `定位原句` action and the same scroll position. The same test opens Word Detail from the Study word control and returns to it at both widths. Both frontends keep the partial `n` in `neko` and continue typing from it. The `--review-context` runs also check keyboard focus and return for a sentence occurrence in Word Detail. The `--study-grammar-scroll` runs check the exact grammar source and return to the scrolled card.

With starter pack revision 27, the test waits for the loaded character reference before opening Word Detail. On return both frontends keep the character reference in place. View Word regains focus within two pixels of its original vertical position at 430 and 1320 pixels wide. [Word panel captures](#standard-study-sentence-and-portrait-panels)

The original-sentence screens use a 690 px reading column in widescreen and fit the available space in portrait. The `--study-panels` and `--personal` runs check the visible highlight and the adjacent 48 px speaker. The portrait Favorites check adds enough preceding context to push the sentence below the initial viewport and verifies that opening it scrolls the highlight above the bottom navigation.

| Layout | Web | Flutter |
| --- | --- | --- |
| Portrait | [Keyboard focus on the original sentence](web-source-keyboard-portrait.png) | [Keyboard focus on the original sentence](flutter-source-keyboard-portrait.png) |
| Widescreen | [Keyboard focus on the original sentence](web-source-keyboard-wide.png) | [Keyboard focus on the original sentence](flutter-source-keyboard-wide.png) |

## Scrollable grammar in Standard Study

The exact RC9 native applications passed `--study-grammar-scroll --minimum-study-viewport` on the 360 × 740 desktop content viewport. The fixture holds a generated note, types part of the current word, reveals the active hint and returns to the grammar list to verify the same internal position. It then exposes the source action, opens the original sentence and checks Back before advancing to the next sentence. The first Web driver click had landed behind the bottom navigation. Early Flutter probes measured a clipped semantics heading after the enclosing passage moved. The corrected driver measures a visible heading and scrolls the inner list in smaller increments. The original logs and screenshots and the corrected runs are in `app/.artifacts/native-compact-study-rc9-20261210/`. Mobile, accessibility font scale and orientation changes remain open.

The exact RC7 Web and Flutter Debian packages repeated the held contextual note check in portrait with starter r33. Both retained the visible grammar card when the note arrived, after a typed key saved, and after returning from its original sentence. The next sentence opened at its first grammar card. The harness now accepts immediate Study entry for the imported passage and measures the Flutter card relative to its visible header after navigation. Initial failed assertions, corrected runs and captures are in `app/.artifacts/native-study-review-rc7-20261209/`.

The native `--study-grammar-scroll` runs used starter pack revision 17 with two consecutive sentences from *I Am a Cat*. A gated local fixture held back the contextual explanation for the first grammar card while the learner scrolled to the last card. On both frontends and at both widths, the last card kept its position when the explanation arrived above it, during a practice save, and after returning from its original sentence. Typing through the sentence opened the next sentence's first card. The preparation status stayed below the independently scrolling list. Both frontends also passed `--study-panels` and `--passage-analysis`. Source excerpt (`typologue-resources: language-packs/definitions/ja/corpus/soseki-i-am-a-cat.txt`)

| State | Web | Flutter |
| --- | --- | --- |
| Analysis pending | [Portrait](web-study-grammar-scroll-pending-portrait.png), [widescreen](web-study-grammar-scroll-pending-wide.png) | [Portrait](flutter-study-grammar-scroll-pending-portrait.png), [widescreen](flutter-study-grammar-scroll-pending-wide.png) |
| Analysis ready | [Portrait](web-study-grammar-scroll-ready-portrait.png), [widescreen](web-study-grammar-scroll-ready-wide.png) | [Portrait](flutter-study-grammar-scroll-ready-portrait.png), [widescreen](flutter-study-grammar-scroll-ready-wide.png) |

### Standard Study at 200 percent browser zoom

Both exact RC9 browser frontends used actual Chrome tab zoom from 100% to 200% via the browser zoom API. The 640 × 1290 screenshot then represented a 320 × 645 CSS viewport, with 312 CSS pixels of content in Web after the vertical scrollbar. Both used keyboard traversal to reach the sentence, word and grammar tabs and the Focus control. Flutter used PageDown before tabbing to the offscreen inspector row and the word detail action. Both retained the original `wag` checkpoint and advanced it to `waga` at zero errors. A separate control reproduced the default plain Tab sentence retry from the typing target.

The exact RC9 Web focused the final grammar locator 12.48 CSS pixels beneath the top of the fixed bottom rail. PageDown could expose that same control. A private Vite rebuild of the new Web UI with the exact RC9 engine and starter r34 rendered it 55.52 CSS pixels above the rail on native Tab. Enter opened the exact `である` occurrence. Back restored the same focused locator at the same bounds. The root used 68px bottom scroll padding in narrow Standard Study and default padding in the source, Focus and 1320 CSS pixel Standard Study views. The checks and captures are in `app/.artifacts/rc9-study-real-zoom-20261210/` and `app/.artifacts/standard-study-rail-focus-20261210/rc9-browser-check/`. OS text scaling and mobile hardware remain open.

## Japanese reading groups

The native `--reading-layout` runs used starter pack revision 17. Both frontends show all of `neko` below 猫 with `n` accepted and `e` underlined, including portrait Standard Study and Focus Mode. At a forced 24-pixel measure, the Web test checks that the written group and the hint scroll independently, with the final `o` visible. Both frontends keep `sen` accepted in `sennpai` through resize, Focus Mode, and reopening practice. The Web forced-measure capture shows `先 / せん / se n` and `輩 / ぱい / pa i` with the second `n` underlined. A constrained Flutter widget harness checks the same verified reading fragments, a stable centered `neko` through successive input, and independent scrolling of 今日 and its input when both exceed the available width.

Both frontends also passed with revision 27. The fixture follows the My Practice action into Study when it opens directly, and starts practice from the overview when it opens there.

### Passage caret

Both native `--reading-layout` runs with starter pack revision 28 kept the caret at 猫 through portrait resize and switching to Focus Mode, with the partial `n` still accepted. The Web check observed the same-line slide from 吾輩 to は and immediate placement under reduced motion. Forcing the passage width to split 吾輩 and 先輩 kept one visible caret at their final fragments. The Flutter widget checks sampled the painted caret during forward movement, rapid input, line wraps, backward retry, layout changes and reduced motion. They also checked the final fragment and the clipped marker inside an oversized reading group.

Both native `--focus-mode` runs passed at portrait and widescreen widths with the same revision, including retry, lookup and return to Standard Study.

| Screen | Web | Flutter |
| --- | --- | --- |
| Standard Study, 猫 | [Portrait](web-reading-neko-portrait.png), [widescreen](web-reading-neko-wide.png) | [Portrait](flutter-reading-neko-portrait.png), [widescreen](flutter-reading-neko-wide.png) |
| Focus Mode, 猫 | [Portrait](web-reading-neko-focus-portrait.png) | [Portrait](flutter-reading-neko-focus-portrait.png) |
| Standard Study, 先輩 | [Widescreen](web-reading-senpai-wide.png) | [Widescreen](flutter-reading-senpai-wide.png) |
| Focus Mode, 先輩 | [Portrait](web-reading-senpai-focus-portrait.png) | [Portrait](flutter-reading-senpai-focus-portrait.png) |
| Forced passage measure, 先輩 | [Widescreen](web-reading-senpai-forced-wide.png) | Widget harness |

### Japanese readings in Overview and Review

The native `--readonly-readings` check imports an EPUB excerpt from the opening chapter of *I Am a Cat*. Both Linux clients display the pinned readings こんにち and となり over 今日 and 隣家, with `konnichi` and `tonari` in the romaji layer. Opening the overview from My Practice creates no practice session. Opening it during Study and returning keeps the partial `kon` input at 今日. Passage Review retains both readings and marks 今日 as the exact skipped unit. Disabling both reading layers keeps the original text, its skip status, and the saved checkpoint. Verified Aozora text (`typologue-resources: language-packs/definitions/ja/corpus/soseki-i-am-a-cat.txt`)

The native `--portion-coverage` regression checks the same skip anchors in the completed portion excerpt, Passage Review, and archived review. The article tab keeps its own scroll position when switching between passage, vocabulary, and grammar.

| Screen | Web | Flutter |
| --- | --- | --- |
| Article Overview | [Portrait](web-readonly-readings-overview-portrait.png), [widescreen](web-readonly-readings-overview-wide.png) | [Portrait](flutter-readonly-readings-overview-portrait.png), [widescreen](flutter-readonly-readings-overview-wide.png) |
| Passage Review with skipped 今日 | [Portrait](web-readonly-readings-review-portrait.png), [widescreen](web-readonly-readings-review-wide.png) | [Portrait](flutter-readonly-readings-review-portrait.png), [widescreen](flutter-readonly-readings-review-wide.png) |

## Dark appearance

Both Linux debug frontends passed appearance switching, persistence across reload, and preservation of partially typed romaji through Focus and subsequent appearance changes. These captures use 1320 by 880 and 450 by 820 pixel windows.

| Screen | Web | Flutter |
| --- | --- | --- |
| Appearance settings | [Widescreen](web-dark-settings-wide.png) and [portrait](web-dark-settings-portrait.png) | [Widescreen](flutter-dark-settings-wide.png) and [portrait](flutter-dark-settings-portrait.png) |
| Standard Study | [Widescreen](web-dark-study-wide.png) and [portrait](web-dark-study-portrait.png) | [Widescreen](flutter-dark-study-wide.png) and [portrait](flutter-dark-study-portrait.png) |
| Focus Mode | [Portrait](web-dark-focus-portrait.png) | [Portrait](flutter-dark-focus-portrait.png) |
| Shortcut capture | [Widescreen](web-dark-dialog-wide.png) | [Widescreen](flutter-dark-dialog-wide.png) |

## Native English and Korean Settings

The exact Linux RC2 Web and Flutter Debian packages ran with their native Tauri bridge and WebKitGTK 2.54.3 in isolated profiles. Both passed 04c and 04r at 1320 × 880 and 430 × 820. English IPA persisted independently without switching the current Japanese study language. Korean offered only the common typing controls and saved the illustrated Japanese then English reference pair through the Settings editor. The check also verified reference cancellation, shared typing statistics and keyboard focus on return from Article Analysis.

In RC2 the Web switches appear as square checkboxes, and the IPA group uses the generic reading heading in both clients. Portrait records include both the initial frame and a lower scroll position. The Korean reference pair in the screenshots was explicitly selected. New profiles inherit their initial reference pair.

| Client | English wide | English portrait | Korean wide | Korean portrait |
| --- | --- | --- | --- | --- |
| Web | [Wide](web-rc2-settings-en-wide.png) | [Portrait](web-rc2-settings-en-portrait.png), [lower controls](web-rc2-settings-en-portrait-lower.png) | [Wide](web-rc2-settings-ko-wide.png) | [Portrait](web-rc2-settings-ko-portrait.png), [lower controls](web-rc2-settings-ko-portrait-lower.png) |
| Flutter | [Wide](flutter-rc2-settings-en-wide.png) | [Portrait](flutter-rc2-settings-en-portrait.png), [lower controls](flutter-rc2-settings-en-portrait-lower.png) | [Wide](flutter-rc2-settings-ko-wide.png) | [Portrait](flutter-rc2-settings-ko-portrait.png), [lower controls](flutter-rc2-settings-ko-portrait-lower.png) |

### Language sections and switches in the draft

The compiled Web and Flutter frontends ran in Chrome 158 against the local daemon and starter revision 31 at 1320 × 880 and 430 × 820. Both display separate Japanese and English options in both interface languages. Daily Study and Article Analysis remain independent, and Korean retains the common typing controls. Keyboard return restores Daily Study in portrait and Article Analysis in wide view. Toggling IPA changes only the English profile. Switching Japanese input modes preserves the appropriate lenient matching behavior.

The new Web switch rows measure 54–55 pixels tall, with 42 × 26 pixel tracks. The visible border measures 7.51:1 against the light card and 8.55:1 against the dark card in both states. Dark thumb contrast against the track measures 5.96:1 on and 7.98:1 off. These earlier Settings captures show the original Typing Statistics row.

#### Typing Statistics beside the General Typing heading

Both post-RC4 frontends put the 48-pixel Typing Statistics action beside the General Typing title, matching the Japanese, English and Korean settings wireframes. Chrome 158 verified the action in all three profiles at 1320 × 880 and 430 × 820 with the local daemon. The test opens the page with Enter, verifies focus on Back, and returns to the original profile, focus and scroll position. A separate cold Flutter check opens Japanese Settings at 430 × 820 with the action completely below the viewport. Tab from the initial focus brings it into view without pointer scrolling. Enter opens the statistics page, and Back restores the visible action and scroll position. The portrait Flutter capture shows that keyboard state. Native accessibility and physical inputs remain to be verified.

| Frontend | Wide | Portrait |
| --- | --- | --- |
| Web | [Heading action](web-typing-statistics-heading-wide.png) | [Heading action](web-typing-statistics-heading-portrait.png) |
| Flutter | [Heading action](flutter-typing-statistics-heading-wide.png) | [Heading action](flutter-typing-statistics-heading-portrait.png) |

| Learning profile | Web | Flutter |
| --- | --- | --- |
| Japanese | [Wide](web-draft-settings-ja-wide.png), [portrait](web-draft-settings-ja-portrait.png) | [Wide](flutter-draft-settings-ja-wide.png), [portrait](flutter-draft-settings-ja-portrait.png) |
| English | [Wide](web-draft-settings-en-wide.png), [portrait](web-draft-settings-en-portrait.png), [dark wide](web-draft-settings-en-wide-dark.png) | [Wide](flutter-draft-settings-en-wide.png), [portrait](flutter-draft-settings-en-portrait.png) |
| Korean | [Wide](web-draft-settings-ko-wide.png), [portrait](web-draft-settings-ko-portrait.png) | [Wide](flutter-draft-settings-ko-wide.png), [portrait](flutter-draft-settings-ko-portrait.png) |

#### Shared typing and management actions

The draft aligns the language-specific and General Typing headings side by side in Japanese and English widescreen. Learning language, daily target and reference controls precede the shared appearance controls. General Typing contains the shared switches and keyboard shortcuts. The wide Data and Content card groups backup, storage, feeds and resources. Portrait and Korean wide show a single row of three equal-width actions for Article Analysis, Backup and Restore, and Storage Management, with feed and resource links below.

Chrome 158 exercised both compiled frontends with the real daemon and starter r33 across all three profiles at 1320 × 880 and 430 × 820. The English interface also fit at 320 × 740. All 36 keyboard round trips into Article Analysis, Backup and Storage preserved the current profile, focused Back on entry, and restored the original action and scroll position within the measured pixel. The round trips cover navigation without opening system file dialogs or changing stored data. Japanese and English widescreen also show the existing overview, grammar and words switches next to Data and Content. Chromium measured their aligned groups and tested 12 persisted switch writes per frontend. Turning all three off on the parent and on from the dedicated page kept both surfaces synchronized. The opposite sequence and a browser reload preserved the shared values across Japanese, English and Korean. The compact and Korean wide Settings open the same dedicated page with keyboard position restored. Physical-device accessibility remains open.

| Frontend | Wide | Portrait |
| --- | --- | --- |
| Web | [Management actions](web-settings-management-wide.png) | [Management actions](web-settings-management-portrait.png) |
| Flutter | [Management actions](flutter-settings-management-wide.png) | [Management actions](flutter-settings-management-portrait.png) |

#### Learning language, daily target and reference entries

Portrait Settings places the daily target and reference languages in a pair of equal-height cards below the chooser. At wide size, all three entries align in a single row. Both frontends checked Japanese, English and Korean at 430 × 820 and 1320 × 880 in Chromium with the r33 daemon. The English interface also fit at 320 × 740 with wrapped labels. Closing the chooser with Escape restores its focus, including the Flutter button’s same measured position. Keyboard entry and Back restore the daily target and references openers and the current learning profile in both layouts. [Web portrait](web-settings-top-portrait.png) · [Flutter portrait](flutter-settings-top-portrait.png)

## Article cache actions

Both Linux debug frontends passed `--cache-actions` with a deterministic local test provider and the opening excerpt of *I Am a Cat*. The test trims and clears the stored analysis, captures the rebuild with one of two sentences prepared, and checks the completed overview and eligible contextual results through the ordinary read operations. It also verifies the source text and practice checkpoint after rebuilding.

Both compiled browser frontends replayed the same workflow with the revision-31 starter and the local daemon. After one sentence was reported prepared, the harness rejected one progress query and the first cancellation request before dispatch. Both frontends displayed the failure and kept Cancel available. Cancel then sent the original task ID to the daemon. After the blocked result was released, the committed overview and typing checkpoint remained intact and the second sentence's unfinished contextual result was absent. The previous Web build issued no cancellation after the failed poll.

The engine regression test selects a two-sentence portion of the long work with a nonzero start. It checks the source range, cancellation while a sentence translation is running, recovery from invalid contextual output, and reuse of prior committed results when rebuilding again.

With two saved revisions of an imported *I Am a Cat* excerpt, both compiled frontends show nonzero parse and input-plan amounts in Chromium. Each amount identifies the subset required by the older practice session. The check opens Storage Management, inspects the article breakdown at both widths, opens the scoped cleanup estimate, and resumes the original plan. Rust regressions reconcile the category totals and verify that clearing generated analysis keeps both revisions' parse and plan bytes, while removing an unneeded offline copy drops its cached records.

Rust regressions exercise both cache budgets, aging, and recent-use ordering with small limits. They verify that projection and detail evictions precede index eviction, the reclaimed index advances only its source's cleanup epoch, and a running overview can synthesize with notes it already validated. A profile with more than 64 MiB of disposable cache exports a compact backup and restores its exact practice checkpoint and portable summary.

Idle compaction tests cover a bounded incremental pass, an older database switching to incremental mode, foreground interruption, and a reader postponing WAL truncation. With a five-MiB cache fixture, Chromium showed the open Web and Flutter storage views decrease from 109 MB to 106.9 MB after cleanup and idle maintenance. The same imported text and practice cursor reopened afterward.

An engine regression types and restarts a passage, then reopens the profile and checks that Practice history and notes includes the current checkpoint, archived attempt, and study activity. The three rows in Other local data reconcile with the category total.

The daemon regression reads consecutive storage pages, filters an imported article by category, and retrieves the article and Other local data breakdowns by parent ID. Adding a managed file expires the earlier generation, and the next request receives a refresh result without rows. A loopback server test checks that paged resource rows disable native release actions.

| Screen | Web | Flutter |
| --- | --- | --- |
| Article cache breakdown | [Widescreen](web-article-storage-breakdown-wide.png) and [portrait](web-article-storage-breakdown-portrait.png) | [Widescreen](flutter-article-storage-breakdown-wide.png) and [portrait](flutter-article-storage-breakdown-portrait.png) |
| Trim cache | [Widescreen](web-cache-trim.png) and [portrait](web-cache-trim-portrait.png) | [Widescreen](flutter-cache-trim.png) and [portrait](flutter-cache-trim-portrait.png) |
| Clear analysis | [Widescreen](web-cache-clear.png) and [portrait](web-cache-clear-portrait.png) | [Widescreen](flutter-cache-clear.png) and [portrait](flutter-cache-clear-portrait.png) |
| Rebuild analysis | [Widescreen](web-cache-rebuild.png) and [portrait](web-cache-rebuild-portrait.png) | [Widescreen](flutter-cache-rebuild.png) and [portrait](flutter-cache-rebuild-portrait.png) |

### All-article cache catalog

Chromium ran both compiled frontends against the local daemon with the revision-31 starter and a deterministic analysis provider. The test loaded stored analysis for *I Am a Cat* and *The Cat Office*. The catalog displayed the aggregate amount, each article’s total and its reported components. Cards sit side by side at 1320 pixels and stack within the viewport at 430 pixels. Opening Manage and returning restored keyboard focus to that article’s action.

Canceling the global trim preserved the stored amounts. Confirmed trim kept both summaries, and confirmed clear removed both generated summaries. Both pinned practice cursors and revisions remained available throughout.

| Client | Widescreen | Portrait |
| --- | --- | --- |
| Web | [1320 pixels](web-all-article-cache-wide.png) | [430 pixels](web-all-article-cache-portrait.png) |
| Flutter | [1320 pixels](flutter-all-article-cache-wide.png) | [430 pixels](flutter-all-article-cache-portrait.png) |

## Backup and restore

Both Linux debug frontends passed `--backup` on an isolated X11 display. The native GTK chooser saved a ZIP and a CSV to selected destinations, canceled a save and a restore, and rejected a malformed ZIP. Confirmation restored the saved checkpoint and preferences. The check verified keyboard focus after the chooser, confirmation, and return to Settings, including a resize to portrait while Backup and restore was open.

In Chromium at portrait and widescreen widths, both frontends exported ZIP and CSV through the browser and returned focus to the initiating action. Canceling file selection or the validated confirmation kept the current checkpoint. An injected retryable failure kept the confirmation open and left current study data intact. Retrying restored the saved checkpoint and preferences, kept confirmation active through the library refresh, and returned to the Korean settings profile. The Rust suite verified distinct restore generations across two concurrent engine instances sharing a profile and checked that an older acknowledgement preserved the newer result.

The same Rust binding passed Windows x64 and macOS arm64 cross-checks. The macOS bridge also compiled against AppKit and linked into an arm64 Mach-O probe. Interactive picker verification on Windows and macOS remains open.

| Screen | Web | Flutter |
| --- | --- | --- |
| Backup and restore | [Widescreen](web-backup-wide.png) and [portrait](web-backup-portrait.png) | [Widescreen](flutter-backup-wide.png) and [portrait](flutter-backup-portrait.png) |
| Confirm restore | [Widescreen](web-backup-confirm-wide.png) and [portrait](web-backup-confirm-portrait.png) | [Widescreen](flutter-backup-confirm-wide.png) and [portrait](flutter-backup-confirm-portrait.png) |

### Native article and export dialogs in RC2

On Debian 13 with GTK 3.24.49 and WebKitGTK 2.54.3, both exact RC2 Debian packages opened real host dialogs in 1320 × 880 and 390 × 740 app windows. The dialog used its own 1096 × 822 desktop geometry. The article check used an ordinary app launch with physical X11 input. The export check used the real Tauri save command. On the window-manager-free Xvfb display the export harness restored top-level X11 input focus before reading the focused control.

In Web, GTK selection loaded an EPUB and its second chapter. Cancel from that populated form retained its filename, chapter, position and keyboard focus in both layouts. In Flutter RC2, GTK accepted the EPUB or a TXT path and closed, but the editor remained empty. Cancel from that empty form retained its position and returned keyboard focus to Choose Article File. In Web and Flutter all eight export cancellations created no output and returned to the corresponding ZIP or CSV action.

| Native dialog | Web wide | Web portrait app | Flutter wide | Flutter portrait app |
| --- | --- | --- | --- | --- |
| Article file | [GTK](web-rc2-dialog-02f-wide.png) | [GTK](web-rc2-dialog-02f-portrait.png) | [GTK](flutter-rc2-dialog-02f-wide.png) | [GTK](flutter-rc2-dialog-02f-portrait.png) |
| Export ZIP | [GTK](web-rc2-dialog-04q-wide-zip.png) | [GTK](web-rc2-dialog-04q-portrait-zip.png) | [GTK](flutter-rc2-dialog-04q-wide-zip.png) | [GTK](flutter-rc2-dialog-04q-portrait-zip.png) |
| Export CSV | [GTK](web-rc2-dialog-04q-wide-csv.png) | [GTK](web-rc2-dialog-04q-portrait-csv.png) | [GTK](flutter-rc2-dialog-04q-wide-csv.png) | [GTK](flutter-rc2-dialog-04q-portrait-csv.png) |

### Flutter article file selection after RC2

The draft builds the hidden host input once per editor, keeps it attached while the chooser is active, and removes it on leaving the editor. The file-choice button and EPUB chapter selector are separate accessibility controls.

A host-built Flutter debug binary ran under an ordinary Linux Tauri launch with GTK 3.24.49, WebKitGTK 2.54.3 and starter revision 31. Actual GTK selection accepted EPUB and TXT in independent profiles. From the populated EPUB form, Cancel at 1320 × 880 and 390 × 740 retained the filename, selected chapter and viewport positions. Native keyboard focus returned to Choose Article File. Selecting Import then persisted the second chapter, its author, its path and its body in SQLite.

The Flutter Linux `--article-import-navigation` smoke passed both layouts with the local native engine. The broader Chromium driver timed out at the portrait Discover search field with both the earlier and current compiled Flutter builds. The current Chromium EPUB check and the real native article navigation passed. The compiled Chromium EPUB check also passed both widths with an attached input, a valid second chapter following a malformed-file error, and a separate chooser button after chapter selection. [Web and Flutter article regression setup](#article-import-editor)

| Native state | Evidence |
| --- | --- |
| Wide app | [GTK dialog](flutter-draft-article-picker-wide.png), [form after cancel](flutter-draft-article-picker-wide-after.png) |
| Portrait app | [GTK dialog](flutter-draft-article-picker-portrait.png), [form after cancel](flutter-draft-article-picker-portrait-after.png) |
| TXT selection | [Populated form](flutter-draft-article-picker-txt.png) |

## Language-pack releases

At 390 and 1320 pixels wide, both Linux frontends displayed the recommended Korean starter archive as 12.3 MB and kept it outside the local storage total. The native picker rejected an unrelated language pack, restored focus after canceling, and imported the archive reproduced from starter revision 17. Installation replaced the recommendation with the localized installed card and focused its Manage action. Uninstalling restored the recommendation. Chromium checks also returned focus to the storage details action after resizing between portrait and widescreen. Archive recipe (`typologue-resources: README.md#recommended-korean-starter`)

| Catalog | Web | Flutter |
| --- | --- | --- |
| Recommended pack | [Widescreen](web-recommended-pack-wide.png) and [portrait](web-recommended-pack-portrait.png) | [Widescreen](flutter-recommended-pack-wide.png) and [portrait](flutter-recommended-pack-portrait.png) |

Both Linux frontends used the GTK picker to import a real `.typopack` on an isolated X11 display. The test canceled the picker and the validated preview before installing the pack, then verified that the original archive was retained. Relaunches activated the selected release and returned to the bundled pack. The test canceled and confirmed an inactive release removal while preserving the study checkpoint. The Windows x64 and macOS arm64 shell and test sources cross-checked successfully, including an AppKit bridge link probe for macOS. Interactive validation on those hosts remains open.

The bundled release details show Contents from the installed manifest, with In use and Next launch visible together. The Korean exchange exposes its dictionary and lessons. Its uninstall confirmation identifies the localized release, reports the occupied size and shows that study records are kept. The native keyboard check restored focus to Uninstall on cancel and to the Korean recommendation after removal from the catalog.

The Linux keyboard run returned from the canceled chooser and the validated preview to the catalog's Import resource action. The update preview returned to Import update on the same release. Done restored the catalog action after installation. The preview shows the filename and separate source and estimate rows. The result shows the measured size and original-file status.

In Chromium at 430 and 1320 pixels wide, simulated transfer responses exercised staging cancellation, the publication lock, a failed import, and a retry that installed the release while retaining the original. The compact run restored the catalog scroll position after chooser cancellation. Both clients returned to the same release's Import update action after preview, staging cancellation, and completion.

| Screen | Web | Flutter |
| --- | --- | --- |
| Import preview | [Widescreen](web-resource-import-preview-wide.png) and [portrait](web-resource-import-preview-portrait.png) | [Widescreen](flutter-resource-import-preview-wide.png) and [portrait](flutter-resource-import-preview-portrait.png) |
| Import result | [Widescreen](web-resource-import-result-wide.png) and [portrait](web-resource-import-result-portrait.png) | [Widescreen](flutter-resource-import-result-wide.png) and [portrait](flutter-resource-import-result-portrait.png) |
| Installed pack | [Widescreen](web-resource-language-pack-wide.png) and [portrait](web-resource-language-pack-portrait.png) | [Widescreen](flutter-resource-language-pack-wide.png) and [portrait](flutter-resource-language-pack-portrait.png) |
| Selected release | [Widescreen](web-resource-next-release-wide.png) and [portrait](web-resource-next-release-portrait.png) | [Widescreen](flutter-resource-next-release-wide.png) and [portrait](flutter-resource-next-release-portrait.png) |
| Confirm uninstall | [Widescreen](web-resource-uninstall-wide.png) and [portrait](web-resource-uninstall-portrait.png) | [Widescreen](flutter-resource-uninstall-wide.png) and [portrait](flutter-resource-uninstall-portrait.png) |

### Published expanded r33 from the RC5 installers

Both exact RC5 Debian installers ran in isolated Linux Xvfb with real GTK and installed the independently verified `typologue-expanded-r33.typopack` from its release location. The archive is 844,195,840 bytes and its manifest lists 780 payloads. Restart activated expanded r33. The installed manifest matched the archive and the translation database matched the manifest. The VOA sample then returned the attributed expanded-only Tatoeba entry `493913`. A second restart activated bundled starter. Cancel kept the installed copy, and confirming inactive removal removed it while keeping the original archive.

The two frontends pinned a local article and a bundled lesson with keyboard input `waga` before importing. The local article retained the exact paused session and plan through both activations and removal. While expanded was running, the starter lesson's separately scoped session was unavailable to the active pack. Its SQLite record remained byte-identical and the same paused session was usable after bundled fallback. The exact checksums, picker captures, checkpoint JSON, traces and runner are in `app/.artifacts/pack-archives/r33/native-rc5/`.

### Storage and picker recovery

The compiled Web and Flutter builds ran in Chromium at 420 and 1100 pixels wide with simulated native bridge responses. The first storage request failed, and retry restored the catalog. From the Korean voice details, the picker rejected the first archive. Choose resource file reopened the picker with the same `speechModel` and `ko` restrictions. A successful response opened a preview without the earlier error. Cancel released that preview token and returned to Import update. Canceling from inside the retried picker returned to the same detail. The Web keyboard run focused Back after the successful selection. [Resource import behavior](../../design/product/vision-and-prd.md#332-importing-local-resource-files)

The `--storage-refresh-recovery` scenario loaded actual inventory rows from the local daemon, set the compaction marker in the test reply, and rejected the next scheduled read. The compiled Web and Flutter frontends kept the previous rows and keyboard focus on View storage details. Both exposed the error and Retry. Keyboard activation retrieved a fresh inventory and cleared the error. The earlier Web client continued using the previous rows without presenting a retry.

| Screen | Web | Flutter |
| --- | --- | --- |
| Storage retry | [Widescreen](web-storage-load-failed-wide.png) and [portrait](web-storage-load-failed-portrait.png) | [Widescreen](flutter-storage-load-failed-wide.png) and [portrait](flutter-storage-load-failed-portrait.png) |
| Picker validation failure | [Widescreen](web-resource-retry-wide.png) and [portrait](web-resource-retry-portrait.png) | [Widescreen](flutter-resource-retry-wide.png) and [portrait](flutter-resource-retry-portrait.png) |
| Successful preview | [Widescreen](web-resource-retry-success-wide.png) and [portrait](web-resource-retry-success-portrait.png) | [Widescreen](flutter-resource-retry-success-wide.png) and [portrait](flutter-resource-retry-success-portrait.png) |

## Model receipt lock recovery

The first post-RC5 parallel Rust suite returned `busy` during a receipt probe after the registry transaction had closed. A focused Linux regression retains a duplicate registry descriptor to reproduce the lock lifetime of a concurrent process launch. On the previous source the receipt stayed blocked after the transaction ended. With explicit unlock, the probe still reports a retryable busy response during the transaction, then recovers the exact receipt, leaves the original archive present and records the uncertain trash outcome while the duplicate remains open. The two focused logs are in `app/.artifacts/model-registry-lock-baseline.log` and `app/.artifacts/model-registry-lock-fixed.log`.

## Resource import progress

Both Linux frontends displayed a measured staging percentage while compiling the 47,379-row Korean exchange archive. Each run canceled the wide-screen import before publication, confirmed the staging directory was removed and the original archive was intact, then imported the same file successfully in portrait. The Web run also followed the same cancellation and retry flow with the 76,584,960-byte VITS voice archive. [Voice archive import](web-voice-import-progress-portrait.png)

The compiled Chromium frontends also received a simulated picker preview and a staging reply at 40 percent, followed by a failed progress call. The next successful call showed indeterminate publication and disabled Cancel and Back while the installation result was held. Releasing the result opened the success screen. The previous Web frontend stopped after the failed call. The packaged RC2 tests separately verified the actual native chooser and language-pack installation.

| Screen | Web | Flutter |
| --- | --- | --- |
| Archive staging | [Widescreen](web-resource-progress-wide.png) and [portrait](web-resource-progress-portrait.png) | [Widescreen](flutter-resource-progress-wide.png) and [portrait](flutter-resource-progress-portrait.png) |

Engine regressions cover token isolation, progress offsets, cancellation during preparation, and rejection of cancellation once publication begins. The Android Web APK built and the iOS simulator, Windows x64, and macOS arm64 targets passed cross-checks.

The Linux engine test exercises the mobile private-copy path from a partial copy through preview and installation. The full linked copy and the retained handle report the same archive length and inventory generation. The test also measures staged backup and speech files, skips unrelated cache entries and symlinks, and checks that removing the temporary files releases their charge. Rejected sources, cancellation, and completed installation release the archive bytes. The detached translation test covers the same preview and installation accounting for a model. The Android and iOS arm64 builds pass the Rust shell cross-check.

## Local model, translation, and recordings

The resource details captures use the verified Qwen3 4B companion and the bundled starter language pack. Both Linux frontends checked the weights and runner sizes, the shared translation accounting and link to the model, and that the recording control sends the verified Japanese WAV to playback. The detail screens returned through both the resource catalog and storage overview. Both checks passed again with starter revision 28 after adding the native Windows and macOS companion formats.

Chromium checks at 390 and 1320 pixels wide supplied managed translation and neural voice inventory fixtures through the read-only bridge. Both clients displayed the measured size and the independent next-launch or running status. The voice preview exposed a language-specific control with a 48-logical-pixel target.

| Screen | Web | Flutter |
| --- | --- | --- |
| Local language model | [Widescreen](web-resource-language-model-wide.png) and [portrait](web-resource-language-model-portrait.png) | [Widescreen](flutter-resource-language-model-wide.png) and [portrait](flutter-resource-language-model-portrait.png) |
| Shared translation | [Widescreen](web-resource-translation-model-wide.png) and [portrait](web-resource-translation-model-portrait.png) | [Widescreen](flutter-resource-translation-model-wide.png) and [portrait](flutter-resource-translation-model-portrait.png) |
| Language-pack recordings | [Widescreen](web-resource-voice-pack-wide.png) and [portrait](web-resource-voice-pack-portrait.png) | [Widescreen](flutter-resource-voice-pack-wide.png) and [portrait](flutter-resource-voice-pack-portrait.png) |

### Managed OPUS-MT in the RC5 installers

Both exact RC5 Debian installers used the real GTK picker to import the 83,312,640-byte Japanese-to-English OPUS-MT archive with the retained CTranslate2 and SentencePiece runtime. Both started with the same newly imported `図書館の隣で古い地図を見つけました。` unavailable. Upon restart the Standard Study screen displayed `I found an old map next to the library.` with the dedicated-model provenance. Each frontend made one genuine invocation from the installed fingerprint directory. The following restart reused that result without another call. After deactivation and restart, both the previous request and a new sentence returned unavailable with the original text preserved. The isolated profiles had no shared model.

The selected and running release guards blocked removal. Both clients eventually removed the inactive installation through the UI and retained the original archive. The exact paused `waga` checkpoint, including its session and plan, remained identical in both profiles. The checksums, logs, structured results and screenshots are in `app/.artifacts/candidates/0.1.5-rc.5/linux/verification/managed-provider-r33/`.

### Dedicated sentence translation

Both Linux 0.1.4 packages from `604291e` ran a separately configured INT8 OPUS-MT Japanese-to-English companion with CTranslate2 4.9.2 and SentencePiece 0.2.3. The verification environment had only a loopback interface. Both frontends opened the model from Resources and Storage Management, showed its 83.3 MB runner and model assets, and displayed the dedicated-model attribution in bilingual preview and Standard Study. Chrome and Firefox exercised both compiled frontends through the loopback launcher in the same offline setup. [Original OPUS-MT checkpoint](https://huggingface.co/Helsinki-NLP/opus-mt-ja-en) · Reproduce the companion (`typologue-app: README.md#desktop-dedicated-sentence-translation`)

The engine retained an authored translation when present. The third Soseki sentence in a work preview and the first sentence of an accepted range starting there shared one persisted cache row. Changing the companion identity produced a fresh cached result. In a profile with both runtimes, an eligible dedicated translation took precedence. When the dedicated runner exited with an error, the already configured local instruction model supplied the requested sentence.

Three Japanese-to-English sentences exercised the library setting, a named person and negation, and the quantity of an order. The Linux host used an Intel Core i5-12500H with two inference threads. Latency measures each uncached engine request through the first ready translation, with 40 ms polling. Peak RSS measures the runner process for the translation. File sizes are those reported with the ordinary executables used for the comparison.

| Local provider | Time per uncached sentence | Peak runner RSS | Runtime and model files |
| --- | --- | --- | --- |
| OPUS-MT INT8 with CTranslate2 | 0.45–0.49 s | 534 MiB | 83.3 MB |
| Qwen3 4B with llama.cpp | 5.05–5.58 s | 4.20 GiB | 2.51 GB |

The dedicated output preserved the library, Tanaka's name and the negation, and the three-book quantity. It added the gendered honorific “Mr.” to `さん`. The shared model preserved the first two meanings and rendered the quantity awkwardly as “The book I ordered is three.” Both providers reopened their three cached results in about 0.7 ms after daemon startup.

The Linux daemon imported the tagged English-to-Simplified-Chinese OPUS-MT release from a checksummed archive. After reopening, the desktop companion read the source tag from the fingerprint-named release directory and translated `Please close the door.` as `请关门` with dedicated-model provenance. The source archive remained available and another reopening reused the cached result. [Tagged model format](../../design/architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats)

| Screen | Web | Flutter |
| --- | --- | --- |
| Bilingual portion preview | [Widescreen](web-dedicated-translation-preview-wide.png) | [Widescreen](flutter-dedicated-translation-preview-wide.png) |
| Sentence translation in Standard Study | [Portrait](web-dedicated-translation-study-portrait.png) | [Portrait](flutter-dedicated-translation-study-portrait.png) |
| Dedicated model details | [Portrait](web-dedicated-translation-resource-portrait.png) | [Portrait](flutter-dedicated-translation-resource-portrait.png) |

#### Reopening a cached translation fallback

In an offline Linux daemon profile, a test runner for the configured English-to-Simplified-Chinese dedicated model exited on the first inference request. Qwen2.5 0.5B then translated the imported `The lantern went out.` as `灯笼熄灭了。` with local-model provenance. The first Study request after a daemon restart returned the same ready row. The invocation log still contained one attempt by each runtime. The Rust regression also opened the cached result through the work-preview binding and verified that an existing dedicated result wins when both provider caches contain a translation.

### Managed translation model releases

Both Linux x86-64 desktop packages built from `9070ec6` imported the Japanese-to-English INT8 OPUS-MT model through the native picker with CTranslate2 4.9.2 and SentencePiece 0.2.3 configured locally. The test environment had only a loopback interface. The first release installed 83,297,282 bytes. After reopening, the installed model translated the test sentence with dedicated-model provenance. Archive and runtime setup (`typologue-app: README.md#desktop-dedicated-sentence-translation`)

Both clients opened the same release from Resources and Storage Management. They restored the import receipt after the client missed the engine's committed response and retained the original archives. Updates rejected a different direction. A packaging update of the same weights created a second release. The clients selected each installed version, protected selected and running releases, deactivated the current version, and uninstalled both versions after relaunch released their leases. The Rust tests also cover independent selections for two directions. The loopback test verifies that inspection remains available and native write operations are disabled.

| Screen | Web | Flutter |
| --- | --- | --- |
| Verify archive | [Widescreen](web-managed-translation-archive-preview-wide.png) and [portrait](web-managed-translation-archive-preview-portrait.png) | [Widescreen](flutter-managed-translation-archive-preview-wide.png) and [portrait](flutter-managed-translation-archive-preview-portrait.png) |
| Running model details | [Widescreen](web-managed-translation-running-details-wide.png) and [portrait](web-managed-translation-running-details-portrait.png) | [Widescreen](flutter-managed-translation-running-details-wide.png) and [portrait](flutter-managed-translation-running-details-portrait.png) |
| Confirm uninstall | [Widescreen](web-managed-translation-uninstall-wide.png) and [portrait](web-managed-translation-uninstall-portrait.png) | [Widescreen](flutter-managed-translation-uninstall-wide.png) and [portrait](flutter-managed-translation-uninstall-portrait.png) |

### Desktop translation hosts

In a Linux environment with only loopback networking, the daemon translated a Japanese sentence using the real INT8 OPUS-MT weights. Both the executable companion and the interpreter with the supplied Python script returned the dedicated model result. The storage inventory counted local files, and reopening each profile returned the same SQLite cache entry.

The x86-64 Windows daemon used Windows Python, CTranslate2 4.9.2 and SentencePiece 0.2.3 under Wine with the same model. The test verified translation, dedicated-model provenance, storage totals and cache reuse after reopening. Wine ran the three Windows archive tests for publication, version selection, lease protection, uninstall, invalid input and source replacement. The Windows MSVC Tauri shell and Rust tests type-checked. The Wine harness disabled OpenMP affinity to accommodate Wine's incomplete NUMA API. Windows launcher setup (`typologue-app: README.md#windows-launcher`)

The Apple Silicon macOS Tauri shell and browser daemon cross-built and linked with the shared translation provider. Interactive translation and resource-picker verification on macOS and native Windows desktop systems remains pending.

### System speech resources

Both Linux 0.1.4 packages from `a5bd183` listed the detected eSpeak NG voices next to the language-pack recordings. Resources and Storage Management opened the same detail. English, Japanese, and Korean previews each advanced the WebKitGTK media clock in the installed application. Returning paused the preview, discarded a withheld sample, and restored the previous Resources scroll position. The clients also handled a storage response that omitted the optional system entry.

The daemon matched all three sample waveforms against direct local synthesis and verified that the zero-byte system entry leaves the voice category total equal to its recorded bytes. Chrome and Firefox ran the preview through the loopback server using both compiled frontends. The existing resource-detail smoke check also passed in both Linux packages.

After the desktop system voice change in `ca061bf`, the Tauri shell, Rust engine and native smoke test type-checked on Linux for `aarch64-apple-darwin` and `x86_64-pc-windows-msvc`. The shell checks used Clang for the macOS Objective-C helper and LLVM's resource compiler with a generated Windows icon. The Windows worker passed the PowerShell parser. Linux fixtures exercised each subprocess contract, locale selection, text handling, PCM validation, and timeout behavior. Playback through the installed macOS and Windows system voices still requires the native host smoke test. Desktop system speech (`typologue-app: README.md#desktop-system-speech`)

Both Linux packages from `ca061bf` played the English and Japanese system previews in widescreen and the Korean preview in portrait while offline. Leaving the detail stopped playback and restored the opening resource view. With only the loopback interface available, the daemon also synthesized each imported test sentence and its first word through eSpeak NG.

| Screen | Web | Flutter |
| --- | --- | --- |
| System speech in Resources | [Widescreen](web-system-speech-resources-wide.png) | [Widescreen](flutter-system-speech-resources-wide.png) |
| System speech details | [Widescreen](web-system-speech-detail-wide.png) and [portrait](web-system-speech-detail-portrait.png) | [Widescreen](flutter-system-speech-detail-wide.png) and [portrait](flutter-system-speech-detail-portrait.png) |

### Managed neural voice releases

The Linux x86-64 packages from `0300582` imported a quantized English VITS VCTK voice through the native file picker with Sherpa-ONNX v1.12.20. The test environment had only the loopback interface. The voice occupied 76,575,498 bytes and the source archive was retained. Resources and Storage Management opened the same voice detail. Runtime setup (`typologue-app: README.md#desktop-offline-neural-speech`) · [VCTK model](https://k2-fsa.github.io/sherpa/onnx/tts/pretrained_models/vits.html#vctk-english-multi-speaker-109-speakers)

The sample, a Study sentence and its current word played distinct 22.05 kHz mono PCM through WebKitGTK in both clients. The local runner received the running release's exact model path. Updates required the same language and preserved the voice in use until restart. Both frontends released the old version after relaunch, removed it, deactivated the new release and removed it after another restart. The original Study sentence then played through eSpeak NG. The registry tests cover an archive with a wrong language or checksum and a synthesis probe failure that preserves the previous selection.

| Screen | Web | Flutter |
| --- | --- | --- |
| Voice archive review | [Widescreen](web-neural-voice-archive-wide.png) and [portrait](web-neural-voice-archive-portrait.png) | [Widescreen](flutter-neural-voice-archive-wide.png) and [portrait](flutter-neural-voice-archive-portrait.png) |
| Running voice details | [Widescreen](web-neural-voice-details-wide.png) and [portrait](web-neural-voice-details-portrait.png) | [Widescreen](flutter-neural-voice-details-wide.png) and [portrait](flutter-neural-voice-details-portrait.png) |

### Desktop neural voice hosts

With networking disabled, the Linux engine and the x86-64 Windows engine under Wine imported the same English VCTK voice and update with Sherpa-ONNX v1.12.20. Both verified the selected archive, produced a WAV preview for the exact release, synthesized an imported Study sentence, preserved the running release during update, and removed the old release after reopening. The Windows checks used a Unicode profile path. The prepared Windows executable also received intact Japanese and Korean text and wrote 22.05 kHz mono PCM with the English model. Runtime setup (`typologue-app: README.md#desktop-offline-neural-speech`)

The Apple Silicon macOS application and daemon cross-built and linked the Sherpa-ONNX provider. The universal runtime has Apple Silicon and Intel slices. Interactive verification with the native resource picker and audio playback remains pending on macOS and Windows. A Japanese neural voice with a verified model and frontend remains open.

### Japanese neural voice compatibility and intelligibility

The two evaluated Piper Plus Tsukuyomi exports require additional language, prosody, or speaker inputs beyond the Piper graph interface in Sherpa-ONNX v1.12.20. The CSS10 Japanese epoch 299 export instead exposes the standard Piper input tensors for phoneme IDs, input length, and scales. Its original ONNX SHA-256 is `fbcd0186e04e9eb9014c32d61892b687a9d218e679fb22ecc7819a686cdc2bea`. [Tsukuyomi files](https://huggingface.co/ayousanz/piper-plus-tsukuyomi-chan) · [Pinned CSS10 export](https://huggingface.co/ayousanz/piper-css10-ja/resolve/2546b28de5147f3085c403b68ea3924f64aaf220/css10_ja_full_evaluation/css10_ja_epoch299.onnx)

For the CSS10 probe, the ONNX metadata selected Sherpa's character frontend with automatic blank and boundary insertion off. The tokens table mapped each character at `U+E200 + id` to its original ID. Two unpadded sequences for `吾輩は猫である` differed at the particle's consonant, `w` or `h`. The Linux runner synthesized distinct 22.05 kHz mono waveforms offline. [Publisher's phoneme ID map](https://github.com/ayutaz/piper-plus/blob/d82458143860afd2f6b7ba4502b46b9796231b7c/src/python/piper_train/phonemize/jp_id_map.py)

A second test ran the publisher's contemporary phonemizer on Open JTalk full-context labels for six Japanese samples. Its symbol map matched the export and all input symbols were present. Offline INT8 Whisper tiny in Japanese mode transcribed the Open JTalk control for `よろしくお願いします。` accurately. Its transcript for the CSS10 clip was `と、無しこでら`. All six CSS10 transcripts diverged substantially from their inputs with the publisher's accent markers and with those markers removed. The candidate remains a runtime compatibility result and has no study release. [Publisher's phonemizer](https://github.com/ayutaz/piper-plus/blob/d82458143860afd2f6b7ba4502b46b9796231b7c/src/python/piper_train/phonemize/japanese.py) · [Whisper tiny test model](https://huggingface.co/csukuangfj/sherpa-onnx-whisper-tiny/tree/65176e2deb88badc814a94058666cadccc29b61c)

The Japanese neural resource audition and staged install check now use the pinned `わがはいわねこである。` reading, including the topic particle, from the opening of *I Am a Cat*. A shared check rejects WAV files whose PCM samples are all identical. In an offline Linux application test, a silent staged release failed before voice selection. A deterministic audible fixture installed and received the same pinned sample for its exact-release preview. When the fixture returned constant PCM, preview reported failure. The original English VCTK release still installed and returned a 30,208-byte PCM preview using Sherpa-ONNX v1.12.20.

With Sherpa-ONNX v1.13.2 on Linux, Supertonic 3 INT8 generated 44.1 kHz mono PCM with networking disabled. Whisper recognized the greetings and `名前はまだない` on preset 0. It did not reproduce the pinned opening or the coffee request. Increasing to 16 denoising steps, testing six presets and trying a phrase break did not recover the pinned opening. The converted archive has SHA-256 `82fa96f91c4ef8abaae3a14a3f4153facf88bed821d1f7331cec2700f432c427`. The publisher lists the weights under OpenRAIL-M. [Sherpa-ONNX model](https://k2-fsa.github.io/sherpa/onnx/tts/supertonic.html) · [Publisher model and license](https://huggingface.co/Supertone/supertonic-3)

The Piper Plus v2.1.0 Linux executable with Open JTalk generated audio with the legacy and zs-v1 Tsukuyomi voices and the distinct CSS10 six-language MB-iSTFT export. Its token traces kept the pinned topic particle and geminate. The pinned ONNX Runtime 1.17.1 C API also ran the original zs-v1 graph directly. With every other input fixed, switching the particle from `/wa/` to `/ha/` changed the PCM. Whisper repeatedly diverged on the three voices while recognizing the same Open JTalk greetings. [Piper Plus runtime](https://github.com/ayutaz/piper-plus/releases/tag/v2.1.0) · [Tsukuyomi voice terms](https://huggingface.co/ayousanz/piper-plus-tsukuyomi-chan/resolve/d15064792c4e4f2ffd66c10ecc2fd5a99ff0e16a/releases/zs-v1/NOTICE.md) · [CSS10 six-language export](https://huggingface.co/ayousanz/piper-plus-css10-ja-6lang)

The community Japanese MeloTTS export's tone-aware lexicon did not load under the pinned Sherpa VITS command. A separate probe supplied explicit phoneme and tone tensors to the unmodified model through ONNX Runtime. Whisper recognized `よろしくお願いします` and parts of the pinned opening. It still changed the opening syllables and the coffee request. The exporter uses zero Japanese BERT embeddings. These evaluations used one local recognizer and leave listening acceptance open. [Pinned MeloTTS conversion](https://huggingface.co/MiaoMint/MeloTTS-ONNX/tree/7a50512ba14a067701943e18b6636a6a18e7c69a/onnx_exports/ja)

#### Kokoro Japanese audition

An offline Linux probe ran the pinned Apache-licensed Kokoro v1.0 uint8 ONNX export with the `jf_alpha` and `jm_kumo` voice vectors. Misaki 0.9.4 supplied the Japanese frontend. The Open JTalk variant supplied the phonemes for the pinned study text, with the model's standard IPA token IDs. The probe kept 24 kHz mono PCM, original input, phoneme sequence, asset hashes and raw recognizer output. A four-thread run used a maximum 445,220 KiB RSS for the Python harness, model and phonemizer. The Fuji sentence is the text recorded in the roadmap. [Pinned export](https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/tree/1939ad2a8e416c0acfeecc08a694d14ef25f2231) · [Publisher voice list](https://huggingface.co/hexgrad/Kokoro-82M/blob/main/VOICES.md) · [Misaki frontend](https://github.com/hexgrad/misaki)

The Japanese ReazonSpeech recognizer recovered eight of eight selected `jf_alpha` samples with Open JTalk. The set includes the written and pinned kana versions of the opening of *I Am a Cat*, its next sentence, two greetings, a coffee request, the single word `猫` and the Fuji sentence. A control replacing the topic particle's `/wa/` with `/ha/` changed the waveform and the recognizer's particle. The Japanese recognition result was weaker on the male voice and the Cutlet frontend, which changed the pinned kana opening and read the mountain as `Fujiyama`. Whisper tiny also missed the opening and coffee request and omitted or changed Fuji on several recordings. Its standard Open JTalk controls showed some of the same disagreements. [Japanese recognition model](https://k2-fsa.github.io/sherpa/onnx/pretrained_models/offline-transducer/zipformer-transducer-models.html) · [Pinned decoder assets](https://huggingface.co/DeL-TaiseiOzaki/sherpa-onnx-zipformer-ja-reazonspeech-2024-08-01/tree/13b45961a89ff3633ea9028d7701054268921d50)

The scripts, clips and machine-readable results are in `app/.artifacts/kokoro-japanese-20261210/`. The current managed Sherpa archive contract runs VITS voices and a separate frontend. The audition has no installed release. Independent listening, practical model packaging and all device measurements remain open.

### Korean Mimic 3 neural voice

The pinned Linux Sherpa-ONNX v1.12.20 command ran the official conversion of `ko_KO/kss_low` with only the loopback interface available. With the generation noise scales set to zero, the bounded eSpeak payload reproduced the full download's 22.05 kHz mono PCM for the greeting, Korean text with numerals, and Korean text with embedded Latin identifiers. The `ko_dict` file was necessary for the Korean phonemes, and `en_dict` reproduced the Latin pronunciation. [Publisher model download](https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-mimic3-ko_KO-kss_low.tar.bz2) · Archive recipe (`typologue-app: README.md#korean-mimic-3`)

Both native Linux builds with starter pack revision 29 opened the Korean archive through the system picker, verified a spoken sample during installation and recorded 63,698,291 installed bytes. The source archive was retained. Reopening the app showed the selected voice running and the same measured size in Resources. The installed image includes the model, token table, checksums and the eSpeak data files.

The Linux engine and both native frontends used the installed release's eSpeak data to synthesize the resource preview, `저는 오늘 한국어를 공부해요.` in Study, and the current word `저는`. Each returned a distinct 16-bit mono waveform at 22.05 kHz. WebKitGTK playback advanced through each clip in both frontends. The engine kept the running release leased after deselection and reclaimed its storage after restart and removal, with the archived source and typing checkpoint still available. All requests ran with only the loopback interface available.

Four Rust neural voice tests passed. The new archive regression rejects a partial eSpeak payload, a mixed lexicon and eSpeak payload, and a Korean eSpeak archive labeled as another language. After installation, changing a checked data file prevents the release from loading. The earlier lexicon archive tests also passed.

The prepared UTF-8 Windows Sherpa-ONNX v1.12.20 command also synthesized the Korean greeting under Wine 10 with Unicode paths for the executable, model, eSpeak data, and WAV output. Its deterministic mixed Korean and Latin sample contained 66,754 frames of 22.05 kHz mono PCM and matched the Linux PCM byte-for-byte. The native Windows picker and playback application are separate acceptance checks. Windows runtime preparation (`typologue-app: README.md#desktop-offline-neural-speech`)

| Linux view | Web | Flutter |
| --- | --- | --- |
| Korean voice archive | [Widescreen](web-korean-neural-voice-archive-wide.png) and [portrait](web-korean-neural-voice-archive-portrait.png) | [Widescreen](flutter-korean-neural-voice-archive-wide.png) and [portrait](flutter-korean-neural-voice-archive-portrait.png) |
| Running Korean voice | [Widescreen](web-korean-neural-voice-details-wide.png) and [portrait](web-korean-neural-voice-details-portrait.png) | [Widescreen](flutter-korean-neural-voice-details-wide.png) and [portrait](flutter-korean-neural-voice-details-portrait.png) |
| Korean Study speech | [Widescreen](web-korean-neural-voice-study-wide.png) and [portrait](web-korean-neural-voice-study-portrait.png) | [Widescreen](flutter-korean-neural-voice-study-wide.png) and [portrait](flutter-korean-neural-voice-study-portrait.png) |

## Managed inference companions

Both Linux desktop frontends opened the native file picker and verified a built Qwen2.5 1.5B companion. The model details report its measured runner, weights, and support files. Web also imported a Qwen3 4B update, kept the original archives, switched translation to the selected model after reopening, and preserved a partially typed checkpoint through the switch and removal. Flutter cancelled a review, moved only a test copy of the archive to Trash after installation, and relaunched from the app to apply and later stop using the release. Both confirmed that an inactive release could be removed after a cancelled uninstall.

The engine regressions cover malformed archives, changes after preview, concurrent imports, an invalid startup marker, and a model lease inherited by an active runner. The separately enabled real-archive test imported the Qwen2.5 1.5B companion and ran a local completion under a constrained grammar. Test command (`typologue-app: README.md#linux-local-inference-companion`)

The Flutter captures in this section use 1320 by 960 pixels and 450 by 830 pixels.

| Screen | Web | Flutter |
| --- | --- | --- |
| Verify import | [Widescreen](web-model-review-wide.png) and [portrait](web-model-review-portrait.png) | [Widescreen](flutter-model-import-wide.png) and [portrait](flutter-model-import-portrait.png) |
| Model details | [Selected for next launch, widescreen](web-model-next-launch-wide.png) and [portrait](web-model-next-launch-portrait.png) | [Running, widescreen](flutter-model-active-wide.png) and [portrait](flutter-model-active-portrait.png) |
| Confirm uninstall | [Widescreen](web-model-remove-wide.png) and [portrait](web-model-remove-portrait.png) | [Widescreen](flutter-model-uninstall-wide.png) and [portrait](flutter-model-uninstall-portrait.png) |

### Windows and macOS inference companion hosts

The Windows x86-64 engine under Wine 10 imported a 507,955,200-byte TAR containing the pinned native llama.cpp runner and Qwen2.5-0.5B Q4_K_M. The Unicode profile retained the original archive and reported 507,938,935 installed bytes, including 16,523,422 runner bytes. A new process opened the selected release and used its runner to generate text. Deselecting reported a restart requirement, and the engine blocked removal while the release was running. The next process removed it and reclaimed the payload. Preview rejected an ARM64 runner, a macOS notice and a truncated runner. The portable managed companion test also passed under Wine with the real archive and produced the grammar-constrained response `ready`. The native Windows resource picker and restart button still require a Windows desktop test. Build and import instructions (`typologue-app: README.md#windows-and-macos-local-inference-companions`)

The Apple Silicon macOS Tauri shell and daemon cross-linked against the macOS 11.3 SDK. The pinned ARM64 llama.cpp runner also cross-linked and packaged with the real Qwen2.5-0.5B weights. Validation accepted the packaged Mach-O runner and rejected it for the Intel macOS and ARM64 Windows formats. Portable regressions also cover both Windows architectures and both macOS architectures with bounded archive members. The macOS file picker, installed launch and removal require a macOS runtime check.

## Language-specific display and input

Both Linux frontends loaded flat draft preferences and migrated the Japanese reading and input controls and the English IPA toggle. The native check left a partially typed Japanese word under the saved strict input plan, changed the English setting, and reopened the Japanese attempt at the same cursor. It then hid and restored the Skywind ECDICT pronunciation for `meet` in the VOA lesson `Welcome!` at the same typing checkpoint. The portable backup regression checks both the older payload and a round trip with additional profile fields.

| Screen | Web | Flutter |
| --- | --- | --- |
| English word card | [IPA hidden](web-english-ipa-hidden-wide.png) and [shown](web-english-ipa-restored-wide.png) | [IPA hidden](flutter-english-ipa-hidden-wide.png) and [shown](flutter-english-ipa-restored-wide.png) |

### Offline pronunciation glyphs

With external DNS resolution disabled, both compiled frontends loaded the packaged font and rendered the ECDICT transcription of `call` from *Moby-Dick* in Standard Study and Focus lookup. Chromium reported the bundled font as the source of the Web glyph. The Flutter captures show the previously missing turned alpha. The learner entered `ca`, disabled IPA in Settings, and typed `l` after resuming the same session and input plan. The font character map covers all 86 printable pronunciation and punctuation code points in the checked Latin, Greek and Cyrillic ranges of the pinned ECDICT source.

| Screen | Web | Flutter |
| --- | --- | --- |
| Standard Study | [Widescreen](web-offline-ipa-study-wide.png) and [portrait](web-offline-ipa-study-portrait.png) | [Widescreen](flutter-offline-ipa-study-wide.png) and [portrait](flutter-offline-ipa-study-portrait.png) |
| Focus lookup | [Widescreen](web-offline-ipa-focus-wide.png) and [portrait](web-offline-ipa-focus-portrait.png) | [Widescreen](flutter-offline-ipa-focus-wide.png) and [portrait](flutter-offline-ipa-focus-portrait.png) |

### Imported Japanese morphology

Both Linux x86-64 desktop packages from `018cc70` bundled starter pack revision 10. The apps pasted and imported the first three sentences of Soseki's *I Am a Cat* with only a loopback interface. The Study screens showed 生れ with the reading うまれ and は with `ha (wa)`. Both typed to the partial `n` in 猫, kept it when switching from 1320 to 450 pixels, and continued with `eko` after relaunch. The stored parse profile was `local-typing-ipadic-6.2.0-v1`. [Publisher text](https://www.aozora.gr.jp/cards/000148/card789.html) · [Lindera release](https://github.com/lindera/lindera/releases/tag/v6.2.0)

The engine test installed the compiled starter archive and an exchange archive with the same verified IPADIC assets. It checked that the pack change preserved a partial legacy checkpoint, newly accepted input remained stable after loading the older pack, and the backup validator accepted the new parse. The pinned payload check rejected altered dictionary metadata even when the file matched a newly computed checksum in the pack manifest. The dictionary still has reading ambiguities in older texts. Both tested parser versions misread the idiom 大人気ない in a later sentence of *I Am a Cat*. Pack and test commands (`typologue-resources: README.md#prepare-the-packs`)

| Screen | Web | Flutter |
| --- | --- | --- |
| Imported source during practice | [Widescreen](web-ipadic-study-wide.png) and [portrait](web-ipadic-study-portrait.png) | [Widescreen](flutter-ipadic-study-wide.png) and [portrait](flutter-ipadic-study-portrait.png) |
| Continued after relaunch | [Portrait](web-ipadic-resume-portrait.png) | [Portrait](flutter-ipadic-resume-portrait.png) |

### Loanword kana in new Japanese imports

The Linux `--katakana-compounds` check opens a new Japanese import in Web and Flutter using starter pack revision 28. Both show the partial `f` of `fairu` for ファイル in portrait and widescreen and reopen the same parse, input plan, session and partial key after relaunch. Typing the rest of the passage accepts the doubled consonant in スタッフ and the compound syllable in パーティー, then opens Review with zero errors.

The local-reader regression verifies whole morae with their original source spans, word readings carried by ruby, the strict `ti` and tolerant `thi` paths for ティ, and a partial `th` that survives reopening. An upgrade check used an earlier packaged Web app to save `fux` in ファイル. The updated app reopened the same profile and completed that stored `fuxairu` plan. A separate new import in that profile used `fairu`. [Input rules](../../design/architecture/domain-schema.md#32-reading-alignment-and-japanese-input)

| Frontend | Widescreen | Portrait |
| --- | --- | --- |
| Web | [Compound input](web-katakana-compounds-wide.png) | [Compound input](web-katakana-compounds-portrait.png) |
| Flutter | [Compound input](flutter-katakana-compounds-wide.png) | [Compound input](flutter-katakana-compounds-portrait.png) |

### Japanese dictionary forms and inflections

Both Linux x86-64 desktop packages from `ee9ca64` bundled starter pack revision 10 and ran with only a loopback interface. During practice with Soseki's *I Am a Cat*, selecting 生れ in 生れた opened the verb 生れる with the reading うまれる. The word detail listed both the inflected and dictionary-form occurrences from the article. Both occurrences shared one favorite. Selecting the first occurrence highlighted 生れ in its original sentence. Returning to practice kept the typing checkpoint and accepted the original `umare` keystrokes. [Publisher text](https://www.aozora.gr.jp/cards/000148/card789.html)

The real-pack engine regression resolved 来 in 来て to 来る with the dictionary reading くる. It also checked that reopening a revision saved with the earlier IPADIC profile supplied the dictionary form and preserved its saved practice plan and checkpoint. In 600 warm lookups of 生れ and 来 with English and Simplified Chinese references, the offline Linux engine took 1.08 ms at the median, 1.29 ms at the 95th percentile, and 1.53 ms at the maximum. Pack and test commands (`typologue-resources: README.md#prepare-the-packs`)

| Screen | Web | Flutter |
| --- | --- | --- |
| Inflected word during practice | [Widescreen](web-ipadic-lexical-study-wide.png) | [Widescreen](flutter-ipadic-lexical-study-wide.png) |
| Word detail with both occurrences | [Widescreen](web-ipadic-lexical-detail-wide.png) and [portrait](web-ipadic-lexical-detail-portrait.png) | [Widescreen](flutter-ipadic-lexical-detail-wide.png) and [portrait](flutter-ipadic-lexical-detail-portrait.png) |
| Original sentence | [Portrait](web-ipadic-lexical-original-portrait.png) | [Portrait](flutter-ipadic-lexical-original-portrait.png) |

### Word forms and pinned typing hints

Both Linux `--word-metadata` runs used starter pack revision 19. The word 生れる kept its dictionary reading うまれる and the Tomoshi part of speech and edition, and displayed the attested 生れ with its reading in the imported opening of *I Am a Cat*. The current IME run displayed 生れ as its accepted input in Word Detail and Language Elements. The same word opened from the archived strict direct-input run displayed `umare`. Saving it from that run kept the archived typing hint in Favorites, and both practice checkpoints stayed intact. The Rust tests also checked the plan and anchor identities and recovered the saved hint and note from a portable backup.

The current and archived Word Detail views put the gloss before the attested form in both layouts. The favorite and note buttons had equal widths, a 12 px gap and a minimum height of 44 px. Their row spanned the 690 px definition column in widescreen and fit the available column in portrait.

| Screen | Web | Flutter |
| --- | --- | --- |
| Current Japanese IME run | [Widescreen](web-word-occurrence-ime-wide.png) and [portrait](web-word-occurrence-ime-portrait.png) | [Widescreen](flutter-word-occurrence-ime-wide.png) and [portrait](flutter-word-occurrence-ime-portrait.png) |
| Archived direct-input run | [Widescreen](web-word-occurrence-archive-wide.png) and [portrait](web-word-occurrence-archive-portrait.png) | [Widescreen](flutter-word-occurrence-archive-wide.png) and [portrait](flutter-word-occurrence-archive-portrait.png) |

### Published Japanese and Korean grammar

Both Linux x86-64 packages from `5e82b00` ran with only a loopback interface and starter pack revision 11. Standard Study displayed three overlapping constructions in やはり誰も来てくれない。 The learner could keep a partial input through a viewport change and a round trip through Focus Mode, finish both imported excerpts, and open the grammar list. The review and detail screens showed the catalog edition and entry locator. The original sentence view highlighted the selected span. [Aozora source](https://www.aozora.gr.jp/cards/000148/card789.html)

Both clients identified the formal polite past in 했습니다 from the Korean Basic Dictionary export. In the same imported article the present 있습니다 had no match from the published past rule. The exchange-archive regression also verified the formal 겠습니다 entry, and confirmed that an invalid locator left the prior release selected. The compiled archive regression verified an unchanged saved typing plan, a bundled *I Am a Cat* portion with its original input units, and a saved grammar item reopened with its source. [Korean export](https://krdict.korean.go.kr/download/downloadPopup) · Pack and test commands (`typologue-resources: README.md#prepare-the-packs`)

| Screen | Web | Flutter |
| --- | --- | --- |
| Japanese grammar during practice | [Widescreen](web-published-grammar-study-wide.png) and [portrait](web-published-grammar-study-portrait.png) | [Widescreen](flutter-published-grammar-study-wide.png) and [portrait](flutter-published-grammar-study-portrait.png) |
| Japanese grammar review | [Widescreen](web-published-grammar-review-wide.png) and [portrait](web-published-grammar-review-portrait.png) | [Widescreen](flutter-published-grammar-review-wide.png) and [portrait](flutter-published-grammar-review-portrait.png) |
| Japanese source span | [Portrait](web-published-grammar-source-portrait.png) | [Portrait](flutter-published-grammar-source-portrait.png) |
| Korean grammar detail | [Portrait](web-published-grammar-korean-detail-portrait.png) | [Portrait](flutter-published-grammar-korean-detail-portrait.png) |

### Curriculum and exam levels

Both Linux x86-64 packages from `b4223ea` used starter pack revision 12 with only a loopback interface. In the imported *I Am a Cat* excerpts, the Foundations label belonged to the animal sense of 猫. The homographic sense for the instrument retained its own definition. The original bundled lesson also displayed the Foundations assignment on its explicitly linked authored gloss. Vocabulary review combined Reading in context with the verb filter to retrieve 生れる. Combining the same level with noun produced an empty list with both controls available. Grammar review combined Reading in context with the third sentence to show 〜てくれる and 〜ない／〜ぬ. The detail views displayed the curriculum edition and entry locator. [Aozora source](https://www.aozora.gr.jp/cards/000148/card789.html) · Pack and test commands (`typologue-resources: README.md#prepare-the-packs`)

In the bundled Korean dialogue the curriculum's Foundations level and the Korean Basic Dictionary's Beginner grade both applied to 도서관. The exchange-archive regression confirmed that two test exam sources with the same level ID retained their own editions and statuses, and that a duplicate target failed before selection. Both packaged clients also exercised the exam filter with those two statuses using a synthetic test catalog. The compiled starter and expanded packs both passed the exact-sense and saved-source checks, including reopening a saved grammar entry with an earlier pack. In 900 warm loopback-only lookups of the tested Japanese and Korean terms, the revision-12 daemon returned a median of 0.79 ms, a 95th percentile of 1.14 ms and a maximum of 1.30 ms. [Korean Basic Dictionary export](https://krdict.korean.go.kr/download/downloadPopup)

| Screen | Web | Flutter |
| --- | --- | --- |
| Japanese word review with level and part of speech | [Widescreen](web-curriculum-word-review-wide.png) and [portrait](web-curriculum-word-review-portrait.png) | [Widescreen](flutter-curriculum-word-review-wide.png) and [portrait](flutter-curriculum-word-review-portrait.png) |
| Grammar review with level and sentence | [Widescreen](web-curriculum-grammar-review-wide.png) and [portrait](web-curriculum-grammar-review-portrait.png) | [Widescreen](flutter-curriculum-grammar-review-wide.png) and [portrait](flutter-curriculum-grammar-review-portrait.png) |
| Japanese word detail | [Portrait](web-curriculum-word-detail-portrait.png) | [Portrait](flutter-curriculum-word-detail-portrait.png) |
| Korean word detail | [Portrait](web-curriculum-korean-detail-portrait.png) | [Portrait](flutter-curriculum-korean-detail-portrait.png) |

#### Published JLPT vocabulary estimates

With pack revision 22, the Linux `--element-filters` check selects estimated JLPT N5 and the noun group in the bundled *I Am a Cat* lesson. The matched results include 名前 and 猫. The detail pane retains the independent Typologue curriculum assignment and shows the OpenJLPT edition and CSV row. The engine regression checks that 猫 receives the same exam assignment through both dictionary reference languages and its linked editorial gloss. [OpenJLPT vocabulary source](https://github.com/evanclan/OpenJLPT/blob/0d1d3410bec90bd4098a7c72de820543cb4f707c/README.md)

Both pack sizes cover all five levels. Every stored mapping was compared to the pinned CSV and the indexed JMdict form. The starter contains 3,326 assignments and the expanded pack contains 8,123. The Rust test exercises the different OpenJLPT levels attached to the あたし and わたくし readings of 私 and verifies the filter on saved words after restart. Both pack builds reused the existing voice recordings after comparing their lesson data.

| Screen | Web | Flutter |
| --- | --- | --- |
| Japanese nouns with an OpenJLPT level | [Widescreen](web-jlpt-n5-elements-wide.png) and [portrait](web-jlpt-n5-elements-portrait.png) | [Widescreen](flutter-jlpt-n5-elements-wide.png) and [portrait](flutter-jlpt-n5-elements-portrait.png) |

### Indexed grammar expressions

Both Linux x86-64 packages from `8cb1812` ran with starter pack revision 13 and only a loopback interface. Study and grammar review matched もし and に違いない in imported excerpts of *I Am a Cat*. The original sentence view highlighted the selected expression and returning to Study kept the partial input. The learner then completed the passage with the saved input units. Review showed the original catalog edition and locator. [Aozora source](https://www.aozora.gr.jp/cards/000148/card789.html)

In imported Korean Basic Dictionary examples, both clients matched 할 수 없다 and 예방할 수 있습니다. The source location included the preceding verb and preserved the original spelling and spaces. Both clients completed the passage with Dubeolsik keystrokes, including Shift for tense consonants. Read-only contextual cards exposed the same evidence and source units as the base cards. The compiled starter and expanded archive regressions also verified that もしや did not match もし, an article saved before the catalog retained its typing plan and cursor, and a saved grammar item resolved its exact source sentence. The exchange regression rejected a repeated alias within an entry before selecting the new release. [Korean Basic Dictionary export](https://krdict.korean.go.kr/download/downloadPopup) · Pack and test commands (`typologue-resources: README.md#prepare-the-packs`)

The local Qwen3 4B companion produced a Simplified Chinese contextual note for もし in 44.31 seconds in a loopback-only daemon test. The note kept the catalog evidence and unit span, and a read-only request returned it after the daemon restarted. Qwen2.5 1.5B reached the 60-second limit for the same source sentence on this host. Its failed request still returned the sourced base explanation and anchor.

| Screen | Web | Flutter |
| --- | --- | --- |
| Japanese expression during practice | [Widescreen](web-grammar-alias-ja-study-wide.png) | [Widescreen](flutter-grammar-alias-ja-study-wide.png) |
| Japanese original sentence | [Portrait](web-grammar-alias-ja-source-portrait.png) | [Portrait](flutter-grammar-alias-ja-source-portrait.png) |
| Korean grammar review | [Portrait](web-grammar-alias-ko-review-portrait.png) | [Portrait](flutter-grammar-alias-ko-review-portrait.png) |
| Korean original sentence | [Portrait](web-grammar-alias-ko-source-portrait.png) | [Portrait](flutter-grammar-alias-ko-source-portrait.png) |

### Korean auxiliary constructions

The revision 31 starter and expanded packs passed manifest size and SHA-256 verification and SQLite integrity and foreign-key checks. Only the Korean expression catalog and curriculum changed from revision 30. The build verified the same lesson records and reused the checksum-verified recordings.

The offline daemon imported the Korean examples with the revision 30 starter, typed part of the first word, and saved the existing ability construction to Favorites. Reopening the same profile with revision 31 preserved the input plan, partial checkpoint, and saved ability card. The passage also acquired the four new constructions, including the overlapping `인정하고 싶지` and `싶지 않았다`. The regression on both pack sizes checks all four source spans and curriculum assignments, keeps the productive constructions out of the fixed-expression filter, and opens both negation comparisons at their exact occurrences after saving to Favorites. Korean catalog and sources (`typologue-resources: language-packs/definitions/ko/curriculum/korean-expressions.json`)

Both native Linux frontends showed the overlapping matches at 1320 by 880 and 430 by 920 pixels. Language Elements displayed the two negation comparisons in Simplified Chinese. Each comparison opened its own explanation and highlighted the exact original occurrence, `먹지 못했다` or `참견하지 마세요`.

| Screen | Web | Flutter |
| --- | --- | --- |
| Negation comparisons | [Widescreen](web-korean-aux-negation-links-wide.png) and [portrait](web-korean-aux-negation-links-portrait.png) | [Widescreen](flutter-korean-aux-negation-links-wide.png) and [portrait](flutter-korean-aux-negation-links-portrait.png) |
| Original prohibition occurrence | [Widescreen](web-korean-aux-prohibition-source-wide.png) and [portrait](web-korean-aux-prohibition-source-portrait.png) | [Widescreen](flutter-korean-aux-prohibition-source-wide.png) and [portrait](flutter-korean-aux-prohibition-source-portrait.png) |

## Reference language priority

Both Linux frontends persisted independent Japanese and Korean priorities, an explicitly empty selection, and inherited order. The selectors exclude the learning language and resolve at most two references. Removing English promoted the remaining Chinese choice in the Japanese profile and kept unassigned slots in unrelated profiles. Re-adding English left existing overrides intact. Reordering references displayed the same cached overview translations in the new order after relaunch, with three initial provider calls for the summary and two translations.

The global list supports mouse dragging in widescreen and touch dragging at 450 pixels in both Linux frontends. The staged order updates inherited priorities immediately. Cancel discards it, and Save keeps it across reopening while retaining a custom Korean pair. Up and down controls remain available for keyboard and pointer use.

The compiled Web and Flutter editors in Chromium migrated the earlier native-language, additional-language and summary-translation fields. With the editor open, a second client changed the shared feedback preference. The stale save displayed a conflict and retained the draft. A second Save removed Chinese from the shared order and saved English as the Japanese override while preserving the other client's feedback change. After reload, bilingual portion previews requested English from the saved profile. The engine rejected Chinese after its removal. The Rust tests also verify explicitly empty overrides, inheritance, and the preference version after portable restore.

The Web and Flutter builds showed the current choice in the learning-language and reference-slot dialogs. Switching the Settings profile to English exposed IPA controls while Practice kept Japanese. A reference-slot chooser excluded Japanese and the English selection in the other slot. Selecting None and saving kept English as the sole reference. The Add Reference Language dialog matched Korean by both display name and native name, and Cancel discarded the candidate. The daily target restored its Japanese draft after switching to English and back. Changing the import or feed language retained the pasted text, selected file, URL and source name in their respective editors.

| Screen | Web | Flutter |
| --- | --- | --- |
| Learning language chooser | [Widescreen](web-learning-language-wide.png) and [portrait](web-learning-language-portrait.png) | [Widescreen](flutter-learning-language-wide.png) and [portrait](flutter-learning-language-portrait.png) |
| Reference slot chooser | [Widescreen](web-reference-picker-wide.png) and [portrait](web-reference-picker-portrait.png) | [Widescreen](flutter-reference-picker-wide.png) and [portrait](flutter-reference-picker-portrait.png) |
| Add Reference Language | [Widescreen](web-add-reference-wide.png) and [portrait](web-add-reference-portrait.png) | [Widescreen](flutter-add-reference-wide.png) and [portrait](flutter-add-reference-portrait.png) |
| Global drag order | [Widescreen](web-reference-drag-wide.png) and [portrait](web-reference-drag-portrait.png) | [Widescreen](flutter-reference-drag-wide.png) and [portrait](flutter-reference-drag-compact.png) |
| Korean priorities | [Portrait](web-korean-independent-portrait.png) | [Portrait](flutter-korean-independent-portrait.png) |
| Japanese profile after shared removal | [Widescreen](web-shared-removal-japanese.png) | [Widescreen](flutter-shared-removal-japanese.png) |
| Reference save conflict | [Widescreen](web-reference-conflict-wide.png) and [portrait](web-reference-conflict-portrait.png) | [Widescreen](flutter-reference-conflict-wide.png) and [portrait](flutter-reference-conflict-portrait.png) |

## Complete source works

| Screen | Web | Flutter |
| --- | --- | --- |
| *I Am a Cat* preview | [Widescreen](web-soseki-i-am-a-cat-preview-wide.png) and [portrait](web-soseki-i-am-a-cat-preview-portrait.png) | [Widescreen](flutter-soseki-i-am-a-cat-preview-wide.png) and [portrait](flutter-soseki-i-am-a-cat-preview-portrait.png) |
| *I Am a Cat* in Continue Studying | [Widescreen](web-soseki-i-am-a-cat-continue-wide.png) and [portrait](web-soseki-i-am-a-cat-continue-portrait.png) | [Widescreen](flutter-soseki-i-am-a-cat-continue-wide.png) and [portrait](flutter-soseki-i-am-a-cat-continue-portrait.png) |
| *I Am a Cat* 58-character range from the wireframes | [Widescreen](web-soseki-i-am-a-cat-design-range-wide.png) | [Widescreen](flutter-soseki-i-am-a-cat-design-range-wide.png) |
| *I Am a Cat* inline selection handles | [Widescreen](web-portion-handles-wide.png) and [portrait](web-portion-handles-portrait.png) | [Widescreen](flutter-portion-handles-wide.png) and [portrait](flutter-portion-handles-portrait.png) |
| Restored boundary recommendation | [Widescreen](web-portion-recommendation-wide.png) and [portrait](web-portion-recommendation-portrait.png) | [Widescreen](flutter-portion-recommendation-wide.png) and [portrait](flutter-portion-recommendation-portrait.png) |
| *I Am a Cat* bilingual preview | [Widescreen](web-portion-bilingual-wide.png) and [portrait](web-portion-bilingual-portrait.png) | [Widescreen](flutter-portion-bilingual-wide.png) and [portrait](flutter-portion-bilingual-portrait.png) |
| Preview reference-language chooser | [Widescreen](web-portion-reference-wide.png) and [portrait](web-portion-reference-portrait.png) | [Widescreen](flutter-portion-reference-wide.png) and [portrait](flutter-portion-reference-portrait.png) |
| *I Am a Cat* 13-sentence overview | [Widescreen](web-long-portion-overview-wide.png) and [portrait entry](web-long-portion-overview-portrait.png) | [Widescreen](flutter-long-portion-overview-wide.png) and [portrait entry](flutter-long-portion-overview-portrait.png) |
| *The Cat Office* preview | [Widescreen](web-miyazawa-the-cat-office-preview-wide.png) and [portrait](web-miyazawa-the-cat-office-preview-portrait.png) | [Widescreen](flutter-miyazawa-the-cat-office-preview-wide.png) and [portrait](flutter-miyazawa-the-cat-office-preview-portrait.png) |
| *The Cat Office* practice | [Widescreen](web-miyazawa-the-cat-office-study-wide.png) | [Widescreen](flutter-miyazawa-the-cat-office-study-wide.png) |
| *The Cat Office* next portion | [Widescreen](web-miyazawa-the-cat-office-next-wide.png) | [Widescreen](flutter-miyazawa-the-cat-office-next-wide.png) |

The native `--long-works` run paused a partially typed portion of each full work. Both frontends entered Study directly from Continue Studying in portrait and from the saved work in Discover in widescreen. The original session, partial input and range acceptance order survived both returns. Completing the range removed its continuation entry and offered the first uncovered sentence. Back from the next preview restored the previous completion view. The core regression also reopened the database after editing an imported article and used the saved session for its original revision. In Chromium through the loopback launcher, both frontends entered the earlier revision from Continue Studying with the pinned input plan and partial answer.

Both Linux packages at `7254d71` generated the overview for the first 13 sentences of *I Am a Cat* using the local Qwen3 4B companion. Typing committed a partial word while the model was running. At 1320 and 450 pixels, opening the overview from the bottom of the passage showed the heading at the top. Back restored the previous scroll position and typing resumed at the same cursor. [Scheduling, limits, and evidence](../../design/subsystems/local-analysis.md#4-scheduling-and-lifecycle)

[Draft app contract and verification](../../design/architecture/runtime-and-language-packs.md#verification)

### Returning to an earlier unfinished portion

Both compiled frontends in Linux Chromium resumed the first sentence of *I Am a Cat* after its practice had been paused and a later portion had been completed. Continue Studying showed the earlier range alongside the later completion. Opening the continuation restored the original session, input plan and partial `wag`. The next key advanced that word. Opening the whole work in Discover then returned to the same unfinished session. The engine regression repeats the sequence for a historical imported revision across database reopen, checks that an explicitly selected earlier range can resume, and checks that Choose next portion still previews the earliest unread range.

| View | Web | Flutter |
| --- | --- | --- |
| Earlier range and later completion | [Widescreen](web-earlier-unfinished-continue-wide.png) and [portrait](web-earlier-unfinished-continue-portrait.png) | [Widescreen](flutter-earlier-unfinished-continue-wide.png) and [portrait](flutter-earlier-unfinished-continue-portrait.png) |
| Resumed partial input | [Widescreen](web-earlier-unfinished-study-wide.png) and [portrait](web-earlier-unfinished-study-portrait.png) | [Widescreen](flutter-earlier-unfinished-study-wide.png) and [portrait](flutter-earlier-unfinished-study-portrait.png) |

### Continuing a whole article before the first keystroke

Both compiled frontends in Linux Chromium showed separate continuations for a whole-article session saved at version zero and a single-sentence portion of the same imported revision. After an edit created a new revision, the whole-article entry opened Study directly at sentence one of the original two-sentence excerpt from *Moby-Dick*. Its first two keys updated the original session with its pinned input plan. The portion retained its checkpoint. The engine regression also verifies that an earlier whole-article revision without any saved portions remains in the library after reopening the database.

| View | Web | Flutter |
| --- | --- | --- |
| Separate whole-article and portion continuations | [Widescreen](web-zero-session-continue-wide.png) and [portrait](web-zero-session-continue-portrait.png) | [Widescreen](flutter-zero-session-continue-wide.png) and [portrait](flutter-zero-session-continue-portrait.png) |
| Resumed whole-article practice | [Widescreen](web-zero-session-study-wide.png) and [portrait](web-zero-session-study-portrait.png) | [Widescreen](flutter-zero-session-study-wide.png) and [portrait](flutter-zero-session-study-portrait.png) |

### Refreshing a portion before confirmation

Linux Chromium checks used the revision 19 starter pack and two tabs sharing one local profile. The editor extended the opening draft of *I Am a Cat* to two sentences. The other tab completed that exact range with skips. In both frontends and layouts, the first confirmation refreshed coverage and retained the two-sentence draft, then returned keyboard focus to Start. The saved attempt remained current. A second confirmation started a fresh run of the same range at its first sentence and archived the completed attempt. The portrait checks retained the bilingual view. The Web checks and Flutter widescreen check also measured the same source sentence's offset across refresh. A core regression checks that changing the endpoints invalidates the token and that rejected requests leave work progress untouched.

In Chromium at 1320 and 430 pixels wide, both compiled frontends also rejected an earlier preview after a clean redo changed one sentence from skipped to typed while the total traversed stayed at two. The bilingual view and edited endpoints stayed in place, and keyboard focus returned to Start. The next confirmation opened that exact range. The Web run kept the source row at the same offset within the sheet and brought the full notice into view. Engine checks read merged whole-article and portion coverage after reopening a profile, including an unread gap and the end marker, and resume the original independent sessions.

| View | Web | Flutter |
| --- | --- | --- |
| Refreshed draft | [Widescreen](web-portion-refresh-wide.png) · [Portrait](web-portion-refresh-portrait.png) | [Widescreen](flutter-portion-refresh-wide.png) · [Portrait](flutter-portion-refresh-portrait.png) |
| Refreshed typing coverage | [Widescreen](web-portion-coverage-refresh-wide.png) · [Portrait](web-portion-coverage-refresh-portrait.png) | [Widescreen](flutter-portion-coverage-refresh-wide.png) · [Portrait](flutter-portion-coverage-refresh-portrait.png) |

Both compiled frontends in Chromium obtained a deterministic proposal for *I Am a Cat* and a new proposal when the learner moved its first sentence. Another client completed the first sentence with skips. The next boundary edit expired the earlier proposal, refreshed coverage, and kept the learner's requested third through ninth sentences. The editor left practice sessions untouched until Start accepted the refreshed proposal with those exact endpoints. The engine tests also check that paging retains the proposal ID, invalid or stale edits create no session, and a model recommendation can return a separate validated proposal.

| View | Web | Flutter |
| --- | --- | --- |
| Boundary edit after progress changed | [Widescreen](web-portion-revise-refresh-wide.png) · [Portrait](web-portion-revise-refresh-portrait.png) | [Widescreen](flutter-portion-revise-refresh-wide.png) · [Portrait](flutter-portion-revise-refresh-portrait.png) |

### Applying delayed boundary recommendations

Chromium held a ready recommendation from a deterministic local provider until another client completed the first sentence of *I Am a Cat*. Both compiled frontends reapplied the recommendation through the live engine. It rejected the expired proposal, kept the visible endpoints, and refreshed the coverage. Restore Suggestion then used the new progress and began the draft at the second sentence. A separate run moved the start handle before the ready reply arrived. The late reply left the edited range in place, and Restore Suggestion applied the still-valid recommendation on request. Both flows were checked at 1320 and 430 pixels. Neither flow started a practice session in the editor.

The native `--boundary` runs also held the engine's validated range reply. Pressing and releasing the start handle without moving it kept the displayed endpoints after the reply arrived. Restore Suggestion then applied the validated range. Both clients passed at 1320 and 430 pixels. The Web client also kept focus and the learner's unsubmitted target value when it applied a recommendation automatically.

| View | Web | Flutter |
| --- | --- | --- |
| Coverage refreshed after a delayed recommendation | [Widescreen](web-portion-stale-recommendation-wide.png) and [portrait](web-portion-stale-recommendation-portrait.png) | [Widescreen](flutter-portion-stale-recommendation-wide.png) and [portrait](flutter-portion-stale-recommendation-portrait.png) |

### Bundled work revisions

The pack release 17 compiler reproduced the first revisions byte for byte. The revised works retain the original text, sentence boundaries, chapter boundaries and authored ruby. The compiler recovered typing for 182 previously skipped Han characters in *I Am a Cat* and one in *The Cat Office*. In the latter, the old unit containing 込 had no keys, and the current unit し込ん uses `shikonn` while retaining 射（さ）. Source fixtures (`typologue-resources: language-packs/definitions/ja/corpus/README.md`)

The native `--bundled-work-revisions` run opened the current *Cat Office* preview from Discover, then showed the earlier revision in My Practice. From the portrait list it resumed the exact earlier session, plan and partial word and accepted the next key. A new portion of the same sentence in the current revision accepted the repaired spelling. The Rust backup regression opens a first-revision portion before upgrading its pack and restores both revision-specific plans into a fresh profile.

Both clients opened the original sentence from the earlier one-sentence portion in portrait and widescreen. The test held the context reply until the initial highlighted sentence was visible and focused. Releasing the reply brought in adjacent sentences from that revision and kept the focused sentence visible. Back restored the Study action and preserved the partial input. The backup regression also checks the same neighbors and exact word span when opening a saved source before and after restore.

| Earlier revision | Web | Flutter |
| --- | --- | --- |
| Continue Studying | [Portrait](web-bundled-work-revision-portrait.png), [widescreen](web-bundled-work-revision-wide.png) | [Portrait](flutter-bundled-work-revision-portrait.png), [widescreen](flutter-bundled-work-revision-wide.png) |
| Original sentence with context beyond the portion | [Portrait](web-bundled-portion-source-portrait.png), [widescreen](web-bundled-portion-source-wide.png) | [Portrait](flutter-bundled-portion-source-portrait.png), [widescreen](flutter-bundled-portion-source-wide.png) |

#### Reviewed readings in the complete works

The revision 28 build compared work revisions 1 and 2 with the previous release and verified identical records. Work revision 3 preserves the source and layout of every sentence and adds keys for the 80 remaining Han characters and iteration marks in *I Am a Cat* and the one remaining mark in *The Cat Office*. The engine opened revision 2 portions before the upgrade, resumed their saved plan and partial word afterward, and finished the corresponding revision 3 sentences with zero errors. The test uses 上（うえ） and 応々（おうおう）. Reviewed readings and evidence (`typologue-resources: README.md#reviewed-aozora-work-readings`)

Both native Linux clients previewed the current work revision from Discover and resumed an older portion from My Practice. The `--bundled-work-revisions` check resumed the revision 3 sentence from *I Am a Cat*, entered `u`, and kept the kana and remaining `e` visible through a resize. Entering `e` advanced the cursor to 今（いま） without an error. The expanded pack carries the same works payload and both revised readings loaded through the Linux daemon. The test archives reuse the checksum-verified recordings from revision 27 after verifying identical short lessons.

| Current reading | Web | Flutter |
| --- | --- | --- |
| 上 after entering `u` | [Portrait](web-reviewed-work-reading-portrait.png), [widescreen](web-reviewed-work-reading-wide.png) | [Portrait](flutter-reviewed-work-reading-portrait.png), [widescreen](flutter-reviewed-work-reading-wide.png) |

### Background passage analysis

The `--passage-analysis` native runs used a deterministic local provider on a five-sentence portion of *I Am a Cat*. Both clients prepared translations and contextual results past the immediate look-ahead. Leaving stopped the scan while the in-flight result committed. Resuming kept the partially typed input and prepared the remaining sentences through the accepted boundary. Opening an independent completed excerpt directly in Review filled its missing results for the selected references and retained the saved completion checkpoint. The engine regression also verifies foreground priority, cache reuse after restart, and automatic suppression after clearing the article cache.

| View | Web | Flutter |
| --- | --- | --- |
| Resumed Study with prepared grammar | [Widescreen](web-passage-analysis-wide.png) | [Widescreen](flutter-passage-analysis-wide.png) |
| Completed Grammar Review with background results | [Portrait](web-passage-analysis-review-portrait.png) | [Portrait](flutter-passage-analysis-review-portrait.png) |

### Continuous portion scrolling

The native `--portion-scroll` test moved in both directions across overlapping source windows in the two frontends. It held each reply while measuring a visible source sentence, then verified the same sentence stayed within three CSS pixels of its earlier offset. The accepted draft range and existing practice records stayed unchanged. Portrait bilingual scrolling kept requests within eight visible source sentences per batch. Back returned to My Practice even when a source response arrived afterward.

At 1320 and 430 pixels, both native clients retained keyboard focus through repeated forward and backward paging. Reaching the opening window moved focus to Next Sentences. A second client completed the first sentence before the learner jumped to the second chapter. The source sheet opened at that chapter's first sentence. The first confirmation used the original draft ID, refreshed progress, and returned focus to Start Study. The next confirmation used the refreshed draft and opened Study with the original endpoints.

In both layouts, keyboard Back during a held scroll reply returned to the exact My Practice work entry. Discover opened the same work from the widescreen preview and from its portrait card. Keyboard entry focused Back, and leaving restored the originating control without creating a session. On Web the test also scrolled the widescreen Discover preview before opening the editor and verified its exact offset and selected work after Back.

| Frontend | Widescreen | Portrait |
| --- | --- | --- |
| Web | [Original text](web-portion-scroll-wide.png) | [Bilingual preview](web-portion-scroll-portrait.png) |
| Flutter | [Original text](flutter-portion-scroll-wide.png) | [Bilingual preview](flutter-portion-scroll-portrait.png) |

### Translation requests in the portion preview

Both compiled frontends in Chromium requested translations for the exact parse of *I Am a Cat* through the local daemon. A held Chinese response arrived after the learner switched to English. The preview displayed the English results. Requests prioritized visible rows inside the selection. Browsing to the next source window requested at most eight visible rows and retained the draft range. Switching to single-language view released the translation view. The engine regression uses two views with a shared sentence to verify that replacing or releasing one view resets its event cursor, cancels its exclusive queued work, and still delivers the shared result to the other view.

| Frontend | Widescreen | Portrait |
| --- | --- | --- |
| Web | [English preview](web-portion-translation-view-wide.png) | [English preview](web-portion-translation-view-portrait.png) |
| Flutter | [English preview](flutter-portion-translation-view-wide.png) | [English preview](flutter-portion-translation-view-portrait.png) |

### Reference and translation setup from the portion preview

The native `--portion-setup` test opened *I Am a Cat* with no active reference language, extended the range by one sentence, and scrolled the source. The keyboard action opened Reference languages with Back focused. Saving Chinese returned to the extended range and focused the bilingual option. The first visible source sentence kept its position within three CSS pixels.

The test then simulated unavailable translations and opened the local Resources page. Back returned to the same range and source position, and the preview requested translations again with at most eight sentence indexes per batch. The setup test created no practice records. The separate `--bilingual` test exercised available translations with the deterministic local provider.

| Frontend | Reference settings entry | Translation resources entry |
| --- | --- | --- |
| Web | [Widescreen](web-portion-reference-setup-wide.png) · [Portrait](web-portion-reference-setup-portrait.png) | [Widescreen](web-portion-translation-setup-wide.png) · [Portrait](web-portion-translation-setup-portrait.png) |
| Flutter | [Widescreen](flutter-portion-reference-setup-wide.png) · [Portrait](flutter-portion-reference-setup-portrait.png) | [Widescreen](flutter-portion-translation-setup-wide.png) · [Portrait](flutter-portion-translation-setup-portrait.png) |

### Portion language controls

In compiled Web and Flutter Chromium, Single Language and Bilingual share one control group. It sits beside the work title at 1320 pixels and beneath it at 430 and 320 pixels. Both modes have at least 44-pixel targets. The separate reference chooser has a localized name on the keyboard-focusable control and shows the selected language and a Material caret.

The real r33 daemon and a deterministic translation fixture rendered the aligned opening lines of *I Am a Cat* in Chinese and English. In both layouts and clients, keyboard activation kept focus on the selected mode, opened the reference chooser, dismissed it with Escape and returned to Japanese source-only reading. The bridge traces record distinct active views for Chinese and English and their release. Captures and the runner are in `app/.artifacts/portion-language-modes-r33-20261209/`.

### Keyboard focus during portion replanning

The Web planning preference now uses the shared switch and restores focus after its asynchronous preview. Chromium held genuine r33 `previewStudyPortion` replies in the compiled client. At 1320 × 880 and 430 × 820, Space selected the slightly-above rule for a 240-character *I Am a Cat* draft and extended the range from nine to ten sentences. Pressing Space again restored nine sentences and kept the same focused switch. The earlier Web build lost focus on each render. When the test deliberately focused Back while the next real result was held, release kept focus on Back. The captures and proof are in `app/.artifacts/portion-planning-focus-r33-20261209/`.

Native WebKitGTK reproduced both lost-focus operations in the RC7 installer, then passed both in a separate clean Debian build at `f4e85589f220b2fd4e209d76df877343e885f9c8`. A third held result preserved the deliberate Tab move to Back. Both widths confirmed the exact source ranges and that preview created no practice session. The diagnostic installer SHA-256 is `f50c95aae1f7fa152676a73d1134772fb52f93a0e43db668fcb428c8c3337635`. The archive, scripts and evidence are in `app/.artifacts/native-portion-discover-r33-20261209/`.

### Returning to a bilingual portion after resource activation

The native `--portion-activation` regression installs a managed translation fixture through the file picker. The widescreen run activates it from the import result. The portrait run opens the next range from a completed portion and activates a second translation direction from the installed release detail. The test observes the activation command before WebDriver closes and restarts the application with the same profile. It checks that the engine opens the selected release and that its deterministic runner returns a newly available translation.

Both frontends reopen the edited range in a later source window and retain the reference language and visible source sentence within three CSS pixels. Returning from the reopened portrait preview restores the originating completion and its exact saved checkpoint. The preview creates no practice records. A later launch opens My Practice after the one-time return has been consumed.

| Frontend | Widescreen | Portrait |
| --- | --- | --- |
| Web | [Restored Chinese preview](web-portion-translation-restored-wide.png) | [Restored English preview](web-portion-translation-restored-portrait.png) |
| Flutter | [Restored Chinese preview](flutter-portion-translation-restored-wide.png) | [Restored English preview](flutter-portion-translation-restored-portrait.png) |

### Typed and traversed sentences

The native `--portion-coverage` test resumed the first sentence of *I Am a Cat* in both layouts. It typed the first unit, skipped `は` with the keyboard, and completed the remaining units. The completion excerpt and Article review marked that exact unit with the original sentence intact. The next draft began at sentence 2 and reported one traversed sentence and zero fully typed sentences in both preview modes. After starting a replacement run, the archived review retained the first run's mark and both checkpoints kept their separate identities.

The same test then completed sentence 3 and left sentence 5 unfinished. Ordinary work entry still resolved to sentence 5. Opening `选择下一段` from the original completion by keyboard selected sentence 2 alone, with Back focused. Returning by keyboard restored the completion button and its position within two pixels. Both layouts preserved the saved sessions and checkpoints. The Rust prototype regression also checked both target placement preferences and explicit selection across the covered sentence, using both bundled long works.

The native run entered Article review by keyboard from the completion sheet and from the first sentence's completed-portion row in My Practice. Back returned to the corresponding Review action in each case. With sentences 1 and 3 both listed, the test scrolled the list before opening sentence 1 and verified that Back restored its focused row within two pixels in both layouts. The saved sessions and checkpoints were identical after the round trips.

The engine regression restored the saved progress from a backup, kept the distinct typed, skipped, and automatic dispositions, and upgraded a skipped sentence after it was fully typed in an overlapping portion. A legacy store with missing attempt evidence kept the same traversed total and reported the unverifiable sentences separately.

| Screen | Web | Flutter |
| --- | --- | --- |
| Portion completion | [Widescreen](web-portion-coverage-completion-wide.png) and [portrait](web-portion-coverage-completion-portrait.png) | [Widescreen](flutter-portion-coverage-completion-wide.png) and [portrait](flutter-portion-coverage-completion-portrait.png) |
| Passage review | [Widescreen](web-portion-coverage-review-wide.png) and [portrait](web-portion-coverage-review-portrait.png) | [Widescreen](flutter-portion-coverage-review-wide.png) and [portrait](flutter-portion-coverage-review-portrait.png) |
| Next portion | [Widescreen](web-portion-coverage-next-wide.png) and [portrait](web-portion-coverage-next-portrait.png) | [Widescreen](flutter-portion-coverage-next-wide.png) and [portrait](flutter-portion-coverage-next-portrait.png) |
| Bilingual next portion | [Widescreen](web-portion-coverage-bilingual-wide.png) and [portrait](web-portion-coverage-bilingual-portrait.png) | [Widescreen](flutter-portion-coverage-bilingual-wide.png) and [portrait](flutter-portion-coverage-bilingual-portrait.png) |
| Next unread range before covered text | [Widescreen](web-portion-next-unread-wide.png) and [portrait](web-portion-next-unread-portrait.png) | [Widescreen](flutter-portion-next-unread-wide.png) and [portrait](flutter-portion-next-unread-portrait.png) |
| Completed portion focused after returning from review | [Widescreen](web-portion-review-return-wide.png) and [portrait](web-portion-review-return-portrait.png) | [Widescreen](flutter-portion-review-return-wide.png) and [portrait](flutter-portion-review-return-portrait.png) |
| Archived passage | [Widescreen](web-portion-coverage-archive-wide.png) and [portrait](web-portion-coverage-archive-portrait.png) | [Widescreen](flutter-portion-coverage-archive-wide.png) and [portrait](flutter-portion-coverage-archive-portrait.png) |

### Revisiting a finished work

The native `--portion-revisit` test used the first eight sentences of *I Am a Cat*. With eight traversed sentences and seven fully typed, the finished editor opened at the original skipped sentence. Selecting it and returning to completion left the saved checkpoints and acceptance order intact. Selecting it again in bilingual mode opened an editable single-sentence draft. Confirming the draft opened a fresh run of the same pinned range and retained the original session in the archive. Typing the sentence raised fully typed coverage to eight.

The Flutter test compared the first source sentence before and after switching to bilingual in each layout. Its text remained within the sheet and its offset from the visible sheet edge stayed within two pixels for the empty and selected drafts.

| View | Web | Flutter |
| --- | --- | --- |
| Finished work | [Widescreen](web-portion-revisit-preview-wide.png) and [portrait](web-portion-revisit-preview-portrait.png) | [Widescreen](flutter-portion-revisit-preview-wide.png) and [portrait](flutter-portion-revisit-preview-portrait.png) |
| Selected single-language draft | [Widescreen](web-portion-revisit-selected-wide.png) and [portrait](web-portion-revisit-selected-portrait.png) | [Widescreen](flutter-portion-revisit-selected-wide.png) and [portrait](flutter-portion-revisit-selected-portrait.png) |
| Finished bilingual preview | [Widescreen](web-portion-revisit-bilingual-preview-wide.png) and [portrait](web-portion-revisit-bilingual-preview-portrait.png) | [Widescreen](flutter-portion-revisit-bilingual-preview-wide.png) and [portrait](flutter-portion-revisit-bilingual-preview-portrait.png) |
| Selected bilingual draft | [Widescreen](web-portion-revisit-bilingual-selected-wide.png) and [portrait](web-portion-revisit-bilingual-selected-portrait.png) | [Widescreen](flutter-portion-revisit-bilingual-selected-wide.png) and [portrait](flutter-portion-revisit-bilingual-selected-portrait.png) |

## Daily planning, Discover and Storage

Both frontends selected BBC News World through the Discover filter and displayed its configured difficulty and publication date. Switching to Wikipedia Featured displayed its dates, and opening a selected item saved the attributed excerpt. [Web portrait](web-wiki-filter-portrait.png) · [Flutter portrait](flutter-wiki-filter-portrait.png)

The native `--planning` run exercised both frontends. It reads the baseline estimate, changes the number and verifies the new forecast and per-language saved target. It opens the paste and local file forms, types a pasted article through the normal study screen, verifies the storage category total, and edits a feed source before checking Discover search. The engine tests also cover UTF-8 text and Markdown import, personal pace after restart, and reuse of cached feed previews. The live HTTPS check imported a public article and obtained items from six configured feeds. The NHK Easy endpoint returned HTTP 401 and the VOA source failed at the TLS endpoint in that run.

At 360 and 1320 pixels wide, both compiled frontends in Chromium transferred a legacy Japanese target to the shared profile. Cancel preserved the saved amount. Changing the unit to words, setting 145 and enabling the above-target preference updated the forecast and persisted all three values after Save. Reload restored the editor values, and opening *I Am a Cat* used the saved target to plan its next range. Engine tests verify per-language defaults, pinned drafts, portable backup and rejection of stale legacy values after restore.

At 430 and 1320 pixels wide, Chromium checks kept a fractional entry visible as invalid across language changes and left the saved amount intact after Cancel. Delayed results and errors for superseded forecasts left the current estimate visible. The current estimate shows whether it uses the learner’s saved pace. A save that completed after navigating away kept a newly opened language editor in place. Save and Cancel restored keyboard focus to the originating Settings row. The local GTK portion of the planning smoke test also exercised invalid input, a recomputed duration and the saved target used by the portion planner.

Both compiled frontends opened Other local data from Storage in Chromium. At 360 and 1320 pixels wide, the occupied total and all three estimated amounts appeared beside their labels and shared a right-aligned value column. The 360-pixel English run kept the amounts visible beside the wrapped labels. Back returned to Storage.

At 430 and 1320 pixels wide, both compiled frontends opened Storage Management from Settings and Resources. Keyboard Back restored the originating control, including the selected article row, the article cache heading action, the Other local data row, and the link from a recording set to its owning pack. A simulated inventory refresh updated the occupied size of the focused article and removed a preceding entry while keeping focus on the same article. Removing the selected article from the inventory showed its unavailable status in details and moved focus to Back when the article row was gone. The native cache action run also checked keyboard return from the overview and article detail, then exercised trimming, clearing and rebuilding. [Article cache actions](#article-cache-actions)

| View | Web | Flutter |
| --- | --- | --- |
| Daily study amount | [Widescreen](web-daily-wide.png) and [portrait](web-daily-portrait.png) | [Widescreen](flutter-daily-wide.png) and [portrait](flutter-daily-portrait.png) |
| Pasted article, portrait | [Screenshot](web-import-paste-portrait.png) | [Screenshot](flutter-import-paste-portrait.png) |
| Local article file, portrait | [Screenshot](web-import-file-portrait.png) | [Screenshot](flutter-import-file-portrait.png) |
| Storage, widescreen | [Screenshot](web-storage-wide.png) | [Screenshot](flutter-storage-wide.png) |
| Storage, portrait | [Screenshot](web-storage-portrait.png) | [Screenshot](flutter-storage-portrait.png) |
| Other local data | [Widescreen](web-storage-other-wide.png) and [portrait](web-storage-other-portrait.png) | [Widescreen](flutter-storage-other-wide.png) and [portrait](flutter-storage-other-portrait.png) |

## Article import editor

The native `--article-import-navigation` check covers the paste, local file and URL modes at 430 and 1320 pixels wide. Switching mode or learning language preserves the pasted title and passage. The system chooser cancellation event and a rejected replacement leave the valid file selected with focus on Choose File. A controlled URL failure retains the address and returns focus to Fetch Article for retry. Back and Cancel restore the original Discover action or search field with its filter and scroll position. The widescreen feed fixture returns from a failed import to the same preview action. Saving a pasted article opens its overview, and returning keeps the practice sessions and Discover filter in place.

The URL retry fixture first returns a temporary network failure and then an access denial. Both frontends show the localized restriction and publisher link on the second result and preserve the address and retry focus. The widescreen feed fixture exercises the distinct publisher terms message and returns to the same cached headline action.

| Form state | Web | Flutter |
| --- | --- | --- |
| Preserved text draft | [Widescreen](web-article-import-text-wide.png) and [portrait](web-article-import-text-portrait.png) | [Widescreen](flutter-article-import-text-wide.png) and [portrait](flutter-article-import-text-portrait.png) |
| Previous file after rejecting a replacement | [Widescreen](web-article-import-file-wide.png) and [portrait](web-article-import-file-portrait.png) | [Widescreen](flutter-article-import-file-wide.png) and [portrait](flutter-article-import-file-portrait.png) |
| Publisher access restricted | [Widescreen](web-article-import-url-wide.png) and [portrait](web-article-import-url-portrait.png) | [Widescreen](flutter-article-import-url-wide.png) and [portrait](flutter-article-import-url-portrait.png) |

### Pointer fetch failure and keyboard retry

The native RC4 Flutter package did not refocus Fetch Article after a pointer-driven URL failure. Pressing Enter caused no further request after a 503 from a manually entered address or a 403 from a cached feed item. Both compiled clients replayed these failures through the real Linux daemon and a controlled HTTPS transport at 1320 × 880 and 430 × 820. After the Flutter fix, Enter immediately retries both cases. Escape restores the exact typed address or the original feed opener, and the publisher notice keeps its external link. The failed requests create no practice sessions.

The full Web article-navigation smoke passes both layouts and the full Flutter smoke passes widescreen. The broader Flutter portrait harness still times out while preparing its synthetic Discover search draft, as it did before the change. The separate portrait run uses real keystrokes and covers both retry and return paths.

## Widescreen Discover preview

Both Linux frontends previewed the exact bundled short lesson with its editorial translations and the complete Soseki work with its own opening and counts. The tests opened the lesson overview and the work portion editor from their respective panes, cleared a selection hidden by a search, and verified direct opening in portrait. A feed preview displayed the cached headline and publication metadata. The Web smoke then explicitly opened the publisher excerpt. [Wikipedia feed preview](web-discovery-feed-preview-wide.png)

| Screen | Web | Flutter |
| --- | --- | --- |
| Short lesson | [Widescreen](web-discovery-lesson-preview-wide.png) | [Widescreen](flutter-discovery-lesson-preview-wide.png) |
| Complete work | [Widescreen](web-discovery-work-preview-wide.png) | [Widescreen](flutter-discovery-work-preview-wide.png) |

### Public feed articles offline

On December 8, 2026, the native engine refreshed 33 BBC World headlines, then saved a current article as 26 sentences across 23 paragraphs. The study text excluded the headline, image captions and related topics. The saved revision retained the byline, original link, publication date and the B2–C1 designation from the feed. [BBC World feed listing](https://operations.bbc.co.uk/platform/feeds/UkNews.htm) · [Sample article](https://www.bbc.co.uk/news/articles/cmp3e89w1k08o)

Both Linux frontends showed one study entry for the saved revision while its headline remained in the feed cache. Searching and selecting BBC World preserved the entry. Widescreen showed its exact revision, sentence count and time estimate. Portrait reopened it for portion planning and Study while offline, where both frontends displayed the dedicated translation provenance. The Web run also verified that clicking the source filter immediately after typing opens the filter and preserves the query.

With only the loopback interface available, revision 13 of the expanded pack supplied indexed ECDICT lookups. A CPU CTranslate2 conversion of English–Chinese OPUS-MT translated all 26 sentences locally. The engine recorded all 3,854 planned keystrokes without errors and generated a review with 550 dictionary sense entries and their passage occurrences. After renaming and disabling the feed, reopening the saved article returned the same revision and original source details. An engine restart restored the completed checkpoint and cached translations. [OPUS-MT English–Chinese model](https://huggingface.co/Helsinki-NLP/opus-mt-en-zh)

On December 10 at 01:00 China Standard Time, the exact RC10 Web archive daemon refreshed 36 BBC World previews and used `importArticle` with the published expanded r35 pack and the first feed entry. The saved `en-zh-CN` revision carried the original and final HTTPS URL, BBC source and item identifiers, the publication date and B2–C1 difficulty. Each of the two `unshare -Urn` runs verified that loopback was its only network interface. The first reopened the pinned revision and completed all 15 sentences and 2,398 planned keys with no errors. The second confirmed the exact source body digest, input-plan identifier and completed checkpoint. This run used the release daemon directly. Its driver, attribution and checkpoints are retained in `app/.artifacts/public-live-rc10-20261210/`. [BBC article](https://www.bbc.co.uk/news/articles/c54gn4yvp32jo)

The official NHK main RSS endpoint returned seven current Japanese headlines. A linked News Web article prompted readers to confirm the publisher's terms. The engine returned `article_access_required` before saving a revision. Both clients displayed the localized message and the publisher link without adding a library entry. The legacy NHK Easy JSON endpoint returned HTTP 401 and the default source is disabled. [NHK main RSS](https://www.nhk.or.jp/rss/news/cat0.xml)

#### Atom alternate links and scoped XML Base

The earlier compiled Web client cached the wrong relative link when a feed supplied `xml:base`. The post-RC5 daemon uses the downloaded address after a redirect, applies the feed, entry and link scopes, and retains the publisher entry ID. The controlled Chromium fixture opened the resulting article with the correct text and source URL. A malformed scope still allowed an absolute alternate. A private first link was skipped and a valid second alternate used the existing HTTP-to-HTTPS normalization. An entry with only a private URL was omitted, and the fixture recorded no request to it.

A subsequent refresh rotated the source to zero previews. After reloading, the saved item still opened from the same source filter, with an identical revision and without any additional network requests. The focused Rust suite passed all 59 article tests, with 15 opt-in tests skipped. [Atom XML Base](https://www.rfc-editor.org/rfc/rfc4287.html#section-2)

#### Refreshing while an older cache read is pending

In both earlier frontends, returning from a selected feed article and immediately refreshing could let the delayed cached list replace the newer result on screen. The SQLite cache still held the current result. A separate Flutter check showed that refreshing an empty feed hid the selected preview and that the old selection reopened automatically when the item returned.

Both rebuilt Chromium clients held a `listFeedArticles` response from the real r33 daemon, applied a successful refresh, then released the held response. The new headline remained visible and the original Japanese profile and source selection stayed active. SQLite retained the new snapshot. Both clients also cleared the selected preview when the source became empty and kept it closed when the headline returned.

#### Failure from a superseded Discover cache read

The RC6 frontends reported an operation failure if delivery of an older `listFeedArticles` call failed after a completed refresh. Chromium first read the old payload from the real r33 daemon, refreshed the fixture source normally, then rejected delivery of the held cache reply. Both rebuilt clients retained the replacement headline and the selected Japanese source without displaying a stale error. Rejecting the still-current cache reply separately displayed the normal error and kept the existing rows. Both tests used compiled UIs, a controlled Atom source and a real engine; `app/.artifacts/discover-cache-error-r33-20261209/` contains the four runs, traces and captures.

#### Feed errors after a Discover language change

The earlier Web client reported failures from an older Japanese source-list or refresh request after the learner switched to English Discover. In Chromium at 430 and 1320 pixels the test held actual responses, used the real learning-language chooser, then rejected delivery after English headlines appeared. The corrected Web client kept the English headlines and ignored the obsolete Japanese failure. Both widths still reported separate errors from the current English list and refresh operations and kept the visible records. The real r33 engine used loopback-only controlled Atom sources. The logs and runner are in `app/.artifacts/discover-language-errors-r33-20261209/`.

The same-host RC7 native Web installer reproduced both stale errors at both widths. The `f4e8558` native WebKitGTK diagnostic build ignored the stale deliveries, preserved the selected English source and kept showing errors for the current English operations. The first control run used an older provenance assertion and stopped before interaction. Its corrected repeat and the two diagnostic layouts passed. The package, report, runner and traces are in `app/.artifacts/native-portion-discover-r33-20261209/`.

#### Cold Discover URL entry in the RC6 Web package

The native RC6 Web package could replace part of an address during initial Discover loading at 430 and 1320 pixels. A deterministic WebKitGTK run held the actual `listFeedArticles` reply while WebDriver keyboard actions typed `https:`. The field selection was `[6, 6]` before release and `[0, 6]` after re-render. Continuing to type replaced the prefix. The native focused 403 and 503 retry tests passed on both frontends and widths after the initial source list was ready. The trace, regression procedure and captures are in `app/.artifacts/candidates/0.1.5-rc.6/linux/verification/native-cold-discover-url.md`.

At both widths in Chromium, the earlier draft reset the caret or backward selection to `[0, 0]`. The corrected Web client kept the focus and preserved `[6, 6]` and the backward `[4, 6]` selection across the replaced field. Continuing on the keyboard entered the complete address and opened the matching URL import editor in all four runs. The runner and captures are in `app/.artifacts/discover-search-caret-r33-20261209/`.

The native diagnostic Debian package from `851a6b31660eb0b06f419362730b1f8df5f4b4b4` reproduced the corrected behavior in WebKitGTK at 1320 × 880 and 430 × 820. It sent one complete address to the controlled publisher and retained the exact fetched body and provenance. Both widths also passed cold URL entry, 403 and 503 retries and Escape return without a practice session. Its SHA-256 is `99fe4ecb77fe46d06f273267f42ebb56e5e49ece8d8c76a602e67322de6dcfd9`. The diagnostic package, JSON data and runner are in the `native/` directory of the same evidence. The build and extracted scratch consumed approximately 3.1 GiB and were reclaimed after verification.

#### Atom publication dates

The controlled Atom entry announces an October 6 update followed by an October 3 publication date. The earlier daemon showed October 6 in Discover and stored it in the imported revision. The draft shows and stores October 3, uses the update time for entries that supply only that value, and keeps the original publication provenance after reopening the saved version offline. Twelve focused feed tests passed, including either element order and an invalid publication field. [Atom publication and update fields](https://www.rfc-editor.org/rfc/rfc4287.html#section-4.2.9)

| Publisher terms prompt | Web | Flutter |
| --- | --- | --- |
| Widescreen | [Screenshot](web-import-publisher-wide.png) | [Screenshot](flutter-import-publisher-wide.png) |
| Portrait | [Screenshot](web-import-publisher-portrait.png) | [Screenshot](flutter-import-publisher-portrait.png) |

### Japanese and Korean Discover sources

The Linux daemon refreshed ten Japanese Wikipedia entries, 30 Korean Wikipedia featured entries and 20 KBS WORLD Radio Korean entries on December 8, 2026. The English Wikipedia refresh and import also passed. The Japanese excerpt kept the publisher's date and the Korean encyclopedia introduction retained its contributor credit and article link. The KBS feed displayed its publication date and decoded headline punctuation. Its saved passage excluded the standalone photo credit and recommendation area. [Japanese Wikipedia feed](https://ja.wikipedia.org/w/api.php?action=featuredfeed&feed=featured&feedformat=atom) · [Korean Wikipedia featured articles](https://ko.wikipedia.org/wiki/위키백과:알찬_글) · [KBS WORLD Radio feed catalog](https://world.kbs.co.kr/service/about_rss.htm?lang=k)

Web and Flutter selected each source in Discover, refreshed it, and opened the first result. After reloading the frontend, both builds opened the identical saved revision under the same source with external network fetches disabled. The published preview retained its date where available. The Korean featured category displayed its source and title without a publication date.

| Source | Web | Flutter |
| --- | --- | --- |
| Japanese Wikipedia | [Portrait](web-discover-wikipedia-ja-portrait.png) | [Portrait](flutter-discover-wikipedia-ja-portrait.png) |
| Korean Wikipedia | [Widescreen](web-discover-wikipedia-ko-wide.png) | [Widescreen](flutter-discover-wikipedia-ko-wide.png) |
| KBS WORLD Radio | [Widescreen](web-discover-kbs-wide.png) | [Portrait](flutter-discover-kbs-portrait.png) |

### Removing and recovering offline article copies

The Rust regression exercises the offline-copy operations on deterministic public-article records. Removal refuses articles with an open practice run or a retained sentence note, and keeps pasted articles available. The permitted removal drops the locally stored body and its derived analysis and advances the cache generation. A missing publisher response leaves the saved source available for retry. Matching downloaded content restores the original revision, while changed content appends a revision and keeps the earlier body unavailable. Exporting and restoring a portable backup preserves both revision states. This test substitutes the downloaded content after retrieval.

The native `--offline-article-copies` runs use the ordinary import and recovery operations with deterministic HTTPS responses for *Moby-Dick* and *Typee*. Keyboard entry focuses Cancel. Cancel returns to Manage offline copy, and confirming moves focus to Download offline copy without fetching the publisher. The removed result retains its source when the same headline appears again. A failed download keeps the original revision available for retry. A matching response restores the original revision, and a changed response opens the newer revision in Discover. *Typee* keeps its practice session and shows the protected status.

A fixture feed refresh returns HTTP 401 to the native transport. The source reports `public_access_denied` and its saved preview remains in the result. The article download separately returns HTTP 503, then HTTP 403. Both clients show the publisher link with the 403 message and keep the removed revision available until successful recovery. Rust tests exercise denial after redirects for the desktop response reader and the raw mobile HTTP reader.

In Chromium, both frontends kept *Moby-Dick* between a newer and an older import under Custom imports. The position survived removal, a failed download, same-revision recovery, reload and recovery into revision 2. Removing the selected article closed the widescreen preview. Recovering the same revision left it closed and kept the practice list empty.

| State | Web | Flutter |
| --- | --- | --- |
| Confirm removal | [Widescreen](web-offline-copy-confirm-wide.png) and [portrait](web-offline-copy-confirm-portrait.png) | [Widescreen](flutter-offline-copy-confirm-wide.png) and [portrait](flutter-offline-copy-confirm-portrait.png) |
| Download after removal in the original position | [Widescreen](web-offline-copy-removed-wide.png) and [portrait](web-offline-copy-removed-portrait.png) | [Widescreen](flutter-offline-copy-removed-wide.png) and [portrait](flutter-offline-copy-removed-portrait.png) |
| Download denied by publisher | [Widescreen](web-offline-copy-access-denied-wide.png) and [portrait](web-offline-copy-access-denied-portrait.png) | [Widescreen](flutter-offline-copy-access-denied-wide.png) and [portrait](flutter-offline-copy-access-denied-portrait.png) |

### Reopening saved public URLs in Discover

Linux Chromium used a controlled HTTPS redirect to a *Moby-Dick* excerpt in each compiled frontend. Cancel kept the entered address and the original source filter. Import saved the requested and resolved addresses. Back from the overview kept the search text and showed the saved article. Both address forms and their fragments matched that revision. With retrieval disabled after the first import, submitting the saved address opened the overview directly and repeating the import returned the same revision without an additional network request or practice session. After removal, the same search exposed Download offline copy. The Rust regression also verifies a normalized host, default HTTPS port, and preservation of both addresses on the removed record.

| State | Web | Flutter |
| --- | --- | --- |
| Saved result with the URL in search | [Widescreen](web-discover-saved-url-wide.png) and [portrait](web-discover-saved-url-portrait.png) | [Widescreen](flutter-discover-saved-url-wide.png) and [portrait](flutter-discover-saved-url-portrait.png) |
| Removed result with the URL in search | [Widescreen](web-discover-removed-url-wide.png) and [portrait](web-discover-removed-url-portrait.png) | [Widescreen](flutter-discover-removed-url-wide.png) and [portrait](flutter-discover-removed-url-portrait.png) |

### Public HTML landmarks

The Linux daemon imported the GNU Project's *Selling Free Software* from its public HTTPS URL on December 8, 2026. The page declares its main content on a `div` landmark. The saved revision contained 29 blocks and 67 sentences, kept prose from the first heading through the last sentence, and excluded the site's language list and footer navigation. With `curl` unavailable, a second daemon restored the same saved body, source URL, input plan and partially entered key. HTML regressions also cover nested `articleBody` markup, inline links, consecutive breaks and anchored Japanese readings. [Live sample](https://www.gnu.org/philosophy/selling.html)

### Public HTML headline and byline

The native Linux `--structured-article` smoke test imported the opening of *Moby-Dick* from a deterministic HTTPS fixture. A page entity identified the article and its author by reference in the JSON-LD graph, alongside a recommendation for another work. The earlier build used the generic document title and an empty byline. Both current frontends saved *Moby-Dick*, Herman Melville and the exact opening, then relaunched with publisher retrieval disabled. Discover and the article overview displayed the saved title and author at 1320 and 430 pixels. The fetch count remained one and the practice session list stayed empty. Rust regressions also cover explicit HTML metadata precedence and ambiguous or unrelated article nodes.

| View | Web | Flutter |
| --- | --- | --- |
| Discover | [Widescreen](web-structured-article-discover-wide.png) and [portrait](web-structured-article-discover-portrait.png) | [Widescreen](flutter-structured-article-discover-wide.png) and [portrait](flutter-structured-article-discover-portrait.png) |
| Article overview | [Widescreen](web-structured-article-overview-wide.png) and [portrait](web-structured-article-overview-portrait.png) | [Widescreen](flutter-structured-article-overview-wide.png) and [portrait](flutter-structured-article-overview-portrait.png) |

## Resource archive transfer

The Linux native picker selected a local starter release in both frontends. The runs canceled the first validated preview, then selected and installed the file in portrait. The inventory gained the installed release and the source archive remained available. Rust tests exercised checksum failure after a preview, unexpected paths, cancellation, replay, and active release discovery.

| View | Web | Flutter |
| --- | --- | --- |
| Archive review, widescreen | [Screenshot](web-pack-import-wide.png) | [Screenshot](flutter-pack-import-wide.png) |
| Archive review, portrait | [Screenshot](web-pack-import-portrait.png) | [Screenshot](flutter-pack-import-portrait.png) |
| Installed result, portrait | [Screenshot](web-pack-result-portrait.png) | [Screenshot](flutter-pack-result-portrait.png) |

## Dictionary exchange packages

Both Linux packages built from `9565427` opened the same 20,480-byte Korean exchange archive through the native picker, compiled its 15 genuine KRDict lookup rows, and reported 31,910 bytes for the installed release. The installed manifest retained the original archive SHA-256 and recorded an independent checksum for the generated database. In-app restart activated the compiled release. Word Detail showed `krdict-entry:40295:1` beside the dictionary attribution and definition for the library word in the Korean dialogue.

Both frontends kept the default source copy, retained an archive changed after review, and moved an unchanged test copy to Trash after a successful opt-in import. The in-progress screen check held the submit call to exercise Cancel. The Rust regression separately canceled an active preparation before publication and confirmed the stage did not replace the selected release.

A Web package run also compiled all 47,379 Korean lookup rows from the verified starter pack, with 4,597 distinct headword and reading pairs. The 12,267,520-byte exchange archive produced a 9,956,538-byte installation. The original estimate was 4,735,436 to 61,426,791 bytes. SQLite used the composite lookup index on target, reference and search, followed by the form and evidence keys. The preview captures use the measured-page estimate described below. [Exchange format and size contract](../../design/architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats)

| View | Web | Flutter |
| --- | --- | --- |
| Exchange review | [Widescreen](web-exchange-preview-wide.png) and [portrait](web-exchange-preview-portrait.png) | [Widescreen](flutter-exchange-preview-wide.png) and [portrait](flutter-exchange-preview-portrait.png) |
| Cancel the build | [Widescreen](web-exchange-building-wide.png) | [Widescreen](flutter-exchange-building-wide.png) |
| Installed result | [Widescreen](web-exchange-installed-wide.png) and [portrait](web-exchange-installed-portrait.png) | [Widescreen](flutter-exchange-installed-wide.png) and [portrait](flutter-exchange-installed-portrait.png) |
| Source changed after review | [Widescreen](web-exchange-changed-source-wide.png) | [Widescreen](flutter-exchange-changed-source-wide.png) |
| Opt-in Trash result | [Portrait](web-exchange-approved-trash-portrait.png) | [Portrait](flutter-exchange-approved-trash-portrait.png) |
| Dictionary source locator after restart | [Widescreen](web-exchange-locator-wide.png) and [portrait](web-exchange-locator-portrait.png) | [Widescreen](flutter-exchange-locator-wide.png) and [portrait](flutter-exchange-locator-portrait.png) |

## Resource import estimate and recovery

The Korean starter and expanded archives use the original KRDict rows and the original starter dialogue. The starter archive uses the in-memory page measurement. The expanded archive uses bounded sample windows. Its installed database retains the 22 publisher glosses containing tabs.

| Archive | Lookup rows | Estimated installed bytes | Measured installed bytes |
| --- | ---: | ---: | ---: |
| Korean starter | 47,379 | 9,955,297 to 9,960,551 | 9,956,538 |
| Korean expanded | 390,210 | 78,456,802 to 135,998,571 | 91,258,046 |

Both Linux packages built from `ed043b7` committed a Korean exchange import with Trash selected and a local Qwen2.5-1.5B companion import with the default source retention. The test withheld each successful IPC response and closed the application. Reopening the same profile restored the result, including the measured bytes and the original source outcome. The imported release was already running at that point and the result offered Done. Replaying the original token returned the exact receipt. Done cleared the frontend handoff while the engine retained the receipt. The regression tests also cover interruption before writing the selection, interruption while invoking Trash, and replay after later resource actions.

| Recovered result | Web | Flutter |
| --- | --- | --- |
| Dictionary exchange archive | [Widescreen](web-exchange-restored-wide.png) and [portrait](web-exchange-restored-portrait.png) | [Widescreen](flutter-exchange-restored-wide.png) and [portrait](flutter-exchange-restored-portrait.png) |
| Managed inference companion | [Widescreen](web-exchange-model-restored-wide.png) and [portrait](web-exchange-model-restored-portrait.png) | [Widescreen](flutter-exchange-model-restored-wide.png) and [portrait](flutter-exchange-model-restored-portrait.png) |

## Favorites and study notes

The Linux `--personal` runs opened language elements from passage review, saved a word and note, returned to the exact source sentence, and confirmed that removing the favorite leaves the note available. The core tests cover a shared dictionary sense across two articles, an occurrence-specific note after cache clearing and restart, and note preservation through backup and restore.

With starter pack revision 17, both Linux frontends open a saved source with the keyboard and return focus to the source row at the same vertical position. The note editor saves the same draft and sentence attachment after the round trip. A fixture for an unavailable original verifies focus on the status, a visible retained excerpt, and return to the saved source row. The `--studied-elements` and `--related-expressions` runs also exercise keyboard return from a cross-article occurrence and a related construction's original sentence.

Both Linux `--studied-elements` runs save `そこ` from Related expressions before it has a source sentence and add an item-level note. They reopen it in Favorites, confirm that canceling the favorite preserves the note, and verify that no original-sentence attachment is offered yet. The portable-backup test restores the snapshot and note, clears cached analysis, and reopens the saved item with the exact live sense removed from the installed dictionary. A separate regression verifies that a later study occurrence uses the same item ID and accepts an occurrence-specific note.

The `--personal` runs open Edit Note from Word Detail with the keyboard and focus Back in the editor. Widescreen Back and portrait Cancel return to the visible Edit Note action without creating a note. Saving after a round trip through the original sentence and its overview restores focus to Edit Note and retains the draft text and its source attachment.

The Linux runs also reopen an existing note from Favorites in both layouts. Back receives focus, and canceling a draft edit returns to the same note's Edit action at its previous reading position. The portrait Cancel and Save Note buttons have equal widths. A saved source fixture marks the original as unavailable. The editor omits its source action and saves edited text with the original attachment intact. Deleting the last note in an emptying Notes list restores focus to the Notes tab.

Both compiled browser frontends also passed the complete `--personal` workflow with starter revision 31. At 390 by 740 pixels, scrolling exposed the entire equal-width actions row above bottom navigation. The Flutter semantics tree reports the visible part of a control while the row is partially below the scrolling boundary. The smoke check measures the controls after revealing them and then verifies the note's source round trip and return focus.

Both frontends remove the favorite immediately while the first note is open. The editor keeps the draft and opens the original sentence from its pinned revision. In portrait, the run restores the favorite, removes it again, and cancels the draft. In widescreen, it saves the note under Notes with the same occurrence attachment. The engine tests verify duplicate requests, persistence after restart, and removal of temporary editor context on cancel and backup restore.

| View | Web | Flutter |
| --- | --- | --- |
| Language elements | [Widescreen](web-personal-elements-wide.png) and [portrait](web-personal-elements-portrait.png) | [Widescreen](flutter-personal-elements-wide.png) and [portrait](flutter-personal-elements-portrait.png) |
| Note editor | [Widescreen](web-personal-note-wide.png) and [portrait](web-personal-note-portrait.png) | [Widescreen](flutter-personal-note-wide.png) and [portrait](flutter-personal-note-portrait.png) |
| Focus restored to Edit Note | [Widescreen](web-personal-note-return-wide.png) and [portrait](web-personal-note-return-portrait.png) | [Widescreen](flutter-personal-note-return-wide.png) and [portrait](flutter-personal-note-return-portrait.png) |
| Focus restored to an existing note in Favorites | [Widescreen](web-personal-favorite-note-return-wide.png) and [portrait](web-personal-favorite-note-return-portrait.png) | [Widescreen](flutter-personal-favorite-note-return-wide.png) and [portrait](flutter-personal-favorite-note-return-portrait.png) |
| First note draft after removing a favorite | [Widescreen](web-personal-unfavorited-note-wide.png) and [portrait](web-personal-unfavorited-note-portrait.png) | [Widescreen](flutter-personal-unfavorited-note-wide.png) and [portrait](flutter-personal-unfavorited-note-portrait.png) |
| Favorites | [Widescreen](web-personal-favorites-wide.png) and [portrait](web-personal-favorites-portrait.png) | [Widescreen](flutter-personal-favorites-wide.png) and [portrait](flutter-personal-favorites-portrait.png) |
| Keyboard focus in a saved source | [Widescreen](web-personal-source-keyboard-wide.png) and [portrait](web-personal-source-keyboard-portrait.png) | [Widescreen](flutter-personal-source-keyboard-wide.png) and [portrait](flutter-personal-source-keyboard-portrait.png) |
| Article Overview from a saved source | [Widescreen](web-personal-overview-wide.png) and [portrait](web-personal-overview-portrait.png) | [Widescreen](flutter-personal-overview-wide.png) and [portrait](flutter-personal-overview-portrait.png) |
| Dictionary word saved before a source occurrence | [Widescreen](web-saved-catalog-word-wide.png) and [portrait](web-saved-catalog-word-portrait.png) | [Widescreen](flutter-saved-catalog-word-wide.png) and [portrait](flutter-saved-catalog-word-portrait.png) |

The `--personal` runs reopen Article Overview from a saved source and from a note draft. The overview shows the entire pinned lesson and its available summary. Back stops the passage recording and restores focus and scroll to the source action. Editing a local article into a new revision leaves the saved link pointing to the earlier text, and the practice-session list is identical before and after opening it. In `--summary-translation-retry`, the English translation is prepared from a saved source overview after slimming while the validated summary stays visible.

The saved-source view shows the credited author and publisher and emphasizes `猫` inside `吾輩は猫である。`. The related-expression check resolves the `です` span inside `鳥です。`. Backup tests verify that captured credit survives archive restore and an unavailable original, and that older anchor records can recover credit from a matching retained revision.

### Saved-source playback lifecycle

Both exact RC10 Chrome archives opened a saved sentence from *I Am a Cat*, started its real 2.13-second clip and returned to the same source opener by keyboard. The media clock kept advancing after Back in both frontends. Both rebuilt UIs, paired with the unchanged RC10 daemons and starter r35, paused the clip before it ended at widths of 430 and 1,320 pixels. All four returned to the source opener and left the practice checkpoint identical. The broader Web `--personal` replay passed the new saved-source playback assertion as well. Native shell qualification remains open.

The Flutter baseline also started playback if the engine's pinned audio reply arrived after its source page had been replaced by Overview. A replay held the genuine overview and media replies, delivered Overview first and released the audio second. The revised Flutter UI created no audio element after the transition, and the checkpoint stayed identical. See the media event logs, captured frames, source checkpoint and controlled request driver under `app/.artifacts/speaker-parity-rc10-20261210/`.

### Flutter Personal return geometry

The exact RC10 Chrome Flutter build returned focus to the same source action after Back from Overview while the reported vertical bounds changed from 450 to 316 and from 361 to 316 on two compact paths. The screenshots before and after each round trip matched byte for byte. Browser document scroll, viewport and the selected source stayed the same. The smoke compares the rendered viewport on compact Flutter browser, and it retains the keyboard focus and checkpoint assertions. The previous coordinate assertion still covers native and wide layouts. Compact traces and captures (`app/.artifacts/rc10-flutter-personal-source-return-20261210/`)

In wide Flutter Favorites the 1,320 × 680 content viewport left a saved note with a visible edit button after the scroller reached 45 of 45 pixels. The earlier driver required the note center above 600 pixels, although its minimum reachable center was 615. A real wheel and the original synthetic event reached the same position. The current driver checks the actual note and its visible adjacent button. Both exact RC10 Flutter browser and Debian runs reopened the original note, restored Edit focus on cancel and kept the saved text. A combined Chrome run with the original RC10 UI reached the new saved-source audio assertion and reproduced the known playback defect. The first combined draft run reached a separate Notes save-focus timeout. Wide geometry comparison (`app/.artifacts/rc10-flutter-personal-note-triage-20261210/geometry-comparison.json`)

### Early Flutter note input

In the exact RC10 Flutter Chrome archive, a trusted pointer and two-key burst reached the connected Personal note textarea. The field contained `Ke` before the editing strategy attached and wrote the previous empty value. The next real keys reached the controller and the truncated note persisted under its original source anchor. An uninstrumented RC11 native Flutter Personal run also lost a first-note prefix. Exact baseline and native traces (`app/.artifacts/rc10-flutter-first-note-keys-20261210/`)

The rebuilt Flutter UI keeps the candidate only for the active identified Personal note field. If Flutter has synchronized the controller, the ordinary editing path continues. If the same field has rolled back while its controller and editor generation are still exact, the UI restores the captured edit and selection. A deferred callback is tied to its original candidate, and composition, undo and redo leave the browser editing sequence in control. Both 430- and 1,320-pixel Chrome runs observed and recovered the exact rollback and saved the original 44 characters and source anchor. The full widescreen Personal flow passed the same seeded burst. Real headed keys, Unicode clipboard input, Japanese IME, selection replacement, cancel and remount, and a 4,000-character boundary with an emoji all passed. Flutter analysis passed. Native release and full responsive Personal regression remain open. Verification report (`app/.artifacts/rc10-flutter-first-note-keys-20261210/VERIFICATION.md`)

### Favorite word filters

The native `--favorite-word-filters` runs saved `猫`, `名前`, and `食べる` from Tomoshi. The noun filter retained the first two words and kept keyboard focus on the filter. The verb filter showed `食べる`. A note on the verb was visible in Notes while the noun filter remained selected on returning to Words. The saved records were identical after filtering. The Rust regression finds 43 noun snapshots across two filtered pages even though the first unfiltered page has no nouns. It also includes a legacy snapshot under All and checks that a tag on another classification axis cannot match the noun filter.

| Web | Flutter |
| --- | --- |
| [Widescreen](web-favorite-word-filter-wide.png) and [portrait](web-favorite-word-filter-portrait.png) | [Widescreen](flutter-favorite-word-filter-wide.png) and [portrait](flutter-favorite-word-filter-portrait.png) |

## Studied articles and occurrences

The Rust regression indexes 44 distinct matches across a whole article and an overlapping portion. Reading additional pages and reopening the profile reuse the compact index. Slim keeps the same matches. Clear drops word and grammar observations while preserving the saved card and its original anchor. Browsing Favorites keeps the cleared sources absent. Opening the word list for the overlapping portion restores its two matches and reports partial coverage. Opening the whole article restores the remaining word links. The test checks the index's estimated storage and the portable backup's retained records and clear policy. A separate test verifies that a cleanup generation rejects an in-flight index publication.

The `--studied-elements` run changes from the originating passage to Studied articles, finds a line from *The Cat Office*, and returns to passage review. Favorites lists the same source for the saved dictionary entry. The run checks the unconfirmed-sense label and opens the original sentence. The Rust test also verifies paged word and grammar links, overlapping range deduplication, and unchanged favorite versions.

With starter pack revision 17, the native Web and Flutter runs clear two studied portions of *The Cat Office* and show partial coverage in Language Elements. After restoring those portions, they display a different article on the first page of Other studied articles in Favorites. Clearing that article and choosing More sources replaces the first page with available links to *The Cat Office* and a partial-coverage notice. The saved card and its original anchor retain the same values. The Rust test also checks that a stale offset or an offset from a different kind returns a reset and that a passive first-page request leaves the cleared article unavailable.

The Linux runs switch off Cross-article review in Article Analysis. Favorites still displays the saved source and note, and turning the switch back on shows the retained links again. The Rust regression verifies that a disabled profile can browse the original article without repopulating cleared observations, that previously indexed rows stay reusable, and that the setting survives reopening and portable restore.

Both Linux frontends ran the same check with language-pack revision 13. The noun group includes the linked editorial gloss for `猫`. The demonstrative group is empty in the opening of *I Am a Cat*. Switching to Studied articles keeps the group selected and displays the exact Tomoshi location sense for `ここ` from *The Cat Office*. Opening its original sentence and returning restores the group. The Rust classification test checks that an editorial gloss inherits noun membership from its exact linked sense.

| View | Web | Flutter |
| --- | --- | --- |
| Studied article scope | [Widescreen](web-studied-elements-wide.png) and [portrait](web-studied-elements-portrait.png) | [Widescreen](flutter-studied-elements-wide.png) and [portrait](flutter-studied-elements-portrait.png) |
| Demonstrative word group | [Widescreen](web-element-word-group-wide.png) and [portrait](web-element-word-group-portrait.png) | [Widescreen](flutter-element-word-group-wide.png) and [portrait](flutter-element-word-group-portrait.png) |
| Other studied sources in Favorites | [Widescreen](web-studied-occurrences-wide.png) and [portrait](web-studied-occurrences-portrait.png) | [Widescreen](flutter-studied-occurrences-wide.png) and [portrait](flutter-studied-occurrences-portrait.png) |
| Partial coverage in Language Elements | [Widescreen](web-studied-elements-partial-wide.png) and [portrait](web-studied-elements-partial-portrait.png) | [Widescreen](flutter-studied-elements-partial-wide.png) and [portrait](flutter-studied-elements-partial-portrait.png) |
| Partial coverage after refreshing Favorites | [Widescreen](web-studied-occurrences-partial-wide.png) and [portrait](web-studied-occurrences-partial-portrait.png) | [Widescreen](flutter-studied-occurrences-partial-wide.png) and [portrait](flutter-studied-occurrences-partial-portrait.png) |
| Cross-article review switched off | [Widescreen](web-cross-article-review-off-wide.png) and [portrait](web-cross-article-review-off-portrait.png) | [Widescreen](flutter-cross-article-review-off-wide.png) and [portrait](flutter-cross-article-review-off-portrait.png) |

## Language element filters

With starter pack revision 14, the Linux Web and Flutter `--element-filters` runs combine the noun group with the Foundations level in the opening of *I Am a Cat*. Switching between words and grammar preserves the independent Foundations and Reading in context selections. The same verbal-noun filter shows no matches in the opening and finds the Tomoshi study sense of `勉強` in a studied portion of *The Cat Office*. The location group finds the location question sense of `どこ`. The fixed-expression filter finds `それでも` at its attested source in *The Cat Office*, and combining it with Reading in context yields an empty list. The originating practice checkpoint stays intact.

Reading order moves `名前` ahead of `猫` while the noun and Foundations filters stay selected. Opening the original sentence and returning retains the order. The word and grammar sort controls keep their selections across tabs and article scopes. The tests assemble the studied word results across multiple pages and verify a single global order with the same pinned source targets. Rust tests also cover normalized kana and case, stable ties, and the original indices of grammar points.

The starter revision 19 runs verify content-width scope buttons in both layouts and aligned group, level and sort controls in widescreen. The fixed-expression filter finds a single result, `それでも`. Widescreen keeps its result row beside the definition. Portrait shows the definition directly after the filters. The portrait noun example keeps both matching results above its definition.

| View | Web | Flutter |
| --- | --- | --- |
| Nouns sorted by reading | [Widescreen](web-element-order-wide.png) and [portrait](web-element-order-portrait.png) | [Widescreen](flutter-element-order-wide.png) and [portrait](flutter-element-order-portrait.png) |
| Verbal nouns in studied articles | [Widescreen](web-element-filters-wide.png) and [portrait](web-element-filters-portrait.png) | [Widescreen](flutter-element-filters-wide.png) and [portrait](flutter-element-filters-portrait.png) |
| Fixed expressions in studied articles | [Widescreen](web-element-expressions-wide.png) and [portrait](web-element-expressions-portrait.png) | [Widescreen](flutter-element-expressions-wide.png) and [portrait](flutter-element-expressions-portrait.png) |

### Word groups supported by the installed pack

The Linux Web and Flutter `--word-group-options` runs load starter and expanded revision 27 and starter revision 26. The English–Chinese track shows Noun, Verb, and Adjective. In the VOA Lesson 2 excerpt, Noun includes `friend`. Verb includes `go` and adds `meet` from the studied Lesson 1 excerpt when the scope changes. Returning to the original article keeps Verb selected. The engine returns the same options on empty results and stale page resets. Starter revision 4 shows only All words for English–Chinese and keeps the dictionary list available.

| View | Web | Flutter |
| --- | --- | --- |
| Verb filter across studied articles, starter revision 27 | [Widescreen](web-word-group-options-wide.png) and [portrait](web-word-group-options-portrait.png) | [Widescreen](flutter-word-group-options-wide.png) and [portrait](flutter-word-group-options-portrait.png) |
| All words, starter revision 4 | [Widescreen](web-word-group-options-legacy-wide.png) and [portrait](web-word-group-options-legacy-portrait.png) | [Widescreen](flutter-word-group-options-legacy-wide.png) and [portrait](flutter-word-group-options-legacy-portrait.png) |

## Related expressions

### Relationship graph

With starter revision 17, the Linux Web and Flutter `--studied-elements` runs switch the Irodori demonstrative relations for `ここ` from List to Graph. Both branches show their relationship type. Opening `そこ` shows the exact dictionary sense and edition. After following the related sense `あそこ` and opening its occurrence in *The Cat Office*, Back restores the graph and the original demonstrative filter. List restores the rows with their full glosses. The runs also open the graph for the saved catalog sense in Favorites. [Graph wireframes](../../design/wireframes/preview.html#relationship-graph)

With starter revision 19, both `--studied-elements` runs open `そこ` from the `ここ` graph with the keyboard. Back receives focus. Changing the linked detail to List leaves the original graph selected on return. Back focuses the same node at its previous page position in both layouts and restores a nonzero result-list offset in portrait. Opening in widescreen and returning after narrowing the window reveals the same focused node in portrait.

The `--related-expressions` runs switch `です` to Graph and follow its predicate comparison by keyboard. The selected node opens the corresponding grammar citation and original sentence with Back focused. Returning restores focus and scroll to that node. Returning one level farther restores the original List selection. Reopening `です` from that list starts in List. The local model suggestions action stays in its own section. The two-branch layout fits the tested 390 px and 1320 px widths.

| Graph | Web | Flutter |
| --- | --- | --- |
| Word relations | [Widescreen](web-word-relation-graph-wide.png) and [portrait](web-word-relation-graph-portrait.png) | [Widescreen](flutter-word-relation-graph-wide.png) and [portrait](flutter-word-relation-graph-portrait.png) |
| Focus after returning to the word graph | [Widescreen](web-word-relation-return-wide.png), [portrait](web-word-relation-return-portrait.png), and [after resize](web-word-relation-return-resized.png) | [Widescreen](flutter-word-relation-return-wide.png), [portrait](flutter-word-relation-return-portrait.png), and [after resize](flutter-word-relation-return-resized.png) |
| Grammar relations | [Widescreen](web-grammar-relation-graph-wide.png) and [portrait](web-grammar-relation-graph-portrait.png) | [Widescreen](flutter-grammar-relation-graph-wide.png) and [portrait](flutter-grammar-relation-graph-portrait.png) |

### Published Japanese action request contrast

The publisher's Irodori Starter Lesson 10 grammar note compares the polite `〜てください` request with the casual rising question `〜てくれる？`. The draft includes a qualified link in both directions under the existing `requestContrast` kind. The exact publisher, catalog edition and locator travel with each response. Both genuine r33 editions resolved the original `手伝ってください。` and `窓を閉めてくれる？` sentences and highlighted `手伝ってください` at `[0,3)` and `閉めてくれる` at `[2,5)`. Opening either source preserved the original revision and checkpoint. [Japan Foundation source](https://www.irodori.jpf.go.jp/assets/data/starter/pdf/X_L10.pdf#page=19)

The RC7 compiled frontends used the new daemon in Chromium. Both followed the relation in both directions in the 1320 × 880 List and the 390 × 740 Graph. After Back from the casual request, the Flutter portrait run reached the reverse relation with Tab and opened the exact polite request with Enter. Both retained the checkpoints. The response proof, captures, earlier harness attempts and browser runner are in `app/.artifacts/irodori-request-relationship-r33/`.

### Published dictionary sense links

The revision 15 starter contains 760 additional JMdict sense links and 203 additional Korean Basic Dictionary sense links. The expanded Korean source scan resolved examples of all four published sound-symbolic variant types. The compiled-pack tests check Japanese antonyms, Korean shortened forms, and the cited reading まなお for 真直. The revision 14 regression still resolves its original spelling variants, Korean inflections, and earlier sense links. [JMdict field definitions](https://www.edrdg.org/jmdict/jmdict_dtd_h.html) · [Pinned Korean export](https://krdict.korean.go.kr/dicBatchDownload?seq=223)

The Linux Web and Flutter `--extended-lexical` runs open `どこ` from the place sense of `あそこ` in *The Cat Office* and `연세` from `나이` in the Korean Basic Dictionary example. Each destination shows its original relationship, edition, and field position. The linked word opens with Back focused in portrait and widescreen. Keyboard Back restores the same link and its reading position, and the saved practice checkpoint stays intact. [Aozora source text](https://www.aozora.gr.jp/cards/000081/card464.html)

| View | Web | Flutter |
| --- | --- | --- |
| JMdict cross-reference | [Widescreen](web-lexical-ja-relation-wide.png) and [portrait](web-lexical-ja-relation-portrait.png) | [Widescreen](flutter-lexical-ja-relation-wide.png) and [portrait](flutter-lexical-ja-relation-portrait.png) |
| Korean honorific | [Widescreen](web-lexical-ko-relation-wide.png) and [portrait](web-lexical-ko-relation-portrait.png) | [Widescreen](flutter-lexical-ko-relation-wide.png) and [portrait](flutter-lexical-ko-relation-portrait.png) |

### Grammar and demonstratives

The `--related-expressions` run completes an imported passage and follows the reviewed relation from `である` to `です`. The related card displays both catalog sources and opens the exact sentence `鳥です。`. The run follows the second link to `ます` and returns to the originating grammar card. Rust coverage checks a catalog-only card, Korean relationship localization, and a same-spelling annotation with a separate identity.

With starter revision 17, both Linux frontends request a local grammar comparison only after Find suggestions. A deterministic test provider selects `ます`, while the published `です` relation stays visible. The suggested row opens the highlighted grammar in `走ります。` and Back returns to the suggestion. The test provider receives only the eligible attested candidate. The Rust regression rejects an out-of-range result, accepts its bounded retry, reuses the result after restart, and evicts it on Slim while retaining the published relation.

Offline daemon runs with Qwen3 4B and the existing llama.cpp AVX2 companion on two CPU threads returned a usage comparison for the Korean formal copula and question ending in 9.7 seconds, and for the Japanese topic marker and copula in 11.2 seconds. The returned candidates opened the exact sentences `무엇을 읽습니까?` and `吾輩は猫である。`. These runs verify evidence and navigation for two fixtures. The generic CPU companion hit the inference deadline on the Japanese fixture during the evaluation.

The Linux Web and Flutter `--studied-elements` runs also follow `ここ` to `そこ` and then `あそこ`. They verify the exact localized sense, the Irodori lesson citation, offline pronunciation when available, an original sentence in another studied portion, and Back to the filtered list. The Rust tests verify all three families in both reference dictionaries, a compatibility check on older dictionary tables, and shared favorite identity for an attested dictionary word. [Irodori location demonstratives](https://www.irodori.jpf.go.jp/assets/data/Grammar_all.pdf#page=23)

| View | Web | Flutter |
| --- | --- | --- |
| Related expressions list | [Widescreen](web-related-list-wide.png) | [Widescreen](flutter-related-list-wide.png) |
| Related construction and provenance | [Widescreen](web-related-construction-wide.png) and [portrait](web-related-construction-portrait.png) | [Widescreen](flutter-related-construction-wide.png) and [portrait](flutter-related-construction-portrait.png) |
| Local grammar suggestions | [Widescreen](web-grammar-suggestions-wide.png) and [portrait](web-grammar-suggestions-portrait.png) | [Widescreen](flutter-grammar-suggestions-wide.png) and [portrait](flutter-grammar-suggestions-portrait.png) |
| Related word and provenance | [Widescreen](web-related-word-wide.png) and [portrait](web-related-word-portrait.png) | [Widescreen](flutter-related-word-wide.png) and [portrait](flutter-related-word-portrait.png) |

The revision 16 `--published-related-expressions` run checks the fixed-expression filter, follows the Japanese object request to the action request and the Korean ability form to its negative counterpart, then opens the exact sentences in the originating revisions. Both apps show the construction and relationship citations. Back returns through the cited relationship to the original element. Rust coverage checks the request's stable favorite identity, reciprocal link, and the original source selection.

| View | Web | Flutter |
| --- | --- | --- |
| Fixed expressions | [Widescreen](web-published-fixed-expressions-wide.png) and [portrait](web-published-fixed-expressions-portrait.png) | [Widescreen](flutter-published-fixed-expressions-wide.png) and [portrait](flutter-published-fixed-expressions-portrait.png) |
| Japanese action request | [Widescreen](web-published-ja-request-wide.png) and [portrait](web-published-ja-request-portrait.png) | [Widescreen](flutter-published-ja-request-wide.png) and [portrait](flutter-published-ja-request-portrait.png) |
| Japanese source sentence | [Widescreen](web-published-ja-request-source-wide.png) and [portrait](web-published-ja-request-source-portrait.png) | [Widescreen](flutter-published-ja-request-source-wide.png) and [portrait](flutter-published-ja-request-source-portrait.png) |
| Korean inability expression | [Widescreen](web-published-ko-ability-wide.png) and [portrait](web-published-ko-ability-portrait.png) | [Widescreen](flutter-published-ko-ability-wide.png) and [portrait](flutter-published-ko-ability-portrait.png) |
| Korean source sentence | [Widescreen](web-published-ko-ability-source-wide.png) and [portrait](web-published-ko-ability-source-portrait.png) | [Widescreen](flutter-published-ko-ability-source-wide.png) and [portrait](flutter-published-ko-ability-source-portrait.png) |

## Mistake Words

The `--mistakes` run opened the empty drill, committed a wrong key, restarted the passage, and reopened the drill from the archived observation. At both widths, selecting the source opened the observed sentence and its neighbor directly. Escape and Back preserved the draft answer and hint. The run checked an incorrect and a correct answer, with the practice checkpoint and recent activity unchanged.

My Practice showed the completion date after a clean redo. The language-wide drill had two words from different passages, and re-entering from the completed review gave just the earlier mistake for that passage. An additional Chromium run disabled the native dialog API to exercise the source panel and focus restoration used by older WebViews. [WebKit dialog availability](https://webkit.org/blog/12445/new-webkit-features-in-safari-15-4/)

The native regressions also open a mistake from a one-sentence portion of the first bundled revision of *The Cat Office*. Both clients show the preceding and following sentences from that revision in portrait and widescreen, and Escape restores keyboard focus to the source row. Requesting an unavailable revision shows the retained excerpt. The backup regression resolves the same context after restoring the practice record.

Keyboard entry from My Practice, Article Review and Portion Completion focuses Back before the drill loads. Returning restores the originating action at its previous scroll position. In the source dialog, the footer Back stays focused while the request resolves and remains visible when the passage body scrolls. These checks run in both native clients at 390 and 1320 pixels wide.

| View | Web | Flutter |
| --- | --- | --- |
| Mistake word and input hint | [Widescreen](web-mistakes-wide.png) and [portrait](web-mistakes-portrait.png) | [Widescreen](flutter-mistakes-wide.png) and [portrait](flutter-mistakes-portrait.png) |
| Observed sentence | [Widescreen](web-mistake-source-wide.png) and [portrait](web-mistake-source-portrait.png) | [Widescreen](flutter-mistake-source-wide.png) and [portrait](flutter-mistake-source-portrait.png) |
| Observed sentence and neighbors beyond the accepted portion | [Widescreen](web-mistake-portion-source-wide.png) and [portrait](web-mistake-portion-source-portrait.png) | [Widescreen](flutter-mistake-portion-source-wide.png) and [portrait](flutter-mistake-portion-source-portrait.png) |

## Input and analysis settings

Both Linux clients verify committed Japanese input, resuming a pinned attempt after a preference change, independent analysis visibility switches, and shifted Korean Dubeolsik input after a pasted import. The Japanese check supplies composition events to the application. The Korean check enters keys through WebDriver.

In Chromium, both responsive frontends opened the Japanese input chooser over Settings and dismissed it with Escape. Selecting Japanese IME kept the older direct-romaji practice at its saved `wag` prefix. Starting the Irodori greetings lesson used a new Japanese IME plan.

Chromium checks in both layouts followed Article Analysis to Reference Languages and Resources and restored keyboard focus on the originating rows. Changing the reference editor to English kept Settings on Korean, including after cancellation and after saving an English override. Resources returned through Storage Management to the correct caller. The portrait Settings view kept its scroll position after returning from Article Analysis. Opening the reference editor from a Japanese portion selected Japanese in the editor and kept Korean selected in Settings.

| Screen | Web | Flutter |
| --- | --- | --- |
| Japanese input chooser | [Portrait](web-japanese-input-portrait.png), [widescreen](web-japanese-input-wide.png) | [Portrait](flutter-japanese-input-portrait.png), [widescreen](flutter-japanese-input-wide.png) |
| Analysis settings | [Portrait](web-analysis-settings-portrait.png), [widescreen](web-analysis-settings-wide.png) | [Portrait](flutter-analysis-settings-portrait.png), [widescreen](flutter-analysis-settings-wide.png) |
| Korean practice | [Portrait](web-korean-study-portrait.png), [widescreen](web-korean-study-wide.png) | [Portrait](flutter-korean-study-portrait.png), [widescreen](flutter-korean-study-wide.png) |

## Article revisions and practice history

The `--article-revisions` check imports a passage, commits a partial word, saves an edited revision, and resumes the original revision from My Practice. Both clients display the recent practice date and distinguish the earlier revision. The check then completes the original revision and verifies keyboard focus and the scroll position through Review and back. Rust checks revision conflicts, replay and both revisions after portable restore.

The native test also holds a word lookup from the earlier revision until the learner starts the current revision at the same sentence and word positions. The new revision's definition stays in the Study panel when the held reply arrives. Both clients repeat the check in portrait and widescreen.

| View | Web | Flutter |
| --- | --- | --- |
| Article revision editor | [Portrait](web-article-revision-portrait.png), [widescreen](web-article-revision-wide.png) | [Portrait](flutter-article-revision-portrait.png), [widescreen](flutter-article-revision-wide.png) |
| Practice history | [Portrait](web-practice-history-portrait.png), [widescreen](web-practice-history-wide.png) | [Portrait](flutter-practice-history-portrait.png), [widescreen](flutter-practice-history-wide.png) |

### File edit source fidelity

After the 0.1.5 candidate, both compiled frontends opened the EPUB editor in Chromium through the real local daemon with starter release 31. On saving the unchanged title and body, the daemon returned the original revision with the same partial `r`, body, byline and chapter path. The Rust tests also exercise normalized no-op saves for pasted text, TXT and Markdown, concurrent changed and replayed requests, and title-only EPUB revisions with their original pinned units and fresh checkpoints.

In the edited Japanese fixture, the engine moved readings from two unchanged unique lines to their new byte offsets. It dropped readings from changed and ambiguous duplicated lines. Portable restore reproduced the original and the edited revisions, and rejected a later revision with a mismatched chapter path. A separate restore covered an older archive whose edited file revision had been recorded as local text. [Revision contract](../../design/architecture/engine-protocol.md#2-article-lookup-and-resource-operations) · [Backup storage](../../design/architecture/storage-and-backup.md#2-article-and-parse-records)

### Returning from a completed article review

In Linux Chromium at both widths, completed revisions of the same imported *Moby-Dick* excerpt appeared together in My Practice. After scrolling the list, keyboard entry to the earlier revision opened its original one-sentence passage with Back focused. Activating Back returned to the earlier revision's View Review button at the previous offset. A separately completed portion still returned to its own row. Both whole-article checkpoints stayed the same throughout review.

The native `--article-revisions` runs repeat the review round trip on Web and Flutter at 450 and 1320 pixels wide. They identify the focused action by its article title and earlier revision, scroll the focused row, check the original sentence and Back focus, and verify the same row returns within two pixels of its previous position. The Linux test restores window focus after resize before sending keys. Both forward and reverse traversal reached the earlier review in the native Flutter diagnosis once the window received focus.

| View | Web | Flutter |
| --- | --- | --- |
| Back focused in the earlier review | [Widescreen](web-lesson-review-entry-wide.png) and [portrait](web-lesson-review-entry-portrait.png) | [Widescreen](flutter-lesson-review-entry-wide.png) and [portrait](flutter-lesson-review-entry-portrait.png) |
| Earlier revision focused after return | [Widescreen](web-lesson-review-return-wide.png) and [portrait](web-lesson-review-return-portrait.png) | [Widescreen](flutter-lesson-review-return-wide.png) and [portrait](flutter-lesson-review-return-portrait.png) |

## Practice resume and save recovery

Both Linux packages from `251eab5` typed through real native IPC with the first committed reply withheld. The clients sent the same session ID, sequence, mutation ID, key, and elapsed time again. The recorded reply matched the original, with one accepted key. A competing save forced the stale client to reopen the passage. When a competing restart replaced the session, a withheld key sent with the old ID was rejected and the second queued key was discarded.

The same local profile resumed in a separate application process at a partial `d` with five accepted inputs, one error, and the original session ID. The newest input reply survived the relaunch. Restart from Passage Completion assigned a new ID, and retrying the restart left one historical attempt. Both packages also passed `--article-revisions`. Rust coverage verifies that a restored backup retains the original and edited revisions as well as the original session's saved acknowledgment.

The same frontend builds completed local browser mode in Chrome and Firefox. The loopback test discarded the first successful HTTP response after the engine committed it. The repeated request recovered the same checkpoint, and reloading the tab retained the partial word and session ID.

The journal startup regression holds a write lock on a rollback-mode study database. The first WAL transition reports a busy database, and the same connection enables WAL after the lock releases. A Linux daemon under the same held write lock opened the profile and returned the intact checkpoint after release. The concurrent daemon regression opens a fresh shared profile in two processes, sends the same typing mutation to both, and receives the same acknowledgment with one accepted key. Relaunch recovers that acknowledgment and rejects an outdated writer. Twelve additional fresh profiles passed the two-process startup and duplicate-input scenario.

### Batched practice saves

Both Linux packages from `d350d32` saved a seven-key Japanese burst in two batches. Five inputs were accepted and two mistakes were assigned to the active word. After a real native reply was dropped, the retry sent the same plan ID, cursor, deltas, and mutation ID and received the original acknowledgment. The batch requests carried assessed changes and no raw key events.

Skip Word waited for a held batch to commit and affected the subsequent input. The next sentence started a separate batch. Reopening in a new process preserved a partial `s`, the session and plan IDs, and the last acknowledgment. Back to Library waited for a pending partial `d` to save. Delaying a reply across a sentence boundary left the later inputs' active time with the later sentence. Both packages passed the keyboard shortcut and Japanese IME and Korean Dubeolsik checks.

Both compiled interfaces repeated the dropped-response test through the local HTTP bridge in Chrome and Firefox. The Rust regressions verify rejected cursor and plan claims, canonical UTF-8 IME boundaries, restart and backup replay, and independent plans for edited source revisions.

| Practice state | Web | Flutter |
| --- | --- | --- |
| Partial input after batch recovery | [Widescreen](web-practice-save-recovery-wide.png) | [Widescreen](flutter-practice-save-recovery-wide.png) |
| Partial input after native relaunch | [Portrait](web-practice-session-resumed-portrait.png) | [Portrait](flutter-practice-session-resumed-portrait.png) |

### Named sessions and exact resume

The Web and Flutter Linux packages from `673d01e` used `beginPractice` when opening a fresh article and `resumePractice` when opening Continue Studying after relaunch. Both interfaces kept the same session and plan IDs and the partial `ne` cursor in a new application process. Restart created a new run, preserved the completed cursor under its original ID, and rejected replacement from a stale version. The committed restart acknowledgment was also dropped and replayed in each native frontend. The run count and current run ID stayed the same on retry.

The native lifecycle checks paged the same article across three sessions, filtered completed and abandoned runs, resumed the old text after an edit, and distinguished two accepted ranges from their common article parse. The backup regression restored the named start receipt and an empty archived run. A separate legacy regression checked that the resumed cursor and session summary agree after normalization. Chrome and Firefox exercised exact creation replay after a lost loopback response, then opened the same session by ID after reloading.

| Practice state | Web | Flutter |
| --- | --- | --- |
| Newly accepted named portion | [Widescreen](web-named-portion-wide.png) | [Widescreen](flutter-named-portion-wide.png) |
| Named session after process relaunch | [Portrait](web-named-session-portrait.png) | [Portrait](flutter-named-session-portrait.png) |

### Paused practice and exact continuation

Both Linux 0.1.4 packages from `fad6533` saved a buffered romaji key before processing Back. When the pause acknowledgment was lost, each frontend replayed the same mutation and recovered the saved version without reapplying the elapsed time. My Practice offered Continue in a new application process. Continue restored the same revision, plan, session ID and partial `ne` cursor with zero elapsed time for the transition. A second pause with no buffered keys saved the remaining active time. Leaving a completed review preserved the completed status.

The tests also hid and restored the actual X11 window. The first valid key after the window returned reactivated the same session without charging the hidden interval. A separate run moved focus to another visible window before hiding the app and excluded the unfocused interval. It recovered an uncertain pause delivery while retaining a newly queued key. Chrome and Firefox verified exact pause and continue replay after dropped loopback responses and a page reload between the two operations, using both compiled frontends. The daemon tests covered the paused filter, exact mutation replay after process relaunch, and paused backup restore.

#### Late typing acknowledgment during navigation

The `--overview-entry` regression opens the pinned Japanese passage, resumes at `wa`, and holds the first successful `wag` save reply while typing `a` and selecting Settings. Both original RC4 frontends leave Study after one second with only `wag` committed, three accepted inputs and the session still active. The rebuilt clients remain in Study for the 1.25-second hold. On release, the engine records `wag`, then `waga`, then a status-only pause. The check confirms successive versions, one accepted input per typing save, unchanged session and plan IDs, zero new mistakes and the exact paused `waga` checkpoint.

Both rebuilt frontends passed the full overview flow in Chromium with the RC4 daemon and starter r33. The delayed-save regression uses the widescreen navigation. The same complete flows also checked their existing portrait and short-overview layouts. The Web run used Chromium’s `--hide-scrollbars` option for the existing compact action-width assertion. Physical-device navigation and OS suspension remain separate checks.

| Practice state | Web | Flutter |
| --- | --- | --- |
| My Practice after Back | [Widescreen](web-practice-paused-wide.png) | [Widescreen](flutter-practice-paused-wide.png) |
| Partial input after Continue in a new application process | [Portrait](web-practice-continued-portrait.png) | [Portrait](flutter-practice-continued-portrait.png) |

The `--long-works` smoke mode also passed both packages. It selects Preview in widescreen Discover, opens the portion chooser, and verifies exact typing position after pause and continue for both Aozora works. The recording runner confirms that accepted-portion analysis receives the one selected sentence. The test completes the portion and checks coverage and the next starting sentence.

### Earlier practice and exact archived review

Both Linux 0.1.4 packages from `0138e14` opened completed and unfinished archived sessions by ID after relaunch. The test recorded different mistakes in two attempts of the same passage, saved a new source revision, and reopened both original attempts. Their Mistyped Words filters showed the respective saved words, and the current runs kept the same checkpoints after typing and shortcut attempts in review. The test also opened a nonzero sentence range from an archived long-work portion and verified the original title, range and passage.

On the portrait layout, both frontends loaded the second page of a 21-record archive and returned from review to the expanded list at the previous scroll position. Flutter exposed its named Review actions to assistive technology. A supplemental Flutter run exercised an empty first page with a continuation and discarded a delayed archive response after the learner entered a current run. Chrome and Firefox exercised archive review and Back with both compiled frontends through the loopback launcher.

The native `--word-metadata` runs delayed restarting a completed attempt until a later second. Both frontends displayed the saved restart time in the archive and its review. In portrait and widescreen, Enter opened the record and focused Back at the top of review. Enter on Back restored the same record's Review button and scroll position. The daemon regression verified archive-time pagination, earlier rows without lifecycle metadata and the completed run's original end time.

| Practice state | Web | Flutter |
| --- | --- | --- |
| Expanded Earlier Practice after returning from review | [Widescreen](web-archived-practice-wide.png) | [Widescreen](flutter-archived-practice-wide.png) |
| Mistyped Words for an unfinished archived attempt | [Widescreen](web-archived-practice-mistyped-wide.png) | [Widescreen](flutter-archived-practice-mistyped-wide.png) |
| Second archive page after returning from review | [Portrait](web-archived-practice-page-portrait.png) | [Portrait](flutter-archived-practice-page-portrait.png) |
| Focus restored after reviewing a completed record | [Portrait](web-archived-practice-keyboard-portrait.png), [widescreen](web-archived-practice-keyboard-wide.png) | [Portrait](flutter-archived-practice-keyboard-portrait.png), [widescreen](flutter-archived-practice-keyboard-wide.png) |

### Live typing statistics and review totals

The Linux 0.1.4 packages from `d1c992e` showed unavailable pace and accuracy before input. A rejection-only attempt showed 0% accuracy. A saved valid romaji prefix showed 100% accuracy with pace still unavailable after one second. Completing a target enabled CPM. The native keyboard tests checked retry, retyping, explicit skips and automatic punctuation against the acknowledged typed coverage.

Both frontends kept the chosen WPM unit and statistics visibility after relaunch. Portrait placed the group between the timer and sentence count. Focus Mode hid the group and restored it on exit. The six review fields used the saved run's pace, elapsed time, accuracy, errors and sentence progress with source counts from the pinned passage. An archived one-minute run showed 2 WPM, 90% accuracy, five source characters, three source words and one completed sentence. A saved run with a completed target and only 500 milliseconds showed unavailable pace. Chrome and Firefox exercised initial and measured state in both compiled frontends. The supplemental Flutter check omitted metrics from older-shaped responses and verified the unavailable values without retaining stale rates.

Both compiled frontends opened the dedicated settings page from the Japanese, English and Korean profiles in Chromium. Selecting WPM and hiding statistics reused the shared preferences when switching profiles. Re-enabling statistics restored WPM in Standard Study after reload. Focus Mode hid the group, and the partially typed Japanese attempt retained its checkpoint.

| Practice state | Web | Flutter |
| --- | --- | --- |
| Typing statistics settings | [Portrait](web-typing-statistics-settings-portrait.png), [widescreen](web-typing-statistics-settings-wide.png) | [Portrait](flutter-typing-statistics-settings-portrait.png), [widescreen](flutter-typing-statistics-settings-wide.png) |
| Empty sample in Standard Study | [Widescreen](web-metrics-empty-wide.png) | [Widescreen](flutter-metrics-empty-wide.png) |
| Live WPM between time and sentence progress | [Portrait](web-metrics-wpm-portrait.png) | [Portrait](flutter-metrics-wpm-portrait.png) |
| Six archived metrics for a saved one-minute run | [Portrait](web-metrics-archived-portrait.png) | [Portrait](flutter-metrics-archived-portrait.png) |

## EPUB chapter import

The native `--epub` check sends a malformed archive followed by a deflated book through each file input. It verifies recovery, chapter selection by reading order, extraction of the selected readable text, and preservation of the filename and internal path.

| View | Web | Flutter |
| --- | --- | --- |
| EPUB chapter selection | [Portrait](web-epub-chapters-portrait.png), [widescreen](web-epub-chapters-wide.png) | [Portrait](flutter-epub-chapters-portrait.png), [widescreen](flutter-epub-chapters-wide.png) |

### EPUB chapter metadata

Both compiled frontends ran the chapter import through the local Rust daemon with starter pack revision 31. A rejected container left the form usable. The picker preserved spine order deliberately reversed in the table of contents, displayed the published title, and sent the selected XHTML entry. The saved revision used the chapter title from navigation and the author from the package metadata, and retained the exact readable body and internal path. The screenshots above show the verified browser flow.

Chromium reader checks covered EPUB 3 navigation, EPUB 2 NCX, invalid optional navigation, ambiguous fragment captions, percent-encoded paths, and creator roles. The Rust round trip kept an EPUB's title, attribution, source ruby, pinned plan and partial Japanese input after reopening and restoring backup into a new profile. [Protocol](../../design/architecture/engine-protocol.md#2-article-lookup-and-resource-operations)

The follow-up used chapter links whose labels came from `alt` and `title` attributes and placed a 512-plus-byte UTF-8 member path between two supported chapters. Both compiled clients displayed the two authored labels in spine order, left the unsupported member out of the selector, and imported the selected body and attribution through the real daemon.

### Authored Japanese readings

The native `--authored-ruby` check imports an XHTML excerpt of *I Am a Cat* into each frontend. Both clients display 今日 as こんにち and 隣家 as となり in portrait and widescreen. The check verifies the extracted body and the exact UTF-8 source spans, enters `kon` on 今日, closes and reopens the application, then completes the same unit with the original key plan and zero errors. A separate restore test verifies the annotated revision, plan ID and partial checkpoint in a new profile. [Aozora Bunko edition](https://www.aozora.gr.jp/cards/000148/files/789_14547.html) · Backup test (`typologue-app: src-tauri/tests/backup.rs`)

| View | Web | Flutter |
| --- | --- | --- |
| Imported readings during partial input | [Portrait](web-authored-ruby-portrait.png), [widescreen](web-authored-ruby-wide.png) | [Portrait](flutter-authored-ruby-portrait.png), [widescreen](flutter-authored-ruby-wide.png) |

### Japanese dictionary senses by reading

With pack revision 24, the same EPUB excerpt resolves both of JMdict's senses for 今日 (こんにち), and the Simplified Chinese reference resolves both corresponding Tomoshi senses. Each result carries the source's original sense ordinal and the OpenJLPT N3 estimate for that spelling and reading. Both clients display the two senses and the cited estimate in Standard Study. They also resume the original partial input and finish the word without errors. [Aozora Bunko edition](https://www.aozora.gr.jp/cards/000148/files/789_14547.html) [JMdict reading and sense restrictions](https://www.edrdg.org/jmdict/jmdict_dtd_h.html)

The starter and expanded packs passed SQLite integrity checks. The starter contains alternate readings for 2,318 JMdict and 2,280 Tomoshi sense and spelling pairs. The expanded pack contains 18,699 and 18,110 respectively. Both packs reused the existing WAVs after verifying that the bundled lessons were identical. The native checks covered portrait and widescreen with the starter pack and widescreen with the expanded pack. Web and Flutter also passed the word metadata smoke check with starter revision 19.

A serial Linux daemon check resolved 今日 (きょう) to one sense with an N5 estimate and 今日 (こんにち) to two senses with N3 estimates in both reference languages. It timed eight shuffled passes after one warm-up pass, using one bundled lesson address per distinct indexed spelling and track plus the four reading-specific requests. The maximum over 984 starter lookups was 2.655 ms. The maximum over 1,008 expanded lookups was 3.212 ms. [Daemon timing method](../phase2-dictionary-linux.md#reproduce)

| View | Web | Flutter |
| --- | --- | --- |
| Senses and exam estimate in Standard Study | [Portrait](web-japanese-reading-senses-portrait.png), [widescreen](web-japanese-reading-senses-wide.png) | [Portrait](flutter-japanese-reading-senses-portrait.png), [widescreen](flutter-japanese-reading-senses-wide.png) |

### On-demand Japanese input hints

Both Linux frontends used starter pack revision 17. In the `--authored-ruby` run, both inline reading options were off. Standard Study and Focus lookup showed こんにち and the pinned `konnnichi` input for 今日 at both widths. Opening and dismissing the lookup preserved the partial checkpoint. When the learner entered `konnnit`, the hint switched to `konnniti`, and the final `i` completed the word with zero errors. The `--input-profile` run disabled only inline romaji and verified that the word panel kept the IME input 吾輩 after the default preference changed to direct romaji. The separate `--focus-mode` run checked retry, lookup dismissal, word audio and return to Standard Study.

| View | Web | Flutter |
| --- | --- | --- |
| Standard Study word panel | [Portrait](web-word-input-study-portrait.png), [widescreen](web-word-input-study-wide.png) | [Portrait](flutter-word-input-study-portrait.png), [widescreen](flutter-word-input-study-wide.png) |
| Focus lookup | [Portrait](web-word-input-focus-portrait.png), [widescreen](web-word-input-focus-wide.png) | [Portrait](flutter-word-input-focus-portrait.png), [widescreen](flutter-word-input-focus-wide.png) |

### Optional archive cleanup

Both Linux clients opened the native picker for a temporary test archive. Canceling after enabling cleanup preserved the file. Confirming a verified installation moved the eligible original to the desktop Trash and showed the resulting state. The ordinary import keeps the file. A Web native check also replaced the selected path after review and verified that the installation completed while both the replacement and the original archive were kept.

After sharing the cleanup path with macOS, both Linux frontends repeated the Korean exchange import with a changed archive and an unchanged archive. The changed archive stayed in place and the verified archive arrived in the isolated Trash byte for byte. The macOS binding passed an arm64 Rust shell cross-check. The native bridge compiled and linked on arm64 and x86_64. Interactive picker and Finder Trash checks on macOS remain open. [macOS Trash API](https://developer.apple.com/documentation/foundation/filemanager/trashitem%28at%3Aresultingitemurl%3A%29?language=objc)

Both Linux frontends reproduced those source outcomes after adding Windows support. The Windows x64 shell and test source passed a cross-check. The Windows test exercises the recycle callback without the recycle flag, with an eligible source, and with a replacement that matches the size and timestamps but has a different file ID. Windows host checks still need to cover the native picker and confirm that Explorer can restore the recycled test archive and that a volume without recycling retains the source. [Windows recycle operation flags](https://learn.microsoft.com/en-us/windows/win32/api/shobjidl_core/nf-shobjidl_core-ifileoperation-setoperationflags) · [Windows file identity](https://learn.microsoft.com/en-us/windows/win32/api/winbase/ns-winbase-file_id_info)

| View | Web | Flutter |
| --- | --- | --- |
| Cleanup choice | [Portrait](web-pack-trash-review-portrait.png), [widescreen](web-pack-trash-review-wide.png) | [Portrait](flutter-pack-trash-review-portrait.png), [widescreen](flutter-pack-trash-review-wide.png) |
| Cleanup result | [Portrait](web-pack-trash-result-portrait.png) | [Portrait](flutter-pack-trash-result-portrait.png) |

## Dictionary classifications

Both Linux frontends opened a revision 5 starter pack, completed an imported Japanese passage, and combined the Noun and Personal name filters. The selected sense and its anchored sentence remain available in both layouts. Word details show the classification labels, the Tomoshi source and its export edition. The Rust regression checks that optional classifications stay attached to the exact source and sense, with legacy lookup preserved.

| View | Web | Flutter |
| --- | --- | --- |
| Classification filters | [Widescreen](web-classification-wide.png) and [portrait](web-classification-portrait.png) | [Widescreen](flutter-classification-wide.png) and [portrait](flutter-classification-portrait.png) |
| Word source and edition | [Portrait](web-classification-evidence.png) | [Portrait](flutter-classification-evidence.png) |

### English sense classifications and inflections

The native `--english-dictionary` runs used two lines from VOA Learning English Level 1, Lesson 2. Both revision 20 clients showed the `friend` noun in the review filter and its cited form `friends` in Word Detail. The engine checks exercised separate noun and verb senses of `go`, exact Language Elements filters, case-insensitive form matching and the source locator for `went`. Saving `friend` retained the ECDICT edition and the original `n.` tag. The noun and verb favorite filters returned the corresponding memberships, and the practice checkpoint stayed identical. Bundled dialogue source (`typologue-resources: README.md#beginner-english-dialogues`) · [Pinned ECDICT format](https://raw.githubusercontent.com/skywind3000/ECDICT/39cfb9672c0906b63569e0453c2e6abfb9ab182a/README.md)

The rebuilt starter retained all 150 ECDICT entries, headwords, pronunciations and glosses from revision 19. It classified 122 entries and attached form sets to 40. The full compiler output classified 211,558 of 829,079 English senses and attached form sets to 35,243. Both SQLite files passed `quick_check`. The widescreen native checks also ran with the full dictionary and corpus combined with the common revision 20 starter payloads.

| View | Web | Flutter |
| --- | --- | --- |
| English noun filter | [Widescreen](web-english-nouns-wide.png) and [portrait](web-english-nouns-portrait.png) | [Widescreen](flutter-english-nouns-wide.png) and [portrait](flutter-english-nouns-portrait.png) |
| English inflection and source | [Widescreen](web-english-inflection-wide.png) and [portrait](web-english-inflection-portrait.png) | [Widescreen](flutter-english-inflection-wide.png) and [portrait](flutter-english-inflection-portrait.png) |

### English exam estimates

With revision 21, the native `--english-dictionary` check combines the noun and IELTS filters on Vocabulary Review and Language Elements. The original VOA lesson excerpt yields the noun sense of `go` under both filters. Favorites filters the saved senses by the same exam and shows ECDICT's edition and the original `tag=ielts (go)` locator. The engine checks both Language Elements scopes, verifies that the noun and verb senses share the headword's exam assignments, and checks that a request for an identical label with a different status yields no matches. Favorites continues to load and filter words with the revision 19 pack. VOA dialogue source (`typologue-resources: README.md#beginner-english-dialogues`)

The starter contains 146 exam assignments across 62 ECDICT headwords. The expanded dictionary contains 38,855 across 14,942 headwords, including all eight published tag types. Both tables matched the pinned CSV and both SQLite databases passed `quick_check`. Both native frontends passed in widescreen with the expanded pack in addition to the two starter layouts. The expanded build reused the synthesized voice payload from the starter build after comparing the lesson data.

| View | Web | Flutter |
| --- | --- | --- |
| Vocabulary Review | [Widescreen](web-english-exam-review-wide.png) and [portrait](web-english-exam-review-portrait.png) | [Widescreen](flutter-english-exam-review-wide.png) and [portrait](flutter-english-exam-review-portrait.png) |
| Language Elements | [Widescreen](web-english-exam-elements-wide.png) and [portrait](web-english-exam-elements-portrait.png) | [Widescreen](flutter-english-exam-elements-wide.png) and [portrait](flutter-english-exam-elements-portrait.png) |
| Favorites | [Widescreen](web-english-exam-favorites-wide.png) and [portrait](web-english-exam-favorites-portrait.png) | [Widescreen](flutter-english-exam-favorites-wide.png) and [portrait](flutter-english-exam-favorites-portrait.png) |

### American English pronunciations

Both native Linux clients show the original ECDICT reading and inflections for `friend` with a separate CMUdict card in Word Detail. The saved `go` sense also shows its CMUdict citation. The `--english-dictionary` engine checks preserve both published variants of `your`, match `Go` and `go` to the same spelling evidence, and exercise unmatched seed spellings and nonexistent senses. VOA dialogue source (`typologue-resources: README.md#beginner-english-dialogues`) · [CMUdict](https://github.com/cmusphinx/cmudict)

The starter contains 105 pronunciations for 77 headwords. The expanded pack contains 90,594 pronunciations for 83,509 headwords. Both databases passed SQLite's `quick_check`, and every stored phone sequence and line number matched the pinned source. Both clients also passed the widescreen checks with the expanded pack and the word metadata checks with revision 19. Both pack builds reused the existing voice recordings after comparing their lesson data.

| Screen | Web | Flutter |
| --- | --- | --- |
| Word Detail pronunciation | [Widescreen](web-cmudict-detail-wide.png) and [portrait](web-cmudict-detail-portrait.png) | [Widescreen](flutter-cmudict-detail-wide.png) and [portrait](flutter-cmudict-detail-portrait.png) |
| Saved word pronunciation | [Widescreen](web-cmudict-favorite-wide.png) and [portrait](web-cmudict-favorite-portrait.png) | [Widescreen](flutter-cmudict-favorite-wide.png) and [portrait](flutter-cmudict-favorite-portrait.png) |

### Princeton WordNet definitions and lexical relations

With pack revision 25, the native `--wordnet` check opens `friend` from VOA Lesson 2. Both frontends show the original ECDICT definition and five independently sourced English definitions. Opening the first WordNet sense displays the source key `friend%1:18:00::`. Following `friendship` resolves the exact target and cites `data.noun 10132360 pointer 3`. The check returns through both Word Detail levels, saves independent ECDICT and WordNet favorites, and verifies the original practice checkpoint. Engine assertions also check the exact `here`/`there` antonym and the `hello`/`hullo` synset membership. VOA dialogue source (`typologue-resources: README.md#beginner-english-dialogues`) [WordNet files and relation format](https://wordnet.princeton.edu/documentation/wndb5wn)

The starter contains 1,188 WordNet senses. The expanded pack contains all 207,235 published sense keys. Both packs passed SQLite integrity and foreign-key checks and include the publisher's release 3.1 license notice. The compilers reused the recorded audio after comparing the lesson data and verifying the existing WAV and MP3 checksums. The starter checks ran in portrait and widescreen. The expanded checks used widescreen. Both native builds also passed with the revision 25 pack loaded from the application bundle.

The bundled SQLite 3.50.2 planner uses the composite spelling index for English definitions and the source sense key for lexical links. A Linux daemon run timed 160 warm requests per pack across definitions, exception forms and exact neighbors. The starter median was 1.483 ms, with p95 at 2.467 ms and a 5.039 ms maximum. The expanded median was 1.504 ms, with p95 at 2.434 ms and a 5.768 ms maximum. The native word metadata checks also passed with starter revision 19.

| View | Web | Flutter |
| --- | --- | --- |
| English definitions | [Portrait](web-wordnet-definitions-portrait.png), [widescreen](web-wordnet-definitions-wide.png) | [Portrait](flutter-wordnet-definitions-portrait.png), [widescreen](flutter-wordnet-definitions-wide.png) |
| WordNet sense and derivations | [Portrait](web-wordnet-sense-portrait.png), [widescreen](web-wordnet-sense-wide.png) | [Portrait](flutter-wordnet-sense-portrait.png), [widescreen](flutter-wordnet-sense-wide.png) |

## Korean dictionary lookup

The `--krdict` check opened a pasted Korean sentence with the revision 6 starter pack. Both Linux frontends showed the source's Simplified Chinese definition on widescreen. Changing the reference language kept the saved typing state and showed the English definition with source and edition in portrait. The core test also checks Japanese glosses, the publisher's pronunciation and stable sense identity across written and inflected forms.

| View | Web | Flutter |
| --- | --- | --- |
| Simplified Chinese reference | [Widescreen](web-krdict-wide.png) | [Widescreen](flutter-krdict-wide.png) |
| English reference | [Portrait](web-krdict-portrait.png) | [Portrait](flutter-krdict-portrait.png) |

## Bundled Korean dialogue

The native `--korean-pilot` check opens the original beginner dialogue from the Korean Practice library in both clients. It verifies the three reference texts and completes all four lines with keyboard input across widescreen and portrait.

| View | Web | Flutter |
| --- | --- | --- |
| Korean dialogue practice | [Portrait](web-korean-pilot-portrait.png), [widescreen](web-korean-pilot-wide.png) | [Portrait](flutter-korean-pilot-portrait.png), [widescreen](flutter-korean-pilot-wide.png) |

## Bundled English dialogues

The Linux loopback checks opened both revision 18 VOA conversations from the course source filter in Web and Flutter. The overview displayed the opening speaker turns in portrait and widescreen. Each publisher recording started in the browser, and returning to Discover stopped it. The engine regression verified the 17 and 23 sentence records, the original MP3 bytes, the synthetic sentence WAV, the apartment identifier typing key, and the existing practice checkpoint after switching packs. Verification command and source review (`typologue-resources: README.md#beginner-english-dialogues`)

| View | Web | Flutter |
| --- | --- | --- |
| Dialogue overview | [Portrait](web-voa-dialogue-portrait.png), [widescreen](web-voa-dialogue-wide.png) | [Portrait](flutter-voa-dialogue-portrait.png), [widescreen](flutter-voa-dialogue-wide.png) |

Qwen2.5 0.5B restated two authored grammar notes accurately. On separately imported seven-sentence excerpts, its first summary retained only a greeting and the Chinese translation failed validation. The other excerpt produced no validated summary. Qwen3 4B timed out on the first imported ten-sentence excerpt in this Linux CPU test. The bundled reference text was reviewed separately from these generated outputs.

For Lesson 3, the revision 29 starter and expanded packs passed their manifest hash and SQLite checks. The existing seven lessons match revision 28 exactly, and their 241 voice files match the prior pack hashes. The engine played the Lesson 3 passage as the publisher's exact MP3 and returned its synthetic sentence clips. A profile completed Lesson 2 under revision 28 and restored that completion under revision 29. Typing the first telephone number in Lesson 3, restarting with the partial suffix, and continuing recovered the same typing plan and checkpoint. Source transcript, recording review and engine test (`typologue-resources: README.md#beginner-english-dialogues`)

The complete 49-sentence lesson shows its authored summary and Chinese reference. The whole lesson exceeds the four-chunk generated overview budget. In a fresh Linux daemon profile, Qwen3 4B with two AVX2 CPU threads summarized and translated a separately imported wrong-number exchange in 63.8 seconds. Its five cited lines covered the question, correction and Anna's response. The English and Chinese summaries retained both phone numbers, and restart returned the same cached result. An independent one-sentence import produced a usable Chinese translation of the correction. Contextual analysis of the original lesson chose an appropriate sense of `wrong` and described its adjective role. It incorrectly identified `you` as referring to the speaker. [Overview budget](../../design/subsystems/local-analysis.md#4-scheduling-and-lifecycle)

The follow-up sent the wrong-number sentence to the same Qwen3 4B runtime. Both prompt versions generated the same kind of person error. The engine kept the exact ECDICT sense `you:1` and omitted its generated note. It published the contextual note for `number`, which correctly described a telephone number. Restart read the same filtered result from disk. A separate regression seeded the earlier cache with a mistaken pronoun note and a valid verb note. It exercised the cached result during new generation, the stored result after generation, and reopening without another model request. The native Web and Flutter contextual-sense checks verified a valid verb note in Study and Word Detail in both layouts. [Contextual card binding](../../design/architecture/engine-protocol.md#51-draft-contextual-card-binding)

For Lesson 4, the revision 30 starter and expanded packs passed payload hash and SQLite checks. The eight earlier lessons and all 436 earlier voice files match revision 29. Both new packs contain the same 37 practice sentences and original MP3. An offline profile completed Lesson 3 on revision 29, opened Lesson 4 on revision 30, and recovered partial input in Lesson 4 after restarting again. The already completed lesson and earlier excerpt remained available from the same profile. Missing, nested and self-referencing Discover groups were rejected before pack loading. Source and recording review (`typologue-resources: README.md#beginner-english-dialogues`)

A two-thread Qwen3 4B AVX2 run processed the full bundled dialogue offline in 163.2 seconds. It saved notes for four source chunks, merged three notes, and committed the final English summary and Simplified Chinese translation. It retained Anna's arrival in D.C. and invitation for coffee, missed the central search for a pen, and cited no source sentence for the city's size. The Chinese translation recast being new in D.C. as a first visit. The result, citation ordinals and typing checkpoint survived reopening. Editorial materials and generated output received separate reviews.

The English synthesis follow-up ran the same model on Lesson 4 from an empty cache in 77.4 seconds. It kept the dialogue ending with the pen search, saved four source notes and read original utterances for the final step. The English summary and Simplified Chinese translation both say that Anna confirms she has a pen and suggests coffee. The two citations lead to sentences 36 and 37 in the published dialogue. Reopening returned the same text, citations and translation with the same typing checkpoint. [English overview and evidence rules](../../design/subsystems/local-analysis.md#4-scheduling-and-lifecycle)

### Speaker turns in Study and review

The native Linux `--dialogue-turns` check opens VOA Lesson 1 at 430 and 1320 pixels. Pete's first turn spans two sentences. Anna's name appears before her reply in Standard Study, Focus Mode, and the completed passage review. The current-sentence inspector and the highlighted original sentence each show Anna's name. The check types the full dialogue with zero errors and verifies that opening and closing the source leaves the checkpoint in place. It also checks that the Web passage wraps within the available width in both layouts.

The engine regression verifies the recorded speakers and highlighted span in the passage, collection, and mistake source responses. The publisher's original recording remains available as the same MP3. Engine test and recording provenance (`typologue-resources: README.md#beginner-english-dialogues`)

| View | Web | Flutter |
| --- | --- | --- |
| Standard Study | [Portrait](web-dialogue-study-portrait.png), [widescreen](web-dialogue-study-wide.png) | [Portrait](flutter-dialogue-study-portrait.png), [widescreen](flutter-dialogue-study-wide.png) |
| Focus Mode | [Portrait](web-dialogue-focus-portrait.png), [widescreen](web-dialogue-focus-wide.png) | [Portrait](flutter-dialogue-focus-portrait.png), [widescreen](flutter-dialogue-focus-wide.png) |
| Highlighted original sentence | [Portrait](web-dialogue-source-portrait.png), [widescreen](web-dialogue-source-wide.png) | [Portrait](flutter-dialogue-source-portrait.png), [widescreen](flutter-dialogue-source-wide.png) |
| Completed passage review | [Portrait](web-dialogue-review-portrait.png), [widescreen](web-dialogue-review-wide.png) | [Portrait](flutter-dialogue-review-portrait.png), [widescreen](flutter-dialogue-review-wide.png) |

### VOA Lesson 5 with r33

Separately assembled starter and expanded r33 passed all 779 and 780 payload checks. The engine regression passed both pack editions. All five publisher MP3s matched the shipped bytes, synthetic sentence playback retained its separate WAV source, and the new Lesson 5 checkpoint survived an application reopen without altering completed earlier checkpoints.

Both RC3 native installers ran in separate loopback-only network namespaces with the exact r33 starter override. Discover listed the five consecutive lessons followed by the older excerpt. Opening Lesson 5 from Lesson 4 in wide and portrait views left the session list and prior checkpoint unchanged. Back restored focus to the opening action. Starting Lesson 5 created a separate session that accepted keyboard input. Both native engines returned the exact 970,963-byte publisher MP3. The native WebKitGTK player in each client emitted `playing`, advanced the media position, and paused on leaving the overview.

The course and source terms identify the material as VOA Learning English. Independent listening review of the publication and learner assessment remain open. [Lesson text](https://learningenglish.voanews.com/a/lets-learn-english-lesson-5-where-are-you/3168971.html) · [VOA recording](https://learningenglish.voanews.com/a/3215124.html) · [Reuse terms](https://learningenglish.voanews.com/p/6861.html)

| Client | Discover | Next lesson wide | Next lesson portrait |
| --- | --- | --- | --- |
| Web | [Course order](web-voa-course-r33-discover-wide.png) | [Overview](web-course-next-lesson-5-wide.png) | [Overview](web-course-next-lesson-5-portrait.png) |
| Flutter | [Course order](flutter-voa-course-r33-discover-wide.png) | [Overview](flutter-course-next-lesson-5-wide.png) | [Overview](flutter-course-next-lesson-5-portrait.png) |

### Korean library course with r34

The genuine starter and expanded r34 archives passed 779 and 780 payload checks and SQLite quick checks. The exact RC8 browser daemon completed the first lesson with r33 and reopened the same profile under each r34 edition. The new overview kept the earlier checkpoint and created a separate session only after starting practice. Both finished checkpoints remained exact under `ko-zh-CN`, `ko-en` and `ko-ja` after restart. The earlier course records, complete works, databases and five publisher MP3s matched r33. Each fresh build regenerated 729 existing synthetic WAVs with updated hashes.

Both exact RC7 compiled frontends opened the genuine starter r34 at 1320 × 880 and 430 × 740. Discover showed the course order. Keyboard activation opened the next overview, Back restored focus to the initiating action, and each separate second session completed 106 physical keypresses with zero errors. The three shifted Dubeolsik inputs registered correctly. The installed Linux voice synthesized the five new Korean sentences and summary. Pack checks and archives are in `app/.artifacts/pack-archives/r34/`. Browser and speech evidence is in `app/.artifacts/korean-course-r34-20261209/`. Learner evaluation remains open. Korean course and terms (`typologue-resources: README.md#revision-34-korean-library-sequence`)

The exact RC8 Debian packages chose the published starter r34 with the native GTK file dialog, including cancel and return from both import and update preview. Both installed it, restarted and verified all 779 managed payloads and the new lesson in the catalog. Fallback returned to bundled r33, and both confirmed removal of the inactive r34 release after canceling once. The seeded partial Korean checkpoint matched throughout and the original archive remained available. Reports and screenshots are in `app/.artifacts/pack-archives/r34/native-rc8/`.

### VOA Lesson 6 with r35

Both genuine r35 archives passed 1,008 starter and 1,009 expanded payload checks and SQLite integrity. Both add the same 49 VOA practice sentences, authored Chinese references and four original-location grammar anchors. The 1,729,141-byte source MP3 matches the official audio object. The earlier lesson and work records and the five publisher MP3s match r34. The normal build regenerated earlier synthetic clips. The exact RC9 Web archive daemon used the same profile to upgrade both editions from r34 and reopen the 435-key Lesson 5 and 776-key Lesson 6 completions with zero errors. The read-only Overview created no practice session. Transcript, clip and reuse terms (`typologue-resources: README.md#revision-35-voa-location-dialogue`)

Both exact RC9 Debian frontends used the published starter override and completed `--course-next-lesson` through the sixth lesson at the standard portrait and widescreen sizes. Keyboard Back restored the caller, and the new session accepted its first physical key while the earlier sessions remained exact. Both ran offline in private loopback namespaces. Native WebKitGTK played the pinned MP3, measured 108.042 seconds, advanced playback and paused on leaving the overview. The checksum, daemon and native records are in `app/.artifacts/pack-archives/r35/` and `app/.artifacts/voa-lesson-6-20261210/`. Independent listening and learner review remain open.

Both RC9 Debian packages also used the actual GTK selector from their bundled r34 runtime to install the published starter r35. Both canceled and reopened the chooser and the ordinary and Update previews. After installing and restarting, the installed manifest and all 1,008 payloads matched, and the new lesson's read-only overview became available. Both restarted into bundled r34, canceled removal once, then removed only the inactive r35 copy. The original archive remained byte-identical, and the initial `hell` checkpoint, session and input plan were exact in the engine and SQLite. Evidence is in `app/.artifacts/pack-archives/r35/native-rc9/`.

### Japanese café course with r36

Starter and expanded r36 add the same two original Japanese café dialogues. Their 15 practice sentences comprise a hot-tea order to drink in the shop and a two-coffee order to take away. The exact RC11 Web daemon opened both editions. In separate fresh profiles it preserved a three-key partial *I Am a Cat* checkpoint and completed the two beginner lessons in 165 and 145 keys with zero errors on both Japanese tracks. The English and Chinese tracks retain shared progress when switching reference language inside the same profile. Each lesson kept its own session. The four editorial notes and exact speaker labels were available immediately, before local model analysis.

Both unchanged RC11 browser archives used a separate verified r36 bundle and ordinary keyboard controls at widths of 430 and 1,320 pixels. Next lesson from the completed tea dialogue opened the coffee dialogue's Overview. The 1,291,244-byte synthetic WAV advanced in Chrome, and Back paused it and restored Next lesson focus. Start created a separate session and accepted the four real keys `iras` while the tea lesson stayed complete. Japanese course source (`typologue-resources: language-packs/definitions/ja/curriculum/ja-cafe-dialogues.json`) · Archive manifest and verification (`app/.artifacts/pack-archives/r36/VERIFICATION.md`)

Both exact RC11 Debian apps also installed starter r36 with the real GTK chooser from their bundled r35. Chooser, ordinary preview and Update preview cancellation left the profile on r35. Restart activated r36 and both installed trees matched all 1,073 manifest entries. The preview engine returned WAVs identical to the installed 1,541,804- and 1,291,244-byte synthetic files. The apps switched back to bundled r35 and removed the inactive r36 release after an initial cancel. The paused English `hell` checkpoint, plan, checkpoint bytes, activity and original archive hash stayed exact. GTK install and rollback report (`app/.artifacts/pack-archives/r36/native-rc11/VERIFICATION.md`)

The exact RC11 daemon ran genuine Qwen3 4B on both complete dialogues. The summaries kept hot tea in the shop and two iced coffees to go. The tea overview omitted the explicit counter. Both summaries inferred that preparation began, even though the dialogue reaches only acceptance and a request to wait. Both reference translations followed their generated summary and reopened without new inference. The real prompts, outputs and pinned evidence are under `app/.artifacts/japanese-cafe-r36-20261210/`.

### Embedded Japanese lenient romaji with r37

Starter and expanded r37 embed `romaji/japanese-romaji.json` (`kind: "romaji"`, 5,461 bytes, SHA-256 `ba02bb3f30105a73526121bd3d3c3855c6bc8731d6eb7e2a3f1656c797273cc8`) while retaining all 1,073 starter and 1,074 expanded r36 payloads byte for byte. Both archives in `app/.artifacts/pack-archives/r37/` passed `sha256sum --strict --check SHA256SUMS`. Auditing all 563,913 keyed Japanese units in the pack confirmed 563,649 kana-eligible units with 99.96% direct kana-graph matches and reverse-romaji kana recovery handling the 222 Open JTalk and editorial reading exceptions with zero prefix conflicts.

The full `npm test` suite passed 25 Node tests (including `typologue-input-preview.js` coverage for Hepburn/Kunrei/Nihon/sokuon/contextual-`n`/compositional digraphs and batched `spelling`), Rust formatting, all Rust unit and integration tests (including `romaji::tests` and `embedded_japanese_romaji_pack_supports_complete_lenient_typing_and_upgrade`), TypeScript checking and Flutter analysis. The real offline `typologue-daemon` verified r36-to-r37 partial checkpoint migration (`ira` -> `ltusyaimase` on `いらっしゃいませ`), full lenient completion of `japanese-cafe-tea` (162 keys, 0 errors), `japanese-cafe-coffee` via batched `savePracticeProgress` with `spelling` (137 keys, 0 errors), 12 sentences of *I Am a Cat* (`soseki-i-am-a-cat` rev 3, 37 lenient-variant units, 725 keys, 0 errors), an IPADIC-tokenized Japanese import (`先輩`->`senpai`, `写真`->`syasinn`, `ちっちゃい`->`tittyai`, `喫茶店`->`kissatenn`, `ティッシュ`->`tissyu`, `ファッション`->`fwassyonn`, `ヴァイオリン`->`vaiorinn`, 0 errors), strict-mode rejection (`lenient: false` omits `romajiRules` and rejects `sy` for `写真`), and `expanded-r37` loading.

Both compiled Web and Flutter browser frontends ran against the real daemon and `starter-r37` in headless Chrome 158, typing three lenient sentences (`iraltusyaimase`, `sumimasenatatakaiotyawohitotukudasai`, `atatakaiotyadesune`) via real keyboard events with zero errors (68 accepted keys), dynamic live hint updates (`iraltusy` -> `iraltusyaimase`), and exact checkpoint preservation across page reload. Japanese romaji rules (`typologue-resources: language-packs/definitions/ja/curriculum/japanese-romaji.json`) · Pack revision 37 (`typologue-resources: README.md#revision-37-embedded-japanese-lenient-romaji-rules`)

### Reading typography and cross-frontend visual polish

Visual audits of compiled Web and Flutter frontends in headless Chrome 158 across widescreen (`1320 x 900`) and portrait (`390 x 844`), in light and dark themes, fixed reading-line typography, layout parity, and widget border consistency across both clients.

Both frontends now cluster trailing CJK and Latin punctuation with their preceding reading token (`groupTrailingPunctuation` in `app/web/src/reading.ts` and `groupTrailingPunctuationWidgets` in `app/flutter/lib/reading.dart`) to prevent orphaned line-leading punctuation, collapse empty furigana and romaji tracks above kana-only words so romaji sits directly above the text, and align punctuation baselines to 0 px difference against active reading tokens. In Web (`app/web/src/style.css`), switching `.reading-group` from `inline-block` to `inline-flex; align-items: flex-end;` removed the inline-grid baseline strut beneath `.dialogue-speaker`, tightening the speaker-to-romaji gap from 31-50 px down to 5.81 px in both Standard Study and Focus Mode while keeping Web keystroke round-trips under 9 ms and 0 px layout shift during live lenient-hint switches.

Layout and control parity fixes removed the artificial 790 px cap on widescreen My Practice in both clients, equalized Discover card row heights via `IntrinsicHeight` in Flutter, prevented portrait Focus Mode header buttons from wrapping awkwardly in Web, removed double borders on Web Settings link rows and Flutter Personal tab buttons, aligned Settings label weights and inline Language/Appearance dropdown rows across both clients, and unified Flutter `StudyPalette` light/dark `inputDecorationTheme`, `outlinedButtonTheme`, `switchTheme`, and top-aligned multiline labels in Import Editor (`alignLabelWithHint: true`). Full `npm test` passed with zero warnings across 25 Node tests, Rust tests, `tsc`, and `flutter analyze`.

### Continuing to the next lesson

The Linux Chromium loopback checks loaded revision 19 and opened the completed first VOA lesson in Web and Flutter. Keyboard activation of Next lesson opened the second lesson's overview in both layouts. Opening the preview preserved the stored checkpoints. Back restored the first lesson's review and keyboard focus on Next lesson. Start practice created a fresh session in widescreen and resumed a partially typed session in portrait. Typing in the second lesson kept the first lesson's checkpoint intact.

The native `--course-next-lesson` runs use the starter pack with the VOA sequence. They hold the preview for lesson two, activate Next lesson twice, and switch to the word tab and back before releasing the reply. Only one request reaches the engine, and the superseded reply leaves the review open. A second request allows scrolling while the preview is pending, and Back restores the position reached before the overview opened. Both native clients show the portrait Start action above bottom navigation, resume the same second-lesson session after pausing, and verify the first lesson's completed checkpoint.

The same runs use a fully typed first lesson to verify the review layout at widths of 430 and 1320 pixels. Portrait puts Next lesson and Language Elements side by side before two rows of metrics. Widescreen puts Language Elements beside the title and Next lesson beneath the completion state, followed by one row of metrics. In both layouts, opening Language Elements with the keyboard focuses Back. Returning restores the originating action and scroll position. The native `--portion-coverage` runs verify the same keyboard behavior from long-work completion.

With revision 29, both native frontends list the three beginner dialogues in publisher order under the same Discover source, followed by the earlier excerpt. Completing Lesson 2 exposes Lesson 3 on the existing Next lesson action. The 430- and 1320-pixel runs return from the preview to the originating action and complete the switch to a separate Lesson 3 session on Start. The first key advances Lesson 3, and both completed lessons retain their saved checkpoints.

With revision 30, both native frontends show four ordered dialogues under the pack's declared Discover group. At 430 and 1320 pixels, Next lesson from completed Lesson 3 opens Lesson 4's own overview. Back restores keyboard focus to Next lesson. Start creates a separate Lesson 4 session and its first key advances the new checkpoint. Earlier completed checkpoints survive each transition.

| View | Web | Flutter |
| --- | --- | --- |
| Completed lesson review | [Portrait](web-course-review-portrait.png), [widescreen](web-course-review-wide.png) | [Portrait](flutter-course-review-portrait.png), [widescreen](flutter-course-review-wide.png) |
| Next lesson overview | [Portrait](web-course-next-portrait.png), [widescreen](web-course-next-wide.png) | [Portrait](flutter-course-next-portrait.png), [widescreen](flutter-course-next-wide.png) |
| Four lessons in Discover | [Widescreen](web-voa-course-discover-wide.png) | [Widescreen](flutter-voa-course-discover-wide.png) |
| Lesson 3 overview | [Portrait](web-course-next-lesson-3-portrait.png), [widescreen](web-course-next-lesson-3-wide.png) | [Portrait](flutter-course-next-lesson-3-portrait.png), [widescreen](flutter-course-next-lesson-3-wide.png) |
| Lesson 4 overview | [Portrait](web-course-next-lesson-4-portrait.png), [widescreen](web-course-next-lesson-4-wide.png) | [Portrait](flutter-course-next-lesson-4-portrait.png), [widescreen](flutter-course-next-lesson-4-wide.png) |
