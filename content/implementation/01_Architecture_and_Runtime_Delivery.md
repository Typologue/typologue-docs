# 01. Overall Architecture and Cross-Platform Delivery Pipeline

Typologue's runtime architecture is built around a single core goal: consolidating all business logic, dictionary and tokenization engines, local databases, offline models, and audio pipelines into a single Rust crate (`typologue`), so that both the Web and Flutter frontends remain pure presentation and interaction layers and can seamlessly reuse the exact same frontend build artifacts across native desktop shells, native mobile containers, and local browser mode.

## 1.1 Single Core and Dual Delivery Forms

In `app/src-tauri/Cargo.toml`, the Rust project is organized using the Rust 2024 Edition (MSRV 1.88) and uses Cargo features to isolate two categories of executable targets:

- Native application binary `typologue` (`default = ["desktop-shell"]`): enables `tauri = "2"` and `gtk = "=0.18.2"` on Linux, bundles static frontend assets into a native WebView shell, and invokes core Rust functions directly via Tauri commands with zero network overhead.
- Local daemon binary `typologue-daemon` (`--no-default-features --features daemon-cli`): strips out Tauri and GTK dependencies, retaining only the core engine and a standard I/O JSON-RPC channel (`app/src-tauri/src/bin/typologue-daemon.rs`) to support headless desktop environments and browser mode.

In the browser distribution package, the Node.js launcher chain (`app/scripts/browser-launcher.mjs` -> `browser-server.mjs` -> `browser-engine.mjs` -> `browser-socket.mjs`) assumes the host role:

```mermaid
sequenceDiagram
  participant User as Browser (Chrome/Firefox)
  participant Server as browser-server.mjs (127.0.0.1)
  participant Bridge as browser-bridge.js
  participant Daemon as typologue-daemon (stdio JSON-RPC)

  Server->>Daemon: Spawn child process with data_dir & pack_dir
  User->>Server: GET /?token=<one-time-token>
  Server-->>User: HTML + browser-bridge.js
  Bridge->>Bridge: Move token from URL hash/query to sessionStorage
  Bridge->>Server: POST /api/invoke (X-Typologue-Token + Origin check)
  Server->>Daemon: JSON-RPC request line (correlated by id)
  Daemon-->>Server: JSON-RPC response / async notification
  Server-->>Bridge: JSON response or WebSocket push event
```

This browser bridge implementation provides the following security and engineering properties:

- One-time token isolation: immediately upon initial page load, `browser-bridge.js` moves the random token from the URL into tab-scoped `sessionStorage` and cleans the address bar, preventing the token from leaking into browser history or Referer headers.
- Strict origin and request body limits: `browser-server.mjs` binds exclusively to an ephemeral port on `127.0.0.1`, validates HTTP `Origin` and WebSocket handshake headers, and rejects oversized payloads, unauthorized static path traversal, and exposure of internal error stack traces (verified by `app/scripts/browser-server.test.mjs`).
- Decoupled notifications and responses: `browser-engine.mjs` assigns a monotonically increasing ID to every request, so when the Rust engine proactively pushes asynchronous events during long-running analysis or resource imports, the response correlator never mismatches RPC return values due to interleaved notifications.

## 1.2 `EngineBridge` Abstraction and Transparent Frontend Switching

The Web frontend calls `window.__TAURI__.core.invoke` through `app/web/src/bridge.ts` (538 lines), while the Flutter frontend bridges to the same global object via JS Interop in `app/flutter/lib/bridge.dart` (224 lines). In browser mode, `browser-bridge.js` injects a `window.__TAURI__.core.invoke` and event subscription interface with the exact same signature before any page scripts execute.

Frontend business logic requires no conditional branches to detect whether it is running inside a Tauri WebView or in Chrome/Firefox. This design allows all end-to-end smoke tests, screenshot captures, and cross-platform debugging to run directly in headless Chrome against the real daemon while guaranteeing identical behavior between the native shell and the browser bundle.

## 1.3 Compile-Time Version and Environment Metadata Injection

At compile time, `app/src-tauri/build.rs` embeds build identity metadata into dedicated raw environment variables, which the Rust engine assembles into a read-only `BuildInfo` struct exposed to the `library` RPC and diagnostic logs:

- Git state fields: `gitCommit`, `gitTimestamp`, `gitTag`, and `gitDirty` (computed from `git describe` and working-tree state; left empty with a warning when built outside Git).
- Toolchain and runtime baselines: primary compiler version, target architecture triple, and minimum ABI requirements (such as `GLIBC_2.34` on Linux).
- Packaging cleanliness verification: release candidate build scripts run offline compilation inside an isolated `git worktree add --detach <tag>` directory, ensuring `gitDirty == "false"` and keeping build artifacts from polluting the development workspace.

