# Runtime and Cross-Platform Delivery

Typologue puts all domain logic, tokenization, SQLite persistence, offline inference, and audio synthesis inside one Rust crate (`typologue`) so that the Web and Flutter frontends stay thin presentation layers and run unchanged across native desktop windows, mobile apps, and local browser tabs.

## Native Shell and Desktop Browser Daemon

In `app/src-tauri/Cargo.toml` (Rust 2024 Edition, MSRV `1.88`), Cargo features separate two executable targets from the same library core:

- Native desktop and mobile app (`typologue`, default feature `desktop-shell`): Embeds the compiled Web or Flutter assets inside a `Tauri v2` WebView container and calls Rust operations directly in process without network overhead.
- Standalone loopback daemon (`typologue-daemon`, `--no-default-features --features daemon-cli`): Drops Tauri and GUI windowing libraries (`GTK`, `WebKitGTK`), exposing the exact same engine operations over newline-delimited JSON on `stdin` / `stdout` (`app/src-tauri/src/bin/typologue-daemon.rs`).

For portable desktop browser archives, a small Node.js host (`app/scripts/browser-launcher.mjs` -> `browser-server.mjs` -> `browser-engine.mjs` -> `browser-socket.mjs`) bridges the browser to `typologue-daemon`:

```mermaid
sequenceDiagram
  participant User as Web Browser
  participant Server as browser-server.mjs (127.0.0.1)
  participant Bridge as browser-bridge.js
  participant Daemon as typologue-daemon (stdio JSON-RPC)

  Server->>Daemon: Spawn child process with data_dir & pack_dir
  User->>Server: GET /?token=<one-time-token>
  Server-->>User: HTML + browser-bridge.js
  Bridge->>Bridge: Move token from URL into tab sessionStorage
  Bridge->>Server: POST /api/invoke (X-Typologue-Token + Origin check)
  Server->>Daemon: JSON-RPC request line (correlated by id)
  Daemon-->>Server: JSON-RPC response / async notification
  Server-->>Bridge: JSON response or WebSocket push event
```

- One-time launch token isolation: On initial load, `browser-bridge.js` transfers the random token out of the URL into tab-scoped `sessionStorage` and scrubs the address bar so tokens never linger in browser history or `Referer` headers.
- Loopback and origin enforcement: `browser-server.mjs` listens only on `127.0.0.1`, checks HTTP `Origin` and WebSocket upgrade headers, caps request body sizes, and blocks path traversal (`app/scripts/browser-server.test.mjs`).
- Correlated requests and push events: Monotonic request IDs keep synchronous RPC replies cleanly separated from interleaved background analysis or import notifications.

## Transport-Independent `EngineBridge`

Web calls `window.__TAURI__.core.invoke` via `app/web/src/bridge.ts`, and Flutter binds to the same global entrypoint via JS interop in `app/flutter/lib/bridge.dart`. In browser mode, `browser-bridge.js` provides a drop-in `window.__TAURI__.core.invoke` and event listener API before application scripts run. Neither frontend needs `if (isBrowser)` branches, which also lets headless Chrome run end-to-end tests and screenshot captures directly against the real Rust daemon.

## Build Metadata and Three-Repository Independence

- Compile-time build identity: `app/src-tauri/build.rs` resolves the repository `.git` directory via `git rev-parse --git-dir` and injects raw Git and toolchain fields (`gitCommit`, `gitTimestamp`, `gitTag`, `gitDirty`, compiler version, target triple, and minimum ABI such as `GLIBC_2.34`) into `BuildInfo`, exposed via `library` for diagnostics.
- Zero build-time dependency on external corpora: `typologue-app` relies only on build-essential files inside `app/shared/` (UI catalogs, default settings, IPA fallback font, `KanjiVG` components, and baseline romaji rules). Without external packs installed, every desktop and mobile target (including Android `StarterPack.kt` when `assets/pack` is absent) boots cleanly with `Pack::empty` (`typologue-empty`); all `.typopack` language packs and model archives live independently in `typologue-resources`.
- Five-platform CI pipeline: `app/scripts/build.mjs` and `app/scripts/build-platform.mjs` drive builds across `npm run build -- web|flutter [--browser | --android | --ios | --no-bundle]` (using relative `tar` paths so Windows `D:\` workspaces never trigger GNU `tar` remote-host parsing). GitHub Actions (`app/.github/workflows/build.yml`) pins Node `22.15.0`, Rust `1.100.1`, Flutter `3.50.2`, Java `17`, Android SDK `36` / Build-Tools `35.0.0` / NDK `30.0.16248370`, and Xcode `16.2` to test, build, and publish frontend-suffixed installers (`*.deb`, `*.dmg`, `*-setup-*.exe`, signed `*.apk`, unsigned `*.ipa`, and `Typologue-browser-*.tar`) across all 2 frontends $\times$ 5 platforms.

### Linux `x86-64`: Ubuntu 22.04 `glibc 2.35` Sysroot Linking

Linking directly against a rolling-release developer workstation's `libc` breaks compatibility with Ubuntu 22.04 LTS. `app/scripts/relocate_linux_sysroot.py` and `app/scripts/linux-sysroot-cc.sh` provide a relocatable Jammy sysroot when `TYPOLOGUE_LINUX_SYSROOT` is set; post-build checks inspect `readelf --version-info` to verify all `GLIBC_*` symbols remain $\le 2.35$ (measured maximum `GLIBC_2.34`) and resolve cleanly under Jammy's dynamic loader.

### Android `ARM64` and iOS `ARM64` Packaging

- Android 15+ 16 KiB page alignment and APK signing: `app/src-tauri/build.rs` statically links optional mobile runtimes (`libtypologue_gguf.a`, `libtypologue_mobile_speech.a`, `libtypologue_mobile_translation.a`), strips debug symbols with `llvm-strip`, stores `lib/arm64-v8a/libtypologue.so` uncompressed (`ZIP_STORED`), aligns to 16,384-byte `PT_LOAD` boundaries, and signs CI release APKs via `apksigner` (v1/v2/v3, using configured keystore secrets or a generated PKCS#12 release certificate) so published `.apk` packages install directly on Android 11+ devices.
- Flutter WebView safety check: On Android startup, the Flutter bootstrapper tests WebAssembly compilation under CanvasKit's Content Security Policy before loading the renderer, showing a localized offline WebView update guide instead of a blank screen on restricted older WebViews.
- iOS XcodeGen framework deduplication: `app/src-tauri/tauri.ios.conf.json` declares only Typologue's extra Apple SDK frameworks (`AVFAudio`, `GameController`, `Network`, `UniformTypeIdentifiers`) without repeating Tauri's built-in XcodeGen template dependencies (`Security`, `UIKit`, `WebKit`, `Metal`), producing unsigned `arm64` `.ipa` packages ready for local Xcode or sideload signing.

### Platform Host Modules

OS-specific adapters under `app/src-tauri/src/platform/` isolate file pickers, Trash/delete file-ID verification (`windows/file_id.rs`, `ios/document.m`, `android/host.rs`), lazy warm `llama-server` management (`warm_server.rs`), native TTS (`desktop_speech.rs`, `ios/speech.m`), and mobile lifecycle/TLS bridges (`ios/network.m`).

## Web and Flutter Home Views Side by Side

Both frontends render `My Practice` against the same Rust engine state:

![Web My Practice widescreen view](../screenshots/web-practice-wide.png)

![Flutter My Practice widescreen view](../screenshots/flutter-practice-wide.png)
