# Android build and offline verification

The Android host was built with Tauri CLI 2.11.5, JDK 21, Android SDK Platform 36, and NDK r30. The Web and Flutter builds use the same native application ID and the same starter language pack. Android build instructions (`typologue-app: README.md#android`)

## Stabilization candidate 0.1.5

Both standard Web and Flutter ARM64 APKs were built from clean commit `3c0198cb6be28cf3f7166457a643f6e97a198f9d`. The Android Debug v2 signature, ARM64-only payload, 16 KiB ZIP alignment and all ELF load-segment alignments passed. Package inspection reported `org.typologue.desktop`, version `0.1.5` with code `1005`, minimum API 30 and target API 36. The packaged manifest and all 661 starter release 31 payloads matched the release files. The WebView assets in each native library included the shared EPUB reader. The Flutter library also held its WebView compatibility launcher and compiled Dart app. Installation and runtime acceptance of these candidate APKs remain open. [Candidate packages and SHA-256](../HANDOFF.md#build-checkpoint)

### Stabilization candidate 0.1.5-rc.14

Both ARM64 debug APKs come from clean tag `v0.1.5-rc.14` (`4a6edf6d12cc819fcd654a9953f8af3f3240ccef`). Package identity (`org.typologue.desktop`), version `0.1.5` (`1005`), minimum SDK 30, target SDK 36, ARM64 ABI and APK Signature Scheme v2 certificate (`d1d2bf048c19942a24121fe1d8acc36d882cf4e47a47187357cb59c2e0b5b6c5`) match RC13. Both pass 16 KiB ZIP and ARM64 ELF PT_LOAD alignment, embedded RC14 commit and tag checks, SQLite integrity and foreign-key checks, and all 1,074 starter r37 payloads (`2899761501148b6d0bb6928ce82dd103994d2f7f58fa5259d1b0d761636ced88`, including `romaji/japanese-romaji.json`). Private Android build scratch was removed immediately after verification. Device installation and runtime checks remain open. RC14 packages (`app/.artifacts/candidates/0.1.5-rc.14/android/`)

| APK | Bytes | SHA-256 |
| --- | ---: | --- |
| Web | 149,424,894 | `6b1624f6271c32263fba6970bf57bcfe841ed6fe5e7f0ea7d607c812e432caef` |
| Flutter | 178,014,974 | `92cda98dd8391f9a76488b74fc2b1391c2f8e57efb879e09b00e36a948d42b0e` |

### Stabilization candidate 0.1.5-rc.13

Both ARM64 debug APKs come from clean tag `v0.1.5-rc.13` (`0c7754cda623fa569dc1b5308e6670f8e10285c3`). Package identity (`org.typologue.desktop`), version `0.1.5` (`1005`), minimum SDK 30, target SDK 36, ARM64 ABI and APK Signature Scheme v2 certificate (`d1d2bf048c19942a24121fe1d8acc36d882cf4e47a47187357cb59c2e0b5b6c5`) match RC12. Both pass 16 KiB ZIP and ARM64 ELF PT_LOAD alignment, embedded RC13 commit and tag checks, SQLite integrity and foreign-key checks, and all 1,074 starter r37 payloads (`2899761501148b6d0bb6928ce82dd103994d2f7f58fa5259d1b0d761636ced88`, including `romaji/japanese-romaji.json`). Private Android build scratch was removed immediately after verification. Device installation and runtime checks remain open. RC13 packages (`app/.artifacts/candidates/0.1.5-rc.13/android/`)

| APK | Bytes | SHA-256 |
| --- | ---: | --- |
| Web | 149,424,894 | `d90849c271d70d84b78d3025b03c8793011106c546149f9aa5a9e33f15057518` |
| Flutter | 178,014,974 | `ece4c1ab539865ad1a263f6a3e1af56d0944964dbca8db52a529426e018c8b77` |

### Stabilization candidate 0.1.5-rc.12

Both ARM64 debug APKs come from clean tag `v0.1.5-rc.12` (`c5c373f53243952f51dc1fe74ec32e7c35d1d431`). Package identity (`org.typologue.desktop`), version `0.1.5` (`1005`), minimum SDK 30, target SDK 36, ARM64 ABI and APK Signature Scheme v2 certificate (`d1d2bf048c19942a24121fe1d8acc36d882cf4e47a47187357cb59c2e0b5b6c5`) match RC11. Both pass 16 KiB ZIP and ELF PT_LOAD alignment, embedded frontend asset verification (10 Web and 47 Flutter staged assets), SQLite integrity and foreign-key checks, and all 1,073 starter r36 payloads (`3cd0b96f0713e9f8e5a592ff4cc5f2947372d209906f86e413589ab5a48807bf`). All 976 prior WAVs and six prior MP3s match RC11 byte for byte, and all 65 added Japanese café WAVs decode cleanly as 48 kHz 16-bit mono PCM. Build and verification records (`app/.artifacts/candidates/0.1.5-rc.12/android/`)

| APK | Bytes | SHA-256 |
| --- | ---: | --- |
| Web | 149,195,433 | `499c94fce8589f5ff04ae6f056a4e910f454a84c880005d156d5e8bdf3f200df` |
| Flutter | 177,789,609 | `51d2489d689927527a872a4a3f49a4879a3f6d7d7bfa0976030491aa8b9198f6` |

Static APK qualification passed; physical device installation, in-place update and runtime remain pending. Private Android build cleanup reclaimed 9,587,789,824 allocated bytes (8.93 GiB) and consolidated `SHA256SUMS` passed after cleanup.

### Stabilization candidate 0.1.5-rc.11

Both ARM64 debug APKs came from the clean `897543feecbfe65617743f33778a247ddedcec85` tag. Their identity, version code and APK Signature Scheme v2 certificate match RC10. Both pass ZIP and ELF 16 KiB alignment and contain the exact Linux-verified starter r35 manifest and all 1,008 payloads. Both SQLite databases passed integrity checks, and all 982 audio files match the corresponding RC10 APKs byte for byte. Build and verification records (`app/.artifacts/candidates/0.1.5-rc.11/android/`)

| APK | Bytes | SHA-256 |
| --- | ---: | --- |
| Web | 135,836,480 | `550ebb5f6fa43eba9904412d431f5f9c79dcef3bcf4d49d24a74a0e059d88de7` |
| Flutter | 164,426,560 | `6cde360bf9194c9a407ac7d2158e85548ce3182203605452a7cffad722d90a0d` |

ADB listed no devices across the available local ports and the host had no KVM. Physical installation, upgrade and runtime remain pending. The build cleared 11,022,757,888 allocated bytes of private scratch and rechecked both delivered hashes.

### Stabilization candidate 0.1.5-rc.10

Both Android ARM64 debug APKs in `app/.artifacts/candidates/0.1.5-rc.10/android/` come from clean `b33185bdf64de10ad878bc56c8936ce96ac922dd`. Web is 135,836,480 bytes with SHA-256 `702cdac8c2a3a7cb32babcfca90cac1ff47cc5b02cf9f8175ec9252b6c0a2fba`. Flutter is 164,426,560 bytes with SHA-256 `f6cbc3e9a2081598835707902f58b567ca5b57c5dc6124d4428fa12c0f1712b2`. Successful build logs and per-package checks are retained with both APKs.

Both match the corresponding RC9 app metadata and v2 signer. They passed 16 KiB APK and ELF alignment, frontend asset and SQLite checks, and the exact manifest and all 1,008 starter r35 payloads. The 1,729,141-byte VOA Lesson 6 recording matches the publisher asset, and the first five original MP3s match RC9 byte-for-byte. Private retries recovered interrupted Gradle builds and a watcher error. The build removed 11,317,755,904 allocated bytes and rechecked both APKs. ADB found no device and the build host had no KVM. Installation, upgrade and app runtime remain open. [RC10 package checkpoint](../HANDOFF.md#candidate-015-rc10)

### Stabilization candidate 0.1.5-rc.9

The Web and Flutter ARM64 debug APKs in `app/.artifacts/candidates/0.1.5-rc.9/android/` reference clean commit `9141d125f8b614a3e74a6cc5a1a1ac4beb69d290`. Web is 124,870,356 bytes with SHA-256 `fa00fccb3ba3c6d9ff941e13f19842560bd93ace294c5f9bb35ad20df6c632df`. Flutter is 153,464,532 bytes with SHA-256 `2a150a946078e88153df7a284e74919eb88473e912328648794ddf36c7889939`. The directory contains the release checksums, build provenance and each APK's verification transcript.

Both packages match the corresponding RC8 APK for `org.typologue.desktop`, `0.1.5` and code `1005`, ARM64, API 30 minimum, API 36 target and the v2 signing certificate. Both pass 16 KiB ZIP and ELF alignment, packaged frontend asset checks, SQLite quick and foreign-key checks and all 779 genuine starter r34 payload checks. The only payload changes from RC8 are 729 regenerated mono PCM WAVs and `lessons.json`. Five original MP3s and 19 other WAVs remain byte-identical. The host had no connected ADB devices and no KVM. Installation, in-place upgrade, WebView startup and device runtime remain open. The build removed 10,861,002,752 allocated bytes of private scratch and rechecked both retained APKs. [RC9 package checkpoint](../HANDOFF.md#candidate-015-rc9)

### Stabilization candidate 0.1.5-rc.8

The Web and Flutter ARM64 debug APKs in `app/.artifacts/candidates/0.1.5-rc.8/android/` reference clean commit `8f31bfc080bcac0c4bfebac422259a577796b498`. Web is 124,894,932 bytes with SHA-256 `889f39f59bbadebb1ec7f3a1b2ba795bfd948089ac2208458e363a1d679d3fad`. Flutter is 153,480,916 bytes with SHA-256 `773ba599b8aaefaf5d51b8dc24d2450e52f24718c37669ed5b4e8bd42e86ad82`. The build provenance and per-APK checks are in the same directory.

Both packages match the actual RC7 APKs for ID `org.typologue.desktop`, version `0.1.5`, code `1005`, ARM64 ABI, API 30 minimum, API 36 target and v2 signing certificate. They passed 16 KiB ZIP and ELF alignment, byte checks for packaged frontend UI and all 779 starter r33 resources, and SQLite quick and foreign-key checks. ADB returned no devices and this host had no KVM. Installation, in-place upgrade and runtime remain open. The build removed 10,851,524,608 allocated bytes of private scratch and reverified both retained APKs afterward. [RC8 package checkpoint](../HANDOFF.md#candidate-015-rc8)

### Stabilization candidate 0.1.5-rc.7

The Web and Flutter ARM64 debug APKs in `app/.artifacts/candidates/0.1.5-rc.7/android/` reference the clean tag commit `e715f890217af7703b6272d6962259b9ba130be3`. Web is 124,858,068 bytes with SHA-256 `dde6a8991d886148dc66756cd0676dccc086987c347a8d1bdf765662007d3b96`. Flutter is 153,448,148 bytes with SHA-256 `0b672e95541ea9748041f323c4e2d5d389680173a368d1d6131b8cb3825444cc`. Their local `SHA256SUMS`, `build-provenance.txt` and per-APK verification logs record the complete build and integrity results.

Both packages declare `org.typologue.desktop`, version `0.1.5` with code `1005`, minimum SDK 30 and target SDK 36. Both passed v2 verification with the RC6 signer (`d1d2bf048c19942a24121fe1d8acc36d882cf4e47a47187357cb59c2e0b5b6c5`), 16 KiB ZIP and native alignment, SQLite integrity, and byte checks for all built frontend assets and 779 starter r33 resources. The standard build omits optional model runtimes. Three available ADB servers returned empty device lists and `/dev/kvm` was absent. Physical installation, package update and runtime acceptance remain open. The qualification removed 10,851,246,080 allocated bytes of private worktrees and build caches before rechecking the retained packages.

### Stabilization candidate 0.1.5-rc.6

Both ARM64 debug APKs come from clean commit `e56226b2694ff4081ac41d1d8b00bde6d4675263`. Package ID `org.typologue.desktop`, version `0.1.5 / 1005`, minimum API 30, target API 36, and the v2 signer match RC3 through RC5. Both APKs pass 16 KiB ZIP placement, alignment of all four ELF load segments, compiled asset byte checks, SQLite quick and foreign-key checks, and all 779 starter r33 payload checks. APKs and the exact provenance, signatures, and per-frontend logs are in `app/.artifacts/candidates/0.1.5-rc.6/android/`.

All three queried ADB servers listed no connected device and KVM was unavailable. Physical installation, in-place upgrades, and interactive WebView, input, and file-provider acceptance remain open. Private build cleanup reclaimed 10,829,443,072 allocated bytes. Both delivered hashes passed again after cleanup. [Candidate handoff](../HANDOFF.md#candidate-015-rc6)

### Stabilization candidate 0.1.5-rc.5

Both standard ARM64 debug APKs come from clean commit `897e237acaea4db9d30daa6c76c4cd15e9467dd5`. They use app ID `org.typologue.desktop`, version `0.1.5`, code `1005` and API 30/36. Each passes Android v2 signing, 16 KiB ZIP placement, alignment of all four ELF load segments, byte-level frontend verification, SQLite integrity and the hashes of 779 built-in starter r33 payloads. The signer fingerprint `d1d2bf048c19942a24121fe1d8acc36d882cf4e47a47187357cb59c2e0b5b6c5` matches RC3 and RC4. Packages, checksums and payload reports are in `app/.artifacts/candidates/0.1.5-rc.5/android/`.

The ADB hosts listed no connected device and the build host has no KVM. In-place installation, WebView startup, device keyboard, file-provider and application lifecycle acceptance remain open. The packages use the standard host build. Verify the separately supported model and neural voice builds on target hardware. [Candidate handoff](../HANDOFF.md#candidate-015-rc5)

### Stabilization candidate 0.1.5-rc.4

The two Android ARM64 packages came from clean commit `fbf2a34a5a0a8a8c3362a1a7f17b2c084ec2b1a0`. Each passed v2 signing, 16 KiB ZIP and ELF alignment, frontend byte verification, integrity of the r33 SQLite dictionary and all 779 pack payload hashes. Their v2 certificate, app ID `org.typologue.desktop` and version `0.1.5 / 1005` match the actual RC3 APK files. Minimum and target SDK remain 30 and 36. The logs, exact payload manifest and SHA-256 archive checks are retained in `app/.artifacts/candidates/0.1.5-rc.4/android/`.

No connected Android device or KVM was available. Physical-device playback, keyboard input, model features and installation over RC3 still need execution.

### Stabilization candidate 0.1.5-rc.3

The Web and Flutter ARM64 debug APKs were built from `c324f18152d0ad6ec5fdf392516693dd5d8bcc57`. Both report `0.1.5` with version code `1005`, min SDK 30 and target SDK 36. The payload checks verified the embedded revision-31 manifest and all 661 files, the embedded build commit and the selected frontend bytes.

Both APKs passed v2 signature verification and 16 KiB alignment of the ZIP and all four ELF LOAD segments. The two APKs share certificate fingerprint `d1d2bf048c19942a24121fe1d8acc36d882cf4e47a47187357cb59c2e0b5b6c5`. This certificate differs from RC1 and RC2. Android requires the same signing certificate for an in-place update. Package hashes and detailed verification are retained under `app/.artifacts/candidates/0.1.5-rc.3/android/`.

ADB listed no device and the host has no KVM. Interactive device acceptance and optional speech, translation and model runtimes remain open.

### Stabilization candidate 0.1.5-rc.2

Both ARM64 debug APKs were built from clean commit `bec5bf1e115522a1ad94f9ce31316bea281f94f7` with revision 31. Static inspection verified the exact build commit, application ID, version `0.1.5` and code `1005`, minimum API 30, target API 36, the compiled frontend and shared EPUB assets, and all 661 manifest payloads. The packaged JNI library has uncompressed 16 KiB ZIP alignment and matching ELF segment alignment. Both packages share a new Android Debug v2 signing certificate. A matching certificate is required for an in-place update. These builds contain the standard engine. Installation, current WebView startup, and optional model workloads remain device acceptance work. [Candidate checkpoint](../HANDOFF.md#candidate-015-rc2)

## APK checks

The Web ARM64 and x86-64 debug APKs and the Flutter x86-64 debug APK passed Android signature verification. Unsigned ARM64 release APKs were built for both frontends. All five declare `org.typologue.desktop`, minimum SDK 30 and target SDK 36, contain the JNI library for their selected ABI, and align native libraries for 16 KiB pages. The manifest from starter pack revision 13 and all 73 listed payloads matched the prepared pack byte for byte.

On Linux, the shared Rust library test suite passed 87 tests, with 11 opt-in tests skipped. The desktop Tauri entry point passed `cargo check`, and the three build wrapper tests passed.

## Portrait runtime

The Android 16 x86-64 emulator reached its launcher in airplane mode using software CPU emulation. Android's package service failed during installation of both Typologue and an independent TTS engine. Restarting the emulator and installing the already transferred APK still left the package operation pending while Android's launcher and system services reported that they were unresponsive. Installed system-voice playback still needs runtime verification.

The Android 11 x86-64 software emulator opened the packaged Web app in airplane mode with the stock Chromium 83 WebView. The first library request waited for the starter pack and study database, then displayed the library without reloading. Entering `wa` on the first Japanese passage advanced the key hint and kept the error count at zero. The app imported and displayed a chapter from a DEFLATE-compressed EPUB through its article import view. The EPUB was supplied through the debug WebView's file input. [Library capture](android/web-library-portrait.png) · [Typing capture](android/web-typing-portrait.png)

The Flutter build uses CanvasKit and needs a WebView that can compile its WebAssembly under the app's content security policy. The Android launcher checks this before loading Flutter. On an Android 11 x86-64 emulator in airplane mode, stock WebView 83.0.4103.120 rejected the check and the Flutter APK displayed each locale's update instructions at a 420-pixel-wide viewport. The APK included starter pack revision 28 and passed APK signature and 16 KiB ZIP alignment checks. A launcher regression checks the successful handoff to Flutter and the two fallback messages. [Chinese notice](android/flutter-webview-update-zh-CN-portrait.png) · [English notice](android/flutter-webview-update-en-portrait.png) · [Flutter web renderer requirements](https://docs.flutter.dev/platform-integration/web)

With the APK's staged assets and content security policy, desktop Chromium loaded the packaged CanvasKit runtime after the probe succeeded. On the Android 11 software emulator, the AOSP WebView 128.0.6613.88 test provider produced a native Chromium assertion during app startup. The independent system WebView Shell produced the same assertion on `about:blank`. With AOSP WebView 119.0.6045.141, the independent shell and Typologue both lost their sandboxed renderer. Software rendering flags on the test provider did not recover the Flutter view. Flutter study and hardware keyboard acceptance still need an Android device with a functioning updated provider. [AOSP WebView 128](https://android.googlesource.com/platform/external/chromium-webview/+/27ac2bdb9a1a4e55dc65bb6cdc752dbfdea3b9f4/128.0.6613.88/) · [AOSP WebView 119](https://android.googlesource.com/platform/external/chromium-webview/+/refs/tags/android-14.0.0_r75/prebuilt/x86_64/)

A fresh Android 16 x86-64 default image used four virtual cores, multithreaded CPU emulation and ANGLE/SwiftShader. After the first SystemServer watchdog restart, the guest completed boot in airplane mode and listed installed apps. Stock WebView 133.0.6943.137 completed its shared library initialization. The system WebView Shell loaded that provider and opened a DevTools socket, then exited with a native `SIGTRAP` while loading `about:blank`.

The signed Flutter x86-64 APK with starter revision 28 passed 16 KiB alignment and installed successfully after SystemServer restarted. Typologue loaded the stock WebView and briefly opened its own DevTools socket. Android's crash buffer recorded a native `SIGTRAP` in the app process before the Flutter view check could observe a rendered app. A second launch of the independent shell recorded the same signal. Android Flutter Study and hardware keyboard interaction remain open on a device with a working WebView.

## Study keyboard

In the packaged Web app on the Android 11 emulator, an ordinary Android virtual key left the system keyboard open. The emulator's QWERTY input device dismissed it and delivered the original key to the focused editor. The same Japanese direct-input checkpoint advanced through `wa` in Standard Study and `wag` in Focus Mode with zero errors. The touch typing action reopened the system keyboard. Hardware typing kept the keyboard open in the article import form and after turning off the keyboard preference in Settings. With Japanese IME mode selected, the hardware key dismissed the keyboard and left the editor focused. Japanese composition requires verification with a Japanese system input method.

In desktop Chromium with the Android bridge stubbed, the Flutter frontend armed the host with the Study editor focused and disarmed it after leaving Study. At a 1320-pixel viewport, the typing action remained available in Focus Mode in direct and Japanese IME modes. The Flutter ARM64 debug APK passed signature and 16 KiB alignment verification. The iOS device and both iOS simulator targets passed Rust cross-checks.

The Android 11 WebView rendered plain kana and punctuation above the bases of annotated words when the reading line used logical end alignment. With flex end alignment, the bases share the same measured bottom edge at 420 pixels in both Standard Study and Focus Mode. Desktop Chromium confirmed the same alignment at 420 and 1320 pixels. [Android Focus Mode capture](android/web-focus-reading-baseline-portrait.png)

In the 420-pixel portrait Web build, touch opened and closed the lookup within the reading sheet. Touching the retry button reset the current partial input in the same run and kept the session counts. The exit control restored Standard Study. [Android Focus lookup capture](android/web-focus-lookup-portrait.png)

The Android 11 Web app resumed sentences 28–29 of *I Am a Cat* by touch from both Continue Studying and the saved work in Discover. Both actions opened Standard Study with `h` already entered in `hatena`, the original session ID and the same accepted range. The debug APK passed signature and 16 KiB alignment checks. [Android resumed portion](android/web-resumed-portion-portrait.png)

At a 420-pixel viewport, touch swipes crossed both sides of the loaded window in *The Cat Office*. The same original sentence remained within three CSS pixels of its previous position, the range status stayed identical, and practice records were unchanged. The stock Chromium 83 WebView kept 12 CSS pixels between the footer's range, length, estimate and progress fields and 10 CSS pixels between the fields and actions. The Web debug APK passed signature and 16 KiB alignment checks. [Android scrolling preview](android/web-portion-scroll-portrait.png)

In the 420-pixel Android 11 Web build, the completion excerpt and Article review marked the exact skipped `吾輩` in an imported excerpt of *I Am a Cat*. Opening the next portion by touch started at sentence 2 and showed zero fully typed sentences and one traversed sentence of three. The original checkpoint matched before and after review and preview. The package passed signature and 16 KiB alignment checks. [Article review](android/web-portion-coverage-review.png) · [Next portion](android/web-portion-coverage-portrait.png)

On the Android 11 emulator, reopening the fully traversed excerpt showed its first skipped sentence and the action to select it. A touch selection followed by Back preserved the existing practice sessions. Confirming the same one-sentence draft by touch opened Study with a fresh session and archived the original skipped attempt. The Web APK passed signature and 16 KiB alignment checks. [Finished preview](android/web-portion-revisit-preview.png) · [Selected draft](android/web-portion-revisit-selected.png)

## Mistake Words

The packaged Web app on the Android 11 emulator completed a newly imported Japanese passage on a clean second attempt. The completion review opened a scoped drill for the earlier mistake. Tapping the source opened the original sentence and its neighbor. Returning by touch kept the typed answer and hint, and the saved completion checkpoint matched the one before the drill. [Android portrait source preview](android/web-mistake-source-portrait.png)

## Public articles and feed refresh

At a 420-pixel-wide Android 11 viewport, the packaged Web app opened the Irodori greetings overview by touch. The top of the overview and the existing source text were visible. Back returned to Discover with the same practice session list. Tapping Start in the overview activated the pinned lesson. The APK passed signature and 16 KiB alignment verification. [Android portrait overview](android/web-overview-entry-portrait.png)

In a landscape Android 11 WebView, the packaged Web app opened the local *I Am a Cat* preview and played its exact stored summary WAV. The media clock advanced, selecting the Irodori preview paused the original audio, and the practice session list stayed unchanged. [Android landscape preview](android/web-discover-summary-landscape.png)

Adjacent Discover metadata items on the same line had a 12-pixel gap at the 840-pixel-wide landscape viewport and the 420-pixel-wide portrait viewport. The landscape check included the article preview and the result list.

At a 420-pixel-wide viewport on the Android 11 Web build, Discover offered feed refresh and the URL import form. The native transport refreshed Hankyoreh and Yonhap and cached 110 entries. The app imported the same Hankyoreh article by its direct URL, by a URL redirected from `hani.co.kr` to `www.hani.co.kr`, and by opening its feed entry. The imports saved the same readable body and retained the relevant source URL and feed attribution. [URL import form](android/web-import-url-portrait.png)

In airplane mode, all three saved articles reopened and a failed refresh returned the 110 cached previews. The engine rejected a loopback URL, and Android TLS rejected servers with a mismatched hostname and an untrusted certificate. The Rust regression covers the raw HTTP body formats and the shared public-address and redirect rules. Both Android x86-64 debug APKs passed signing and 16 KiB alignment checks. The interactive test used the Web APK with a smaller bundled test pack and stripped debug symbols.

## Native backup export

The x86-64 Web and Flutter debug APKs passed APK signature and alignment checks with the Android document picker included. The Android 11 Web app opened Backup and restore from the portrait settings screen. The CSV picker canceled without creating a file, and the ZIP picker saved to Downloads and reported success. Both returned focus to the originating export button. The exported archive and SQLite checksum matched. [Backup and restore capture](android/web-backup-portrait.png)

The restore control opened Android's `ACTION_OPEN_DOCUMENT` ZIP picker. Keyboard navigation in DocumentsUI selected the test files on the Android 11 software emulator. Canceling the picker returned focus to Restore backup. Selecting a damaged ZIP displayed the validation error and kept the local store. [System picker capture](android/web-picker-portrait.png) · [Validation error capture](android/web-restore-invalid-portrait.png)

A valid export from the same app opened the confirmation with the selected filename. Canceling kept the current English interface and a local article added after export. Selecting the archive again and confirming restored the Chinese interface and replaced the local store with the snapshot. The source archive's checksum remained intact and the app cleared both private staging directories. An earlier direct call to the Android save command also wrote and verified a CSV report. [Restore confirmation capture](android/web-restore-portrait.png) · [Restored state capture](android/web-restored-portrait.png)

On Linux, eight backup integration tests passed. The archive tests exercised preview, cancellation, malformed input, replacement, and cleanup of the private staging files. The shared Rust library test suite passed 87 tests, with 11 opt-in tests skipped.

## Language-pack import

The Android 11 Web app opened the system picker from Resources in airplane mode. Canceling returned to Resources, and a damaged `.typopack` showed the validation error. The valid Korean exchange preview showed the 20,480-byte source, estimated installed range and peak space. The app compiled 15 dictionary rows and measured 31,910 installed bytes. The source archive matched its original SHA-256 after uninstall, and the private copy was absent after preview. [System picker](android/web-pack-picker-portrait.png) · [Import preview](android/web-pack-preview-portrait.png) · [Import result](android/web-pack-result-portrait.png)

The activation action reloaded the app in the same process. A lookup in the installed pack returned the Korean Basic Dictionary entry `krdict-entry:40295:1` for `도서관`. Switching back to the bundled pack recovered the same Japanese checkpoint and allowed the inactive Korean pack to be removed. [Removal confirmation](android/web-pack-remove-portrait.png)

Web and Flutter x86-64 debug APKs passed signature and alignment checks. Both compiled frontends also opened the installed Korean pack by itself on Linux and displayed and completed all four lines of its dialogue without a manual language switch. Interactive Flutter acceptance on Android requires a WebView that supports its renderer.

### Original-file deletion

The Web app used the native picker on the Android 11 emulator in airplane mode to select separate copies of the 20,480-byte Korean exchange archive. A default installation and a canceled preview after opting in both preserved the source checksum. With permanent deletion selected, the 31,910-byte installation was committed before the document provider removed the original. Replaying the import returned the same `deleted` receipt. The persisted receipt contained the outcome and no document URI. In a separate import, editing the original after preview preserved the edited file and returned `retained` for the installed private copy. [Document provider API](https://developer.android.com/reference/android/provider/DocumentsContract#deleteDocument(android.content.ContentResolver,android.net.Uri))

The two opt-in outcomes were repeated at a 420-pixel-wide viewport with the current Web build. The emulator package used a smaller bundled fixture and stripped debug symbols. The deletion result matched the file's absence from Downloads. The retention result matched the edited file's checksum. [Review](android/web-pack-cleanup-review-portrait.png) · [Original retained](android/web-pack-cleanup-retained-portrait.png) · [Original deleted](android/web-pack-cleanup-deleted-portrait.png)

Both Android x86-64 APKs passed signature and 16 KiB alignment checks. The iOS simulator target cross-checked the shared import code. Android runtime verification used the Web frontend.

## Dedicated sentence translation

The Android NDK built the CPU-only CTranslate2 4.9.2 and SentencePiece 0.2.3 runtime for x86-64 and ARM64. A C-only shared-library link verified both archives, including their C++ runtime. The Web x86-64 and Flutter ARM64 debug APKs passed signature and 16 KiB alignment checks. Both contained the verified starter pack and the linked runtime for the requested ABI.

The Android 11 x86-64 emulator translated a short Japanese greeting to English with real INT8 OPUS-MT weights. The native bridge probe also exercised a missing model, invalid UTF-8, excess input, an expired deadline and insufficient output capacity. The bridge loads at most one model at a time and releases it after each request. It checks the 20-second app deadline during decoding and after model loading. A synchronous runtime stage may overrun that deadline before the check. A longer Japanese sentence timed out under software CPU emulation. Performance on physical devices remains open.

The Web app opened the native document picker in airplane mode at a 420-pixel-wide viewport. After validating the local archive, the review displayed the Japanese-to-English direction, source filename and 83.3 MB size. The original-file deletion control started unchecked. The committed release measured 83,297,282 bytes, preserved the original archive and returned the same receipt on replay. [Translation model review](android/web-translation-import-portrait.png) · [Installed release](android/web-translation-installed-portrait.png)

Activation kept the same app process and loaded the selected model. Standard Study translated the imported greeting to `Hi.` and labeled it as a dedicated model translation. The matching SQLite row persisted the result, and a second request returned the cached value. Resources showed the installed direction and protected the running release. After stopping the model and applying the change, the app released the installation for removal and kept the source archive. [Study translation](android/web-translation-study-portrait.png) · [Model details](android/web-translation-details-portrait.png)

The Linux regression verifies detached Android-style model staging, update direction mismatches, malformed archives and receipt replay. It also verifies loaded translation release leases. The shared Rust library and backup suite passed 102 tests, with 11 opt-in tests skipped. The iOS simulator target cross-checked the shared resource import and activation code.

The Android 11 x86-64 probe with the updated bridge translated `Please close the door.` as `请关上门` using `>>cmn_Hans<<`. It returned an error and zero bytes for a token missing from the vocabulary. The same probe translated an untagged Japanese greeting as `Hi.`. The ARM64 and x86-64 translation archives both passed their native link checks. [Tagged model format](../design/architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats)

## Managed neural speech

The NDK built the CPU Sherpa-ONNX v1.12.20 bridge with ONNX Runtime 1.17.1 for ARM64 and x86-64. The combined speech and translation shared-library probes resolved both runtimes for both ABIs with 16 KiB load-segment alignment. A Web x86-64 debug APK built with both runtime archives. Mobile runtime setup (`typologue-app: README.md#mobile-offline-neural-speech`)

An early APK aborted when ONNX Runtime raised a cancellation exception. The Android archive now preserves the original compiler objects and their unwind tables while renaming third-party symbols shared with the translation runtime. The combined libraries contain one C++ exception runtime and unwind records for both bridge entry points. The x86-64 Android probe returned errors for a malformed graph and an expired deadline and exited normally in both cases.

The detached speech import regression checks family and language matching, source handle ownership, and publication of the verified voice. The Linux Rust library and backup suite passed 103 tests, with 11 opt-in tests skipped. The shared native bridge independently produced 22.05 kHz mono PCM with a real English VCTK model and rejected a malformed tokenizer while keeping the process alive.

The Web app opened the Android 11 document picker in airplane mode. Selecting the English VCTK archive showed the correct language, filename, and 76.6 MB import estimate. The permanent deletion option started unchecked. The emulator used the Web APK with stripped debug symbols. [Voice import review](android/web-neural-voice-import-portrait.png) · [Import progress](android/web-neural-voice-progress-portrait.png)

The initial 15-second budget expired on this software-emulated CPU, and the app now allows 60 seconds for mobile synthesis including model loading. A separate run with the repaired Android bridge reached its 120-second probe deadline on the same English model and returned a timeout with zero audio while the emulator kept running. Successful voice installation, in-place activation, playback and update remain open on physical Android hardware.

### Korean eSpeak frontend

The optional Korean builds for ARM64 and x86-64 passed the native links and the 16 KiB segment checks. The x86-64 Web APK with starter revision 31 passed signature and ZIP alignment verification. Its WebView assets include the licenses from the pinned eSpeak NG and Piper phonemizer sources. The full mobile build also verifies that the shared PCM variation check is available in Android's neural speech provider. Mobile build (`typologue-app: README.md#korean-voices-in-mobile-builds`)

The signed Web build opened the Android 11 system Files picker in airplane mode. Selecting `korean-voice.typovoice.tar` displayed Mimic 3 KSS Korean, its 63,713,280-byte archive size and its 63,697,973-byte installation estimate. The preview reported a configured runner and left the permanent deletion switch off. A generic app-level error banner was also visible; the picker returned this preview successfully. The run stopped at the import review. [Korean voice import review](android/web-korean-neural-voice-import-portrait.png)

On the offline Android 11 x86-64 emulator, a native phonemizer probe converted the Mimic 3 greeting to IPA. It rejected missing, empty and corrupt phonemizer trees and reproduced the exact original IPA after loading the valid tree again in the same process. A whole-model synthesis probe reached the 210-second test deadline on the software CPU and returned zero audio. The same mobile bridge on native Linux synthesized real Korean Mimic 3 and English VCTK at 22.05 kHz with repeated loads and recovery. Korean playback inside Typologue still needs a device run. Korean voice archive (`typologue-app: README.md#korean-mimic-3`)

## Local language models

The NDK built linked llama.cpp archives for ARM64 and x86-64. A combined shared library containing llama.cpp, CTranslate2 and Sherpa-ONNX resolved all three native interfaces with one C++ exception runtime and 16 KiB load-segment alignment. The x86-64 Web debug APK and ARM64 Flutter debug APK passed signing and alignment checks with all three runtimes. Build and model import (`typologue-app: README.md#mobile-offline-language-models`)

The Android 11 x86-64 emulator loaded the published Qwen2.5 0.5B Q4_K_M weights in airplane mode. Cancellation during decode returned an interruption with zero output in 0.73 seconds. A subsequent arithmetic prompt on the same model handle returned the expected `4`. That probe took 213 seconds under software CPU emulation. Device latency and memory acceptance remain open.

The Web app opened the native Files picker in airplane mode at a 420-pixel-wide viewport. The actual Qwen2.5 0.5B archive reached the review screen with its 491.4 MB source size and measured installation estimate. The original-file deletion option started unchecked. The test APK used stripped debug symbols and optimized SHA-256 code to verify the large archive under software emulation. [Model import review](android/web-language-model-import-portrait.png)

The installation published 491,411,805 bytes, retained the original archive and replayed the same receipt. **Restart and use model** activated the release within the same process. Storage reported the running release, the measured weights and support files, and an active removal lock. Pressing Home during an uncached translation and reopening the app kept that request eligible to finish. The selected release remained active after a process restart. [Installed model](android/web-language-model-installed-portrait.png) · [Model details after restart](android/web-language-model-details-portrait.png)

The resumed sentence translation and a new article overview both reached the 60-second inference limit on the software emulator. Each returned a failed state with no generated text, while the app remained open. The native probe used a longer deadline to verify real generation separately.

The Rust regression exercises background deferral and retry, and verifies that a cached overview stays available while the provider is paused. A Linux smoke probe called the same Rust provider and native bridge with the real model, verifying model reuse, idle release, cancellation on an injected pressure event and successful generation after foreground entry. Resource tests cover checksum validation, staging, lease protection and rejection of a language model archive containing an executable. [Scheduling and lifecycle](../design/subsystems/local-analysis.md#4-scheduling-and-lifecycle)