## 1.4 Cross-Platform Build Orchestration, Pack-Free Delivery, and CI Pipeline

The project follows a decoupled three-repository architecture (`app` / `docs` / `resources`): `app` depends solely on its in-repo `app/shared/` directory (i18n catalogs, default configuration, IPA fonts, KanjiVG components, and baseline rules), stages only frontend UI assets in `generated/ui` at build time, and never bundles any language packs or corpora. On first launch, the engine starts in pack-free mode (`Pack::empty` / `typologue-empty`), and all four categories of offline resources are imported externally by the user on demand.

The unified build entry point consists of `app/scripts/build.mjs` and the platform helper module `app/scripts/build-platform.mjs`, selecting the frontend and delivery format via positional and flag arguments: `npm run build -- web|flutter [--browser | --android | --ios | --no-bundle] [--debug] [--ui-only]`. The automated CI pipeline lives in `app/.github/workflows/build.yml`, pinning all toolchain versions (Node `22.15.0`, Rust `1.100.1`, Flutter `3.50.2`, Java `17`, Android API `36` / Build-Tools `35.0.0` / NDK `30.0.16248370`, and Xcode `16.2`), automatically running standalone tests and building artifacts across both frontends × 5 platforms (Linux / macOS / Windows / Android / iOS).

### Linux x86-64: Ubuntu 22.04 Jammy `glibc 2.35` Compatibility

When a development host runs a newer Linux distribution, linking directly against the host `libc` produces binaries that fail to start on Ubuntu 22.04 LTS. The project solves this with a relocatable Jammy sysroot:

- `app/scripts/relocate_linux_sysroot.py` and `app/scripts/linux-sysroot-cc.sh` relocate symlinks and linker paths inside the sysroot, and allow Cargo to take over `CC` and `LINKER` whenever `TYPOLOGUE_LINUX_SYSROOT` is configured.
- After producing each `.deb` package and browser `.tar` archive, the verification pipeline runs `readelf --version-info` to extract all `GLIBC_*` symbols, asserts that the maximum version is `$\le 2.35$` (measured maximum is `GLIBC_2.34`), and uses Jammy's `ld-linux-x86-64.so.2 --list` to confirm full dynamic library resolution.

### Android ARM64: 16 KiB Page Alignment and Static C++ Runtime Linking

Android 15+ devices mandate 16 KiB memory page alignment for native `.so` libraries, while offline speech and inference must be linked into the package without requiring network access:

- When `TYPOLOGUE_ANDROID_{INFERENCE,SPEECH,TRANSLATION}_ROOT` are detected, `link_mobile_runtime` in `app/src-tauri/build.rs` statically links `libtypologue_gguf.a`, `libtypologue_mobile_speech.a`, and `libtypologue_mobile_translation.a` for the target ABI, enabling the `typologue_mobile_speech_espeak` conditional compilation flag as needed.
- During packaging, NDK `llvm-strip --strip-debug` strips debug symbols, `lib/arm64-v8a/libtypologue.so` is stored uncompressed (`ZIP_STORED`) in the APK, aligned via `zipalign -P 16 -p 4`, and signed with `apksigner` v2; finally, ELF `PT_LOAD` segment header verification confirms that all four load segments satisfy both the 16,384-byte alignment and virtual-offset congruence constraints.
- The Android Flutter shell includes startup probe logic (covered by unit tests in `app/scripts/build-platform.test.mjs`) that launches the CanvasKit renderer only when WebView supports WebAssembly compilation, and otherwise displays a localized WebView upgrade prompt to prevent blank-screen crashes on older systems.

### Windows / macOS / iOS Platform Adaptation Boundaries

The engine's low-level platform layer under `app/src-tauri/src/platform/` is split by operating system into `desktop.rs`, `warm_server.rs`, `desktop_document/{macos,windows}.rs`, `desktop_speech.rs`, `windows/{file_id,translation_process}.rs`, `android/host.rs`, and `ios/{document,network,speech}.rs`, abstracting native file pickers, file-identifier safeguards against accidental deletion, persistent pre-warmed local inference processes, system text-to-speech, and mobile lifecycle suspend/resume handling. The Linux and Android build and alignment verification pipelines are fully closed-loop; the Windows browser bundle has been verified under Wine for daemon and launch workflows; and the Apple Silicon macOS cross-compilation pipeline and iOS native bridges have completed compile-and-link probing, with code signing and physical-device acceptance awaiting dedicated hardware hosts.

## 1.5 Main Screen Live Delivery Comparison (Web vs. Flutter)

Both frontends render the "My Practice" main screen via the same Rust engine, maintaining a consistent information hierarchy, full-width card balance, and top-right target-language selector in the widescreen layout:

![Web My Practice widescreen view](../screenshots/web-practice-wide.png)

![Flutter My Practice widescreen view](../screenshots/flutter-practice-wide.png)
