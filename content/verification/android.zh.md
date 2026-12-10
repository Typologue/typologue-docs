# Android 构建与离线验证

Android 宿主环境使用 Tauri CLI 2.11.5、JDK 21、Android SDK Platform 36 与 NDK r30 构建。Web 与 Flutter 构建共用相同的原生应用 ID 与相同的入门语言包。Android 构建说明（`typologue-app: README.md#android`）

## 稳定候选版 0.1.5

标准 Web 与 Flutter ARM64 APK 均基于干净提交 `3c0198cb6be28cf3f7166457a643f6e97a198f9d` 构建。Android Debug v2 签名、纯 ARM64 载荷、16 KiB ZIP 对齐以及所有 ELF 加载段对齐均已通过检查。包检查显示应用标识为 `org.typologue.desktop`，版本号为 `0.1.5`（版本代码 `1005`），最低 API 为 30，目标 API 为 36。打包的清单文件及入门版第 31 版全部 661 个载荷均与发布文件一致。各原生库中的 WebView 资源均包含共享的 EPUB 阅读器；Flutter 库还包含其 WebView 兼容性启动器及编译后的 Dart 应用。这些候选 APK 的安装与运行时验收仍待完成。[候选包与 SHA-256](../HANDOFF.md#build-checkpoint)

### 稳定候选版 0.1.5-rc.14

两个 ARM64 调试版 APK 均来自干净标签 `v0.1.5-rc.14`（`4a6edf6d12cc819fcd654a9953f8af3f3240ccef`）。包标识（`org.typologue.desktop`）、版本 `0.1.5`（`1005`）、最低 SDK 30、目标 SDK 36、ARM64 ABI 与 APK 签名方案 v2 证书（`d1d2bf048c19942a24121fe1d8acc36d882cf4e47a47187357cb59c2e0b5b6c5`）均与 RC13 一致。两者均通过 16 KiB ZIP 与 ARM64 ELF PT_LOAD 对齐检查、内嵌 RC14 提交与标签检查、SQLite 完整性与外键检查，以及全部 1,074 个入门版 r37 载荷校验（`2899761501148b6d0bb6928ce82dd103994d2f7f58fa5259d1b0d761636ced88`，包含 `romaji/japanese-romaji.json`）。验证结束后已立即清理私有 Android 构建临时文件。真机安装与运行时检查仍待完成。RC14 安装包（`app/.artifacts/candidates/0.1.5-rc.14/android/`）

| APK | 字节数 | SHA-256 |
| --- | ---: | --- |
| Web | 149,424,894 | `6b1624f6271c32263fba6970bf57bcfe841ed6fe5e7f0ea7d607c812e432caef` |
| Flutter | 178,014,974 | `92cda98dd8391f9a76488b74fc2b1391c2f8e57efb879e09b00e36a948d42b0e` |

### 稳定候选版 0.1.5-rc.13

两个 ARM64 调试版 APK 均来自干净标签 `v0.1.5-rc.13`（`0c7754cda623fa569dc1b5308e6670f8e10285c3`）。包标识（`org.typologue.desktop`）、版本 `0.1.5`（`1005`）、最低 SDK 30、目标 SDK 36、ARM64 ABI 与 APK 签名方案 v2 证书（`d1d2bf048c19942a24121fe1d8acc36d882cf4e47a47187357cb59c2e0b5b6c5`）均与 RC12 一致。两者均通过 16 KiB ZIP 与 ARM64 ELF PT_LOAD 对齐检查、内嵌 RC13 提交与标签检查、SQLite 完整性与外键检查，以及全部 1,074 个入门版 r37 载荷校验（`2899761501148b6d0bb6928ce82dd103994d2f7f58fa5259d1b0d761636ced88`，包含 `romaji/japanese-romaji.json`）。验证结束后已立即清理私有 Android 构建临时文件。真机安装与运行时检查仍待完成。RC13 安装包（`app/.artifacts/candidates/0.1.5-rc.13/android/`）

| APK | 字节数 | SHA-256 |
| --- | ---: | --- |
| Web | 149,424,894 | `d90849c271d70d84b78d3025b03c8793011106c546149f9aa5a9e33f15057518` |
| Flutter | 178,014,974 | `ece4c1ab539865ad1a263f6a3e1af56d0944964dbca8db52a529426e018c8b77` |

### 稳定候选版 0.1.5-rc.12

两个 ARM64 调试版 APK 均来自干净标签 `v0.1.5-rc.12`（`c5c373f53243952f51dc1fe74ec32e7c35d1d431`）。包标识（`org.typologue.desktop`）、版本 `0.1.5`（`1005`）、最低 SDK 30、目标 SDK 36、ARM64 ABI 与 APK 签名方案 v2 证书（`d1d2bf048c19942a24121fe1d8acc36d882cf4e47a47187357cb59c2e0b5b6c5`）均与 RC11 一致。两者均通过 16 KiB ZIP 与 ELF PT_LOAD 对齐检查、内嵌前端资源验证（10 项 Web 资源与 47 项 Flutter 暂存资源）、SQLite 完整性与外键检查，以及全部 1,073 个入门版 r36 载荷校验（`3cd0b96f0713e9f8e5a592ff4cc5f2947372d209906f86e413589ab5a48807bf`）。先前的全部 976 个 WAV 文件与 6 个 MP3 文件均与 RC11 逐字节一致，新增的 65 个日语咖啡馆场景 WAV 文件均能作为 48 kHz 16 位单声道 PCM 正常解码。构建与验证记录（`app/.artifacts/candidates/0.1.5-rc.12/android/`）

| APK | 字节数 | SHA-256 |
| --- | ---: | --- |
| Web | 149,195,433 | `499c94fce8589f5ff04ae6f056a4e910f454a84c880005d156d5e8bdf3f200df` |
| Flutter | 177,789,609 | `51d2489d689927527a872a4a3f49a4879a3f6d7d7bfa0976030491aa8b9198f6` |

APK 静态校验已通过；真机安装、就地更新与运行时验证仍待完成。私有 Android 构建清理回收了 9,587,789,824 字节（8.93 GiB）的已分配空间，清理后汇总 `SHA256SUMS` 校验通过。

### 稳定候选版 0.1.5-rc.11

两个 ARM64 调试版 APK 均来自干净标签 `897543feecbfe65617743f33778a247ddedcec85`。其包标识、版本代码及 APK 签名方案 v2 证书均与 RC10 一致。两者均通过 ZIP 与 ELF 16 KiB 对齐检查，且包含已在 Linux 上验证的精确入门版 r35 清单及全部 1,008 个载荷。两个 SQLite 数据库均通过完整性检查，且全部 982 个音频文件均与对应 RC10 APK 逐字节一致。构建与验证记录（`app/.artifacts/candidates/0.1.5-rc.11/android/`）

| APK | 字节数 | SHA-256 |
| --- | ---: | --- |
| Web | 135,836,480 | `550ebb5f6fa43eba9904412d431f5f9c79dcef3bcf4d49d24a74a0e059d88de7` |
| Flutter | 164,426,560 | `6cde360bf9194c9a407ac7d2158e85548ce3182203605452a7cffad722d90a0d` |

ADB 在所有可用本地端口均未列出设备，且宿主机无 KVM。真机安装、升级与运行时验证仍待完成。构建后清理了 11,022,757,888 字节的私有临时数据，并重新核验了两个交付文件的哈希值。

### 稳定候选版 0.1.5-rc.10

位于 `app/.artifacts/candidates/0.1.5-rc.10/android/` 的两个 Android ARM64 调试版 APK 均来自干净提交 `b33185bdf64de10ad878bc56c8936ce96ac922dd`。Web 版为 135,836,480 字节，SHA-256 为 `702cdac8c2a3a7cb32babcfca90cac1ff47cc5b02cf9f8175ec9252b6c0a2fba`；Flutter 版为 164,426,560 字节，SHA-256 为 `f6cbc3e9a2081598835707902f58b567ca5b57c5dc6124d4428fa12c0f1712b2`。构建成功日志及各安装包检查结果均与两个 APK 一同保留。

两者均与对应 RC9 的应用元数据及 v2 签名者一致，且通过了 16 KiB APK 与 ELF 对齐、前端资源与 SQLite 检查，以及精确清单和全部 1,008 个入门版 r35 载荷校验。1,729,141 字节的 VOA 第 6 课录音与发布方资源一致，前五个原始 MP3 与 RC9 逐字节一致。私有重试流程从中断的 Gradle 构建和文件监听错误中恢复。构建清理了 11,317,755,904 字节的已分配空间并重新核验了两个 APK。ADB 未发现设备，且构建宿主机无 KVM。安装、升级与应用运行时验证仍待完成。[RC10 安装包检查点](../HANDOFF.md#candidate-015-rc10)

### 稳定候选版 0.1.5-rc.9

位于 `app/.artifacts/candidates/0.1.5-rc.9/android/` 的 Web 与 Flutter ARM64 调试版 APK 对应干净提交 `9141d125f8b614a3e74a6cc5a1a1ac4beb69d290`。Web 版为 124,870,356 字节，SHA-256 为 `fa00fccb3ba3c6d9ff941e13f19842560bd93ace294c5f9bb35ad20df6c632df`；Flutter 版为 153,464,532 字节，SHA-256 为 `2a150a946078e88153df7a284e74919eb88473e912328648794ddf36c7889939`。该目录包含发布校验和、构建溯源信息及各 APK 的验证记录。

两个安装包在 `org.typologue.desktop`、`0.1.5`（版本代码 `1005`）、ARM64、最低 API 30、目标 API 36 及 v2 签名证书方面均与对应 RC8 APK 一致。两者均通过 16 KiB ZIP 与 ELF 对齐、打包前端资源检查、SQLite 快速检查与外键检查，以及全部 779 个真实入门版 r34 载荷校验。相比 RC8，仅有的载荷变更为 729 个重新生成的单声道 PCM WAV 文件及 `lessons.json`；5 个原始 MP3 与其余 19 个 WAV 保持逐字节一致。宿主机无已连接的 ADB 设备且无 KVM。安装、就地升级、WebView 启动与设备运行时验证仍待完成。构建清理了 10,861,002,752 字节的私有临时空间并重新核验了两个保留的 APK。[RC9 安装包检查点](../HANDOFF.md#candidate-015-rc9)

### 稳定候选版 0.1.5-rc.8

位于 `app/.artifacts/candidates/0.1.5-rc.8/android/` 的 Web 与 Flutter ARM64 调试版 APK 对应干净提交 `8f31bfc080bcac0c4bfebac422259a577796b498`。Web 版为 124,894,932 字节，SHA-256 为 `889f39f59bbadebb1ec7f3a1b2ba795bfd948089ac2208458e363a1d679d3fad`；Flutter 版为 153,480,916 字节，SHA-256 为 `773ba599b8aaefaf5d51b8dc24d2450e52f24718c37669ed5b4e8bd42e86ad82`。构建溯源信息与各 APK 检查结果位于同一目录下。

两个安装包在标识 `org.typologue.desktop`、版本 `0.1.5`（代码 `1005`）、ARM64 ABI、最低 API 30、目标 API 36 及 v2 签名证书方面均与实际 RC7 APK 一致。两者均通过 16 KiB ZIP 与 ELF 对齐、打包前端 UI 及全部 779 个入门版 r33 资源的字节校验，以及 SQLite 快速检查与外键检查。ADB 未返回任何设备且该宿主机无 KVM。安装、就地升级与运行时验证仍待完成。构建清理了 10,851,524,608 字节的私有临时空间，随后重新验证了两个保留的 APK。[RC8 安装包检查点](../HANDOFF.md#candidate-015-rc8)

### 稳定候选版 0.1.5-rc.7

位于 `app/.artifacts/candidates/0.1.5-rc.7/android/` 的 Web 与 Flutter ARM64 调试版 APK 对应干净标签提交 `e715f890217af7703b6272d6962259b9ba130be3`。Web 版为 124,858,068 字节，SHA-256 为 `dde6a8991d886148dc66756cd0676dccc086987c347a8d1bdf765662007d3b96`；Flutter 版为 153,448,148 字节，SHA-256 为 `0b672e95541ea9748041f323c4e2d5d389680173a368d1d6131b8cb3825444cc`。本地 `SHA256SUMS`、`build-provenance.txt` 与各 APK 验证日志记录了完整的构建与完整性结果。

两个安装包均声明 `org.typologue.desktop`、版本 `0.1.5`（代码 `1005`）、最低 SDK 30 与目标 SDK 36。两者均通过基于 RC6 签名者（`d1d2bf048c19942a24121fe1d8acc36d882cf4e47a47187357cb59c2e0b5b6c5`）的 v2 签名验证、16 KiB ZIP 与原生库对齐、SQLite 完整性检查，以及全部已构建前端资源与 779 个入门版 r33 资源的字节校验。标准构建不包含可选模型运行时。三个可用的 ADB 服务均返回空设备列表且缺少 `/dev/kvm`。真机安装、安装包更新与运行时验收仍待完成。资格校验清理了 10,851,246,080 字节的私有工作树与构建缓存，并在清理后重新核验了保留的安装包。

### 稳定候选版 0.1.5-rc.6

两个 ARM64 调试版 APK 均来自干净提交 `e56226b2694ff4081ac41d1d8b00bde6d4675263`。包标识 `org.typologue.desktop`、版本 `0.1.5 / 1005`、最低 API 30、目标 API 36 及 v2 签名者均与 RC3 至 RC5 一致。两个 APK 均通过 16 KiB ZIP 布局、全部四个 ELF 加载段对齐、编译资源字节检查、SQLite 快速检查与外键检查，以及全部 779 个入门版 r33 载荷校验。APK 文件及精确溯源信息、签名与各前端日志均位于 `app/.artifacts/candidates/0.1.5-rc.6/android/`。

所有三个被查询的 ADB 服务均未列出已连接设备，且 KVM 不可用。真机安装、就地升级以及交互式 WebView、输入和文件提供程序验收仍待完成。私有构建清理回收了 10,829,443,072 字节的已分配空间。清理后两个交付文件的哈希值均再次通过校验。[候选交接记录](../HANDOFF.md#candidate-015-rc6)

### 稳定候选版 0.1.5-rc.5

两个标准 ARM64 调试版 APK 均来自干净提交 `897e237acaea4db9d30daa6c76c4cd15e9467dd5`。两者均采用应用 ID `org.typologue.desktop`、版本 `0.1.5`、代码 `1005` 及 API 30/36。两者均通过 Android v2 签名、16 KiB ZIP 布局、全部四个 ELF 加载段对齐、字节级前端验证、SQLite 完整性检查以及 779 个内置入门版 r33 载荷的哈希校验。签名者指纹 `d1d2bf048c19942a24121fe1d8acc36d882cf4e47a47187357cb59c2e0b5b6c5` 与 RC3 及 RC4 一致。安装包、校验和与载荷报告位于 `app/.artifacts/candidates/0.1.5-rc.5/android/`。

ADB 宿主未列出任何已连接设备，且构建宿主机无 KVM。就地安装、WebView 启动、设备键盘、文件提供程序与应用生命周期验收仍待完成。安装包采用标准宿主构建；单独支持的模型与神经语音构建需在目标硬件上验证。[候选交接记录](../HANDOFF.md#candidate-015-rc5)

### 稳定候选版 0.1.5-rc.4

两个 Android ARM64 安装包来自干净提交 `fbf2a34a5a0a8a8c3362a1a7f17b2c084ec2b1a0`。两者均通过 v2 签名、16 KiB ZIP 与 ELF 对齐、前端字节验证、r33 SQLite 词典完整性检查及全部 779 个语言包载荷哈希校验。两者的 v2 证书、应用 ID `org.typologue.desktop` 与版本 `0.1.5 / 1005` 均与实际 RC3 APK 文件一致，最低与目标 SDK 仍为 30 与 36。日志、精确载荷清单及 SHA-256 归档检查结果保留在 `app/.artifacts/candidates/0.1.5-rc.4/android/`。

无可用的已连接 Android 设备或 KVM。真机播放、键盘输入、模型功能及覆盖 RC3 安装仍待执行。

### 稳定候选版 0.1.5-rc.3

Web 与 Flutter ARM64 调试版 APK 基于 `c324f18152d0ad6ec5fdf392516693dd5d8bcc57` 构建。两者均报告版本 `0.1.5`、版本代码 `1005`、最低 SDK 30 与目标 SDK 36。载荷检查验证了内嵌第 31 版清单及全部 661 个文件、内嵌构建提交与所选前端字节。

两个 APK 均通过 v2 签名验证及 ZIP 与全部四个 ELF LOAD 段的 16 KiB 对齐检查。两个 APK 共用证书指纹 `d1d2bf048c19942a24121fe1d8acc36d882cf4e47a47187357cb59c2e0b5b6c5`。该证书与 RC1 及 RC2 不同，而 Android 就地更新要求使用相同的签名证书。安装包哈希与详细验证记录保留在 `app/.artifacts/candidates/0.1.5-rc.3/android/`。

ADB 未列出设备且宿主机无 KVM。真机交互验收及可选语音、翻译与模型运行时仍待完成。

### 稳定候选版 0.1.5-rc.2

两个 ARM64 调试版 APK 均基于干净提交 `bec5bf1e115522a1ad94f9ce31316bea281f94f7` 与第 31 版构建。静态检查验证了精确的构建提交、应用 ID、版本 `0.1.5` 与代码 `1005`、最低 API 30、目标 API 36、编译后的前端与共享 EPUB 资源，以及全部 661 个清单载荷。打包的 JNI 库具备未压缩 16 KiB ZIP 对齐与匹配的 ELF 段对齐。两个安装包共用新的 Android Debug v2 签名证书，就地更新需保持证书一致。这些构建包含标准引擎，安装、当前版本 WebView 启动及可选模型工作负载仍属真机验收工作。[候选检查点](../HANDOFF.md#candidate-015-rc2)

## APK 检查

Web ARM64 与 x86-64 调试版 APK 以及 Flutter x86-64 调试版 APK 均通过 Android 签名验证，两个前端也均构建了未签名的 ARM64 发布版 APK。全部五个 APK 均声明 `org.typologue.desktop`、最低 SDK 30 与目标 SDK 36，包含所选 ABI 对应的 JNI 库，且原生库均按 16 KiB 页对齐。入门语言包第 13 版清单及列出的全部 73 个载荷均与准备好的语言包逐字节一致。

在 Linux 上，共享 Rust 库测试套件通过了 87 项测试，另有 11 项可选测试被跳过。桌面端 Tauri 入口通过 `cargo check`，三项构建封装测试也已通过。

## 竖屏运行验证

Android 16 x86-64 模拟器在飞行模式下通过软件 CPU 模拟启动至桌面启动器。在安装 Typologue 与独立 TTS 引擎时，Android 软件包服务失败。重启模拟器并安装已传输的 APK 后，包安装操作仍处于挂起状态，同时 Android 启动器与系统服务报告无响应。已安装系统语音的播放仍需运行时验证。

Android 11 x86-64 软件模拟器在飞行模式下使用自带 Chromium 83 WebView 打开了打包的 Web 应用。首次访问练习库时等待入门语言包与学习数据库就绪，随后无需重载即显示出练习库。在首篇日语课文中输入 `wa` 推进了按键提示并使错误计数保持为零。应用通过课文导入视图导入并显示了一个 DEFLATE 压缩 EPUB 中的章节，该 EPUB 通过调试版 WebView 的文件输入控件提供。[练习库截图](android/web-library-portrait.png) · [输入截图](android/web-typing-portrait.png)

Flutter 构建采用 CanvasKit，需要 WebView 能在应用的内容安全策略下编译其 WebAssembly。Android 启动器会在加载 Flutter 前对此进行检测。在飞行模式下的 Android 11 x86-64 模拟器上，自带 WebView 83.0.4103.120 未通过该检测，Flutter APK 在 420 像素宽视口下显示了各语言对应的更新提示。该 APK 包含入门语言包第 28 版，并通过了 APK 签名与 16 KiB ZIP 对齐检查。启动器回归测试覆盖了成功移交至 Flutter 以及两条回退提示信息。[中文提示](android/flutter-webview-update-zh-CN-portrait.png) · [英文提示](android/flutter-webview-update-en-portrait.png) · [Flutter Web 渲染器要求](https://docs.flutter.dev/platform-integration/web)

使用该 APK 的暂存资源与内容安全策略时，桌面端 Chromium 在探针通过后成功加载了打包的 CanvasKit 运行时。在 Android 11 软件模拟器上，AOSP WebView 128.0.6613.88 测试版提供程序在应用启动时触发了原生 Chromium 断言；独立的系统 WebView Shell 在加载 `about:blank` 时也触发了相同断言。换用 AOSP WebView 119.0.6045.141 后，独立 Shell 与 Typologue 均丢失了沙盒渲染进程，测试提供程序上的软件渲染标志未能恢复 Flutter 视图。Flutter 精读与硬件键盘验收仍需在具备可用新版 WebView 提供程序的 Android 设备上进行。[AOSP WebView 128](https://android.googlesource.com/platform/external/chromium-webview/+/27ac2bdb9a1a4e55dc65bb6cdc752dbfdea3b9f4/128.0.6613.88/) · [AOSP WebView 119](https://android.googlesource.com/platform/external/chromium-webview/+/refs/tags/android-14.0.0_r75/prebuilt/x86_64/)

全新 Android 16 x86-64 默认镜像配置了 4 个虚拟核心、多线程 CPU 模拟与 ANGLE/SwiftShader。在首次 SystemServer 看门狗重启后，模拟器在飞行模式下完成启动并列出了已安装应用。自带 WebView 133.0.6943.137 完成了共享库初始化；系统 WebView Shell 加载该提供程序并打开了 DevTools 套接字，随后在加载 `about:blank` 时以原生 `SIGTRAP` 退出。

带第 28 版入门语言包的已签名 Flutter x86-64 APK 通过 16 KiB 对齐检查，并在 SystemServer 重启后成功安装。Typologue 加载了自带 WebView 并短暂打开了自身的 DevTools 套接字。在 Flutter 视图检查观测到界面渲染前，Android 崩溃缓冲区在应用进程中记录到一次原生 `SIGTRAP`。独立 Shell 的第二次启动也记录到同一信号。Android Flutter 精读与硬件键盘交互仍待在具备正常 WebView 的设备上完成验证。

## 精读键盘

在 Android 11 模拟器上运行的打包 Web 应用中，常规 Android 虚拟按键会使系统键盘保持打开，而模拟器的 QWERTY 输入设备会收起系统键盘并将原始按键传递给获得焦点的编辑器。同一日语直输检查点在常规精读中通过 `wa` 推进，在专注模式中通过 `wag` 推进，错误数均为零。触摸输入操作会重新打开系统键盘。在课文导入表单中以及关闭「设置」中的键盘偏好后，硬件输入均保持键盘开启。选择日语输入法模式时，硬件按键收起了键盘并使编辑器保持聚焦。日语组词输入仍需使用日语系统输入法进行验证。

在打桩 Android 桥接的桌面端 Chromium 中，Flutter 前端在精读编辑器聚焦时启用宿主接管，离开精读后解除接管。在 1320 像素视口下，直接输入与日语输入法模式在专注模式中均保留了输入操作。Flutter ARM64 调试版 APK 通过签名与 16 KiB 对齐验证。iOS 真机与两个 iOS 模拟器目标均通过 Rust 交叉检查。

当读音行采用逻辑末行对齐时，Android 11 WebView 会将纯假名与标点渲染在带注音单词基准线之上；改用 flex 末行对齐后，在 420 像素视口下的常规精读与专注模式中，两者基准线具有相同的实测底边。桌面端 Chromium 在 420 与 1320 像素视口下确认了相同对齐效果。[Android 专注模式截图](android/web-focus-reading-baseline-portrait.png)

在 420 像素竖屏 Web 构建中，触摸可在正文页面内打开和关闭查词浮层。触摸重试按钮会重置当前练习中的部分已输入内容并保留本次计数。退出控件会恢复至常规精读。[Android 专注查词截图](android/web-focus-lookup-portrait.png)

Android 11 Web 应用分别通过「继续学习」与「发现」中保存的作品，触摸恢复了《我是猫》（*I Am a Cat*）第 28–29 句的练习。两个入口均打开常规精读，且 `hatena` 中已填好 `h`，并保持原会话 ID 与相同的已确认选段范围。该调试版 APK 通过签名与 16 KiB 对齐检查。[Android 恢复选段截图](android/web-resumed-portion-portrait.png)

在 420 像素视口下，触摸滑动跨过了《猫事务所》（*The Cat Office*）已加载窗口的两侧边界。原句位置保持在先前位置 3 个 CSS 像素以内，选段状态保持一致，练习记录未发生改变。自带 Chromium 83 WebView 在页脚的范围、长度、预计用时与进度字段之间保持 12 个 CSS 像素间距，在字段与操作按钮之间保持 10 个 CSS 像素间距。Web 调试版 APK 通过签名与 16 KiB 对齐检查。[Android 滚动预览截图](android/web-portion-scroll-portrait.png)

在 420 像素 Android 11 Web 构建中，完成摘要与「课文回顾」准确标出了导入的《我是猫》（*I Am a Cat*）节选里被跳过的 `吾輩`。触摸打开下一段时从第 2 句开始，并显示共 3 句中完整输入 0 句、已学进度 1 句。回顾与预览前后原有的检查点保持一致。该安装包通过签名与 16 KiB 对齐检查。[课文回顾](android/web-portion-coverage-review.png) · [下一段](android/web-portion-coverage-portrait.png)

在 Android 11 模拟器上，重新打开已全部遍历的节选显示出了首个被跳过的句子及其选中操作。触摸选中后点击「返回」保留了现有练习会话；触摸确认同一单句草稿后以新会话打开精读，并将原本含跳过记录的尝试归档。Web APK 通过签名与 16 KiB 对齐检查。[完成预览](android/web-portion-revisit-preview.png) · [选中草稿](android/web-portion-revisit-selected.png)

## 错词练习

Android 11 模拟器上的打包 Web 应用在第二次无错尝试中完成了新导入的日语课文。完成回顾为早前的错词打开了限定范围的专项练习。点击来源打开了原句及邻近句子。触摸返回后保留了已输入的答案与提示，且保存的完成检查点与专项练习前一致。[Android 竖屏来源预览](android/web-mistake-source-portrait.png)

## 公开文章与资讯刷新

在 420 像素宽的 Android 11 视口下，打包 Web 应用通过触摸打开了 Irodori 问候语课文概览。概览顶部与现有原文均正常可见。返回后回到「发现」页面且练习会话列表保持不变。在概览中点击开始激活了置顶课程。该 APK 通过签名与 16 KiB 对齐验证。[Android 竖屏概览](android/web-overview-entry-portrait.png)

在横屏 Android 11 WebView 中，打包 Web 应用打开了本地《我是猫》（*I Am a Cat*）预览并播放了其精确存储的摘要 WAV 音频。媒体时钟正常推进，选择 Irodori 预览后暂停了原音频，练习会话列表保持不变。[Android 横屏预览](android/web-discover-summary-landscape.png)

在 840 像素宽横屏视口与 420 像素宽竖屏视口下，「发现」中同一行内相邻的元数据项之间保持 12 像素间距。横屏检查涵盖文章预览与结果列表。

在 Android 11 Web 构建的 420 像素宽视口下，「发现」提供了资讯刷新与网址导入表单。原生传输层刷新了 Hankyoreh 与 Yonhap 并缓存了 110 条记录。应用分别通过直接网址、从 `hani.co.kr` 重定向至 `www.hani.co.kr` 的网址以及打开资讯条目三种方式导入了同一篇 Hankyoreh 文章。导入后均保存了相同的可读正文，并保留了对应的来源网址与资讯归属。[网址导入表单](android/web-import-url-portrait.png)

在飞行模式下，三篇已保存文章均能重新打开，刷新失败时也会返回这 110 条缓存预览。引擎拒绝了回环地址，Android TLS 拒绝了主机名不匹配及证书不受信任的服务器。Rust 回归测试覆盖了原始 HTTP 响应体格式以及共享的公网地址与重定向规则。两个 Android x86-64 调试版 APK 均通过签名与 16 KiB 对齐检查。交互测试使用了打包更小测试语言包并剥离调试符号的 Web APK。

## 原生备份导出

包含 Android 文档选择器的 x86-64 Web 与 Flutter 调试版 APK 均通过了 APK 签名与对齐检查。Android 11 Web 应用从竖屏设置界面打开了「备份与恢复」。取消 CSV 选择器后未创建文件，而 ZIP 选择器保存到「下载」目录并报告成功；两者均将焦点返回至原导出按钮。导出的归档文件与 SQLite 校验和均一致。[备份与恢复截图](android/web-backup-portrait.png)

恢复控件打开了 Android 的 `ACTION_OPEN_DOCUMENT` ZIP 选择器。在 Android 11 软件模拟器上通过 DocumentsUI 键盘导航选择了测试文件。取消选择器后焦点返回至「恢复备份」。选择损坏的 ZIP 后显示了校验错误并保留了本地存储。[系统选择器截图](android/web-picker-portrait.png) · [校验错误截图](android/web-restore-invalid-portrait.png)

选择同一应用生成的有效导出包后，确认界面显示了所选文件名。取消恢复保留了当前的英文界面及导出后新增的本地文章；再次选择该归档并确认后，界面恢复为中文并用快照替换了本地存储。源归档文件的校验和保持完好，应用也清空了两个私有暂存目录。此前直接调用 Android 保存命令也写出并验证了一份 CSV 报告。[恢复确认截图](android/web-restore-portrait.png) · [恢复后状态截图](android/web-restored-portrait.png)

在 Linux 上，八项备份集成测试均已通过。归档测试覆盖了预览、取消、格式错误输入、替换以及私有暂存文件的清理。共享 Rust 库测试套件通过了 87 项测试，另有 11 项可选测试被跳过。

## 语言包导入

Android 11 Web 应用在飞行模式下从「资源」页面打开了系统选择器。取消后返回「资源」页面，损坏的 `.typopack` 显示了校验错误。有效的韩语交换包预览显示了 20,480 字节的源文件、预计安装范围与峰值占用空间。应用编译了 15 条词典记录并测得 31,910 字节的已安装大小。卸载后源归档文件仍与原始 SHA-256 一致，预览后私有副本已不存在。[系统选择器](android/web-pack-picker-portrait.png) · [导入预览](android/web-pack-preview-portrait.png) · [导入结果](android/web-pack-result-portrait.png)

激活操作在同一进程内重载了应用。在已安装语言包中查词返回了韩国语基础辞典条目 `krdict-entry:40295:1`（对应 `도서관`）。切换回内置语言包恢复了原先的日语检查点，并允许移除未启用的韩语包。[移除确认](android/web-pack-remove-portrait.png)

Web 与 Flutter x86-64 调试版 APK 均通过签名与对齐检查。两个编译后的前端在 Linux 上也都能单独打开已安装的韩语包，且无需手动切换语言即可显示并完成其对话的全部四行内容。Android 上的交互式 Flutter 验收需要支持其渲染器的 WebView。

### 原文件删除

Web 应用在飞行模式下使用 Android 11 模拟器上的原生选择器，分别选取了 20,480 字节韩语交换归档文件的独立副本。默认安装以及勾选删除后取消预览两种情况均保留了源文件校验和。选择永久删除时，在文档提供程序移除原文件前，31,910 字节的安装已先提交；重放导入操作返回了相同的 `deleted` 回执，持久化回执中仅包含结果而不含文档 URI。在另一次导入中，预览后编辑原文件保留了编辑后的文件，并为已安装的私有副本返回 `retained`。[文档提供程序 API](https://developer.android.com/reference/android/provider/DocumentsContract#deleteDocument(android.content.ContentResolver,android.net.Uri))

在当前 Web 构建的 420 像素宽视口下重复验证了这两种勾选结果。模拟器安装包采用了较小的内置测试资源并剥离了调试符号。删除结果与「下载」目录中文件已不存在相符，保留结果与编辑后文件的校验和相符。[预览审核](android/web-pack-cleanup-review-portrait.png) · [原文件已保留](android/web-pack-cleanup-retained-portrait.png) · [原文件已删除](android/web-pack-cleanup-deleted-portrait.png)

两个 Android x86-64 APK 均通过签名与 16 KiB 对齐检查。iOS 模拟器目标对共享导入代码进行了交叉检查。Android 运行时验证使用了 Web 前端。

## 专用句子翻译

Android NDK 为 x86-64 与 ARM64 构建了纯 CPU 版 CTranslate2 4.9.2 与 SentencePiece 0.2.3 运行时。纯 C 共享库链接验证了包含 C++ 运行时在内的两个静态归档。Web x86-64 与 Flutter ARM64 调试版 APK 均通过签名与 16 KiB 对齐检查，且两者均包含已验证的入门语言包及所请求 ABI 对应的已链接运行时。

Android 11 x86-64 模拟器使用真实的 INT8 OPUS-MT 权重将一句简短的日语问候语翻译为英文。原生桥接探针还测试了模型缺失、无效 UTF-8、超长输入、截止时间过期与输出容量不足等情况。桥接每次至多加载一个模型，并在每次请求后释放。其在解码期间与模型加载完成后检查应用的 20 秒截止时间；同步运行时阶段可能会在检查前超出该截止时间。在软件 CPU 模拟下，较长的日语句子发生超时。真机性能仍待验证。

Web 应用在飞行模式下于 420 像素宽视口中打开了原生文档选择器。校验本地归档后，预览显示了日译英方向、源文件名与 83.3 MB 大小。原文件删除开关初始处于未勾选状态。提交后的发布版测得 83,297,282 字节，保留了原归档文件并在重放时返回相同回执。[翻译模型预览](android/web-translation-import-portrait.png) · [已安装发布版](android/web-translation-installed-portrait.png)

激活操作保持同一应用进程并加载了所选模型。常规精读将导入的问候语翻译为 `Hi.`，并将其标注为独立翻译模型译文。对应的 SQLite 行持久化了结果，第二次请求直接返回缓存值。「资源」界面显示了已安装的翻译方向并保护正在运行的发布版。停用模型并应用更改后，应用释放了该安装以允许卸载，并保留了源归档文件。[精读翻译](android/web-translation-study-portrait.png) · [模型详情](android/web-translation-details-portrait.png)

Linux 回归测试验证了分离式 Android 风格模型暂存、更新方向不匹配、格式错误归档及回执重放，同时验证了已加载翻译发布版的租约保护。共享 Rust 库与备份套件通过了 102 项测试，另有 11 项可选测试被跳过。iOS 模拟器目标交叉检查了共享资源导入与激活代码。

使用更新后的桥接进行的 Android 11 x86-64 探针通过 `>>cmn_Hans<<` 将 `Please close the door.` 翻译为 `请关上门`；对于词表中缺失的词元则返回错误与零字节。同一探针将未加标签的日语问候语翻译为 `Hi.`。ARM64 与 x86-64 翻译归档均通过各自的原生链接检查。[带标签模型格式](../design/architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats)

## 托管神经语音

NDK 为 ARM64 与 x86-64 构建了基于 ONNX Runtime 1.17.1 的 CPU 版 Sherpa-ONNX v1.12.20 桥接。组合语音与翻译共享库探针解析了两种 ABI 下的两个运行时并满足 16 KiB 加载段对齐。带两个运行时归档的 Web x86-64 调试版 APK 已完成构建。移动端运行时配置（`typologue-app: README.md#mobile-offline-neural-speech`）

早期 APK 曾因 ONNX Runtime 抛出取消异常而中止。如今 Android 归档在重命名与翻译运行时共享的第三方符号的同时，保留了原始编译目标文件及其栈展开表。组合库包含单一 C++ 异常运行时及两个桥接入口点的展开记录。x86-64 Android 探针对格式错误的图与已过期的截止时间均返回错误，并在两种情况下均正常退出。

分离式语音导入回归测试检查了语音族与语言匹配、源文件句柄所有权以及已验证语音的发布流程。Linux Rust 库与备份套件通过了 103 项测试，另有 11 项可选测试被跳过。共享原生桥接在保持进程存活的同时，使用真实英文 VCTK 模型独立生成了 22.05 kHz 单声道 PCM，并拒绝了格式错误的分词器。

Web 应用在飞行模式下打开了 Android 11 文档选择器。选择英文 VCTK 归档后显示了正确的语言、文件名与 76.6 MB 的导入估算大小。永久删除选项初始处于未勾选状态。模拟器使用了剥离调试符号的 Web APK。[语音导入预览](android/web-neural-voice-import-portrait.png) · [导入进度](android/web-neural-voice-progress-portrait.png)

最初的 15 秒预算在该软件模拟 CPU 上超时，应用现已为包含模型加载在内的移动端语音合成留出 60 秒。使用修复后的 Android 桥接进行的另一次运行在同一英文模型上达到了 120 秒探针截止时间，并在模拟器保持运行的情况下返回超时与零音频输出。语音成功安装、就地激活、播放与更新仍待在 Android 真机硬件上验证。

### 韩语 eSpeak 前端

面向 ARM64 与 x86-64 的可选韩语构建均通过原生链接与 16 KiB 段检查。带第 31 版入门语言包的 x86-64 Web APK 通过了签名与 ZIP 对齐验证。其 WebView 资源包含来自固定版本 eSpeak NG 与 Piper 音素化器源码的许可证。完整移动端构建还验证了 Android 神经语音提供程序中已具备共享 PCM 变体检查。移动端构建（`typologue-app: README.md#korean-voices-in-mobile-builds`）

已签名 Web 构建在飞行模式下打开了 Android 11 系统「文件」选择器。选择 `korean-voice.typovoice.tar` 后显示了 Mimic 3 KSS Korean、其 63,713,280 字节归档大小及 63,697,973 字节安装估算。预览报告了已配置运行程序且保持永久删除开关关闭。界面上同时可见一条通用应用级错误横幅；选择器仍成功返回了该预览。此次运行止步于导入预览。[韩语语音导入预览](android/web-korean-neural-voice-import-portrait.png)

在离线 Android 11 x86-64 模拟器上，原生音素化器探针将 Mimic 3 问候语转换为 IPA，拒绝了缺失、空置及损坏的音素化器目录树，并在同一进程中重新加载有效目录树后复现了完全一致的原始 IPA。完整模型合成探针在软件 CPU 上达到了 210 秒测试截止时间并返回零音频。同一移动端桥接在原生 Linux 上以 22.05 kHz 合成了真实的韩语 Mimic 3 与英文 VCTK 音频，且通过了重复加载与恢复测试。Typologue 内的韩语语音播放仍需真机运行验证。韩语语音归档（`typologue-app: README.md#korean-mimic-3`）

## 本地语言模型

NDK 为 ARM64 与 x86-64 构建了可链接的 llama.cpp 归档。包含 llama.cpp、CTranslate2 与 Sherpa-ONNX 的组合共享库在单一 C++ 异常运行时与 16 KiB 加载段对齐下解析了全部三个原生接口。包含全部三个运行时的 x86-64 Web 调试版 APK 与 ARM64 Flutter 调试版 APK 均通过签名与对齐检查。构建与模型导入（`typologue-app: README.md#mobile-offline-language-models`）

Android 11 x86-64 模拟器在飞行模式下加载了已发布的 Qwen2.5 0.5B Q4_K_M 权重。解码期间取消操作在 0.73 秒内返回中断且零输出。随后在同一模型句柄上执行的算术提示词返回了预期的 `4`，该探针在软件 CPU 模拟下耗时 213 秒。真机延迟与内存验收仍待完成。

Web 应用在飞行模式下于 420 像素宽视口中打开了原生「文件」选择器。真实的 Qwen2.5 0.5B 归档进入预览界面，显示 491.4 MB 源文件大小与实测安装估算。原文件删除选项初始处于未勾选状态。为在软件模拟下验证大型归档，测试 APK 剥离了调试符号并使用了优化后的 SHA-256 代码。[模型导入预览](android/web-language-model-import-portrait.png)

安装流程发布了 491,411,805 字节，保留了原归档文件并在重放时返回相同回执。**重启并使用模型**在同一进程内激活了该发布版。存储管理报告了正在运行的发布版、实测权重与校验支持文件以及处于激活状态的卸载锁定。在未缓存的翻译请求进行期间按 Home 键再重新打开应用，该请求仍保持可完成状态。进程重启后所选发布版依然保持激活。[已安装模型](android/web-language-model-installed-portrait.png) · [重启后的模型详情](android/web-language-model-details-portrait.png)

在软件模拟器上，恢复后的句子翻译与新的课文概览均达到了 60 秒推理上限，两者均返回失败状态且未生成文本，同时应用保持打开。原生探针使用更长的截止时间单独验证了真实生成过程。

Rust 回归测试覆盖了后台延迟与重试，并验证了在提供程序暂停期间缓存概览仍可用。Linux 冒烟探针使用真实模型调用了相同的 Rust 提供程序与原生桥接，验证了模型复用、空闲释放、注入压力事件时取消以及切回前台后成功生成。资源测试覆盖了校验和验证、暂存、租约保护以及对包含可执行程序的语言模型归档的拒绝拦截。[调度与生命周期](../design/subsystems/local-analysis.md#4-scheduling-and-lifecycle)
