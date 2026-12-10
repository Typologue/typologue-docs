# iOS build verification

The iOS and iPadOS build uses the same staged Web or Flutter UI and starter pack as the other native hosts. Tauri's Xcode configuration links `AVFAudio`, `GameController`, `Network`, `Security` and `UniformTypeIdentifiers`, sets iPhone and iPad orientations, and includes the `assets/` bundle resource directory. iOS build instructions (`typologue-app: README.md#ios-and-ipados`)

## Cross-build checks

On Linux, Rust 1.100.1 and Clang 22 built the ARM64 iOS static library using iPhoneOS 16.5 SDK headers. The archive included the compiled Objective-C speech bridge. A small arm64 Mach-O link probe pulled that bridge from the archive and resolved its `AVFAudio`, `Foundation` and `UIKit` dependencies. The ARM64 simulator Rust target passed `cargo check` separately. [SDK used for cross-checking](https://github.com/theos/sdks/releases/tag/master-146e41f)

Both frontend staging commands produced the selected UI and the same starter manifest. The 18 generated Typologue icon files matched the filenames in the pinned Tauri iOS asset catalog. On Linux, all nine platform unit tests, the desktop Tauri check and the three build wrapper tests passed.

The native ZIP and CSV export, Files ZIP open and `.typopack` import bindings passed the ARM64 device archive build and ARM64 simulator check. The Objective-C document picker compiled with warnings treated as errors. An ARM64 Mach-O link probe pulled both picker entry points from the device archive and resolved the UIKit and UniformTypeIdentifiers dependencies against the iPhoneOS SDK. The bundle plist declares the `.typopack` extension.

The optional move to Trash passed the ARM64 device static library build and ARM64 simulator check. The updated document picker and Trash bridge compiled for both targets with warnings treated as errors. An ARM64 Mach-O link probe resolved the picker, scope release and Trash entry points against Foundation, UIKit and UniformTypeIdentifiers. Linux tests covered the shared detached copy, rejection of a substituted symlink, canceled and failed imports, receipt replay and backup import and export.

## Public articles and feed refresh

The HTTPS bridge passed the ARM64 device static library build and ARM64 simulator check. Clang compiled it for both targets with warnings treated as errors, and static analysis reported no diagnostics. An ARM64 Mach-O probe linked the bridge from the complete device archive and loaded Network, Security and Foundation through the archive's framework linker options. Linux regressions covered HTTP response framing, redirect validation and rejection of a private IPv4 destination embedded in the well-known NAT64 prefix. The Android 11 Web build refreshed two public feeds and imported a redirected article through the shared mobile transport interface. [Apple TLS server name](https://developer.apple.com/documentation/security/sec_protocol_options_set_tls_server_name%28_%3A_%3A%29) · [Apple trust evaluation](https://developer.apple.com/documentation/security/trust)

iPhone and iPad runtime acceptance remains pending. Exercise URL import, public redirects, RSS and Atom refresh, opening a feed item and reopening saved text in airplane mode. Check hostname and certificate rejection and repeat the public retrieval on an IPv6-only network.

## Dedicated sentence translation

The ARM64 iOS 15 device build compiled the engine with the linked CTranslate2 and SentencePiece runtime. A Mach-O probe linked the translation and Files picker entry points from the Rust archive. The linked bridge supplied its libc++ and Core Foundation dependencies through Mach-O linker options. A separate probe linked the Tauri entry point and permitted the eight Swift symbols supplied by Xcode. Both ARM64 and Intel simulator Rust builds included the translation and picker objects with iOS 15 simulator deployment metadata. C ABI link probes for the native runtime on both simulator architectures used TAPI stubs reconstructed from the exported SDK symbol tables and reexports. The full simulator app still needs an Xcode build. [Device SDK export](https://github.com/theos/sdks/releases/tag/master-146e41f) · [Simulator SDK export](https://github.com/MagicFoundation/PlatformSDKs/tree/341c3c0a23fad40765fd902eb37ebf68b085d44b/iPhoneSimulator16.4.sdk)

The Files picker resolves TAR by extension to support iOS 15. The shared importer regression exercised archive corruption, direction restrictions, private staging and receipt replay. The Linux core and backup suite passed 102 tests, with 11 opt-in cases skipped. The Android x86-64 Web APK rebuilt with the shared mobile build changes and passed signature and alignment checks. [Apple TAR type availability](https://developer.apple.com/documentation/uniformtypeidentifiers/uttypetararchive)

An iPhone or iPad runtime test is still required for Files selection, Trash, in-place activation and actual OPUS-MT output. Use the same managed archive described in the build instructions and exercise Preview, Standard Study, cache reuse and inactive release removal in airplane mode. Build instructions (`typologue-app: README.md#ios-and-ipados`)

The mobile bridge with model-defined source tags compiled for ARM64 iOS and both simulator architectures. The ARM64 iOS device probe linked the updated translation archive alongside the speech runtime. The two simulator link checks reached missing system export tables in the partial simulator SDK. [Tagged model format](../design/architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats)

## Managed neural speech

The patched Sherpa-ONNX v1.12.20 bridge and ONNX Runtime 1.17.1 compiled for the ARM64 device and both simulator architectures. A strict iOS 15 ARM64 Mach-O probe linked the speech and translation archives together, including their separate native dependency symbols. The ARM64 Rust shell probe linked both providers and the Files picker while allowing the eight Swift symbols supplied by Xcode. Both simulator Rust targets compiled. The simulator link requires a complete Xcode SDK. Mobile runtime setup (`typologue-app: README.md#mobile-offline-neural-speech`)

On Linux, the same bridge synthesized 22.05 kHz PCM from an English VCTK model and returned errors for a damaged tokenizer, an invalid graph, insufficient output capacity, and an expired deadline. iPhone and iPad acceptance remains pending for Files selection, exact-release preview and Study playback, update and deactivation in place, and removal of the inactive release.

The optional eSpeak build of the pinned Sherpa-ONNX runtime cross-built for arm64 iOS 15 with the iPhoneOS 16.5 SDK. The standalone and combined Mach-O probes linked the lexicon and eSpeak entry points, including the CTranslate2 runtime in the combined probe. The arm64 Rust shell also cross-checked with the optional eSpeak archive selected. Files import and Korean playback on iPhone and iPad still need device verification. Mobile Korean voices (`typologue-app: README.md#korean-voices-in-mobile-builds`)

## Local language models

The linked llama.cpp runtime built for ARM64 devices and both ARM64 and Intel simulators with iOS 15 as the deployment target. Standalone native links resolved the GGUF bridge and libC++. The ARM64 device Rust application archive built with llama.cpp, CTranslate2 and Sherpa-ONNX. A combined native probe linked all three runtimes with the UIKit lifecycle bridge and resolved the foreground, background and memory-warning notifications. The two simulator Rust archives built with all three runtimes, and native llama.cpp and CTranslate2 linked together on both simulator architectures.

The Linux cross-toolchain lacks the Tauri Swift objects for a complete device app link and several framework exports needed for the combined simulator link. Physical iPhone and iPad inference, lifecycle delivery and memory use remain open. Build and model import (`typologue-app: README.md#mobile-offline-language-models`)

## Study keyboard

The hardware keyboard query built in the ARM64 iOS static library and passed the ARM64 simulator Rust check. A Mach-O probe resolved the native query from the device archive and loaded Game Controller through its framework linker option. The shared frontend tests exercised virtual-key filtering, focus preservation, IME commit ordering, and late replies after touch reopening and navigation. [Game Controller keyboard API](https://developer.apple.com/documentation/gamecontroller/gckeyboard)

Chromium checks ran the compiled Web and Flutter frontends with a simulated iOS host response. In portrait Standard Study and Focus Mode, browser-driven keystrokes advanced the saved practice checkpoint, the editor kept focus with the keyboard hint applied, and Start typing restored the original input mode.

iPhone and iPad acceptance remains pending. In Standard Study and Focus Mode, open the soft keyboard with Start typing, type with a connected physical keyboard, then reopen the soft keyboard by touch. Check the first keystroke and subsequent progress in direct input, and verify that an active Japanese composition can commit before suppression. Repeat with the preference off, with no physical keyboard attached and in text fields outside Study.

## Xcode and device acceptance

Creating and opening the complete iOS app requires macOS and Xcode. Device checks cover a clean offline launch, loading the bundled starter pack, keyboard entry in portrait, and playback of a bundled recording and an installed system voice. The checks also cover foreground recovery after stopping synthesis in the background and both iPhone and iPad layouts.

Picker acceptance on iPhone and iPad covers ZIP and CSV save, Files selection and cancellation, rejection of malformed files, and confirmed backup replacement with checkpoint and preference recovery. Language-pack acceptance also covers exchange import, activation, bundled fallback and removal of an inactive release. These interactive checks are pending. The cross-build checks used Linux without Xcode or an iOS simulator runtime.

For original-file cleanup, exercise an eligible `.typopack` in Files with the switch on and off. Check that a successful move is recoverable in Files and that the installed pack opens. Repeat with a canceled import, a damaged archive, a replaced original, and a provider that denies Trash access. Check that the original or its replacement stays in Files, and check the reported outcome when the installation succeeds. These file-provider checks are pending on iPhone and iPad.
