# iOS 构建验证

iOS 与 iPadOS 构建采用与其他原生宿主相同的已暂存 Web 或 Flutter 界面及入门语言包。Tauri 的 Xcode 配置链接了 `AVFAudio`、`GameController`、`Network`、`Security` 和 `UniformTypeIdentifiers`，设置了 iPhone 与 iPad 的屏幕方向，并包含 `assets/` 应用包资源目录。iOS 构建说明（`typologue-app: README.md#ios-and-ipados`）

## 交叉编译检查

在 Linux 上，Rust 1.100.1 与 Clang 22 使用 iPhoneOS 16.5 SDK 头文件构建了 ARM64 iOS 静态库，归档文件中包含已编译的 Objective-C 语音桥接层。一个小型 arm64 Mach-O 链接探针从该归档中拉取了该桥接层，并解析了其对 `AVFAudio`、`Foundation` 和 `UIKit` 的依赖。ARM64 模拟器 Rust 目标已单独通过 `cargo check`。[用于交叉检查的 SDK](https://github.com/theos/sdks/releases/tag/master-146e41f)

两套前端暂存命令均生成了所选界面及相同的入门清单。生成的 18 个 Typologue 图标文件与所锁定 Tauri iOS 资源目录中的文件名完全匹配。在 Linux 上，全部 9 项平台单元测试、桌面端 Tauri 检查及 3 项构建包装器测试均已通过。

原生 ZIP 与 CSV 导出、“文件”应用打开 ZIP 以及 `.typopack` 导入绑定已通过 ARM64 真机归档构建及 ARM64 模拟器检查。Objective-C 文档选择器在将警告视为错误的模式下编译通过。一个 ARM64 Mach-O 链接探针从真机归档中拉取了两个选择器入口点，并针对 iPhoneOS SDK 解析了 UIKit 和 UniformTypeIdentifiers 依赖。应用包 plist 中已声明 `.typopack` 扩展名。

可选的移至废纸篓功能已通过 ARM64 真机静态库构建及 ARM64 模拟器检查。更新后的文档选择器与废纸篓桥接层在将警告视为错误的模式下针对两个目标均编译通过。一个 ARM64 Mach-O 链接探针针对 Foundation、UIKit 和 UniformTypeIdentifiers 解析了选择器、作用域释放及废纸篓入口点。Linux 测试覆盖了共享独立副本、拒绝被替换的符号链接、已取消及失败的导入、回执重放以及备份导入与导出。

## 公开文章与订阅刷新

HTTPS 桥接层已通过 ARM64 真机静态库构建及 ARM64 模拟器检查。Clang 在将警告视为错误的模式下为两个目标完成编译，且静态分析未报告任何诊断问题。一个 ARM64 Mach-O 探针从完整真机归档中链接了该桥接层，并通过归档中的框架链接选项加载了 Network、Security 和 Foundation。Linux 回归测试覆盖了 HTTP 响应分帧、重定向校验以及拒绝嵌入在知名 NAT64 前缀中的私有 IPv4 目标地址。Android 11 Web 构建通过共享的移动端传输接口刷新了两个公开订阅源并导入了一篇重定向文章。[Apple TLS 服务器名称](https://developer.apple.com/documentation/security/sec_protocol_options_set_tls_server_name%28_%3A_%3A%29) · [Apple 信任评估](https://developer.apple.com/documentation/security/trust)

iPhone 与 iPad 运行时验收尚待完成。需测试 URL 导入、公开重定向、RSS 与 Atom 刷新、打开订阅条目以及在飞行模式下重新打开已保存文本，检查主机名与证书拒绝行为，并在纯 IPv6 网络环境下重复公开抓取测试。

## 专用句子翻译

ARM64 iOS 15 真机版已将引擎与链接的 CTranslate2 及 SentencePiece 运行时一并编译。一个 Mach-O 探针从 Rust 归档中链接了翻译与“文件”选择器入口点，已链接的桥接层通过 Mach-O 链接器选项提供了其 libc++ 与 Core Foundation 依赖。另一个独立探针链接了 Tauri 入口点，并放行了由 Xcode 提供的 8 个 Swift 符号。ARM64 与 Intel 模拟器 Rust 构建均包含带 iOS 15 模拟器部署元数据的翻译及选择器目标文件。两种模拟器架构下原生运行时的 C ABI 链接探针使用了从导出 SDK 符号表及重导出表重建的 TAPI 存根。完整的模拟器应用仍需通过 Xcode 构建。[真机 SDK 导出表](https://github.com/theos/sdks/releases/tag/master-146e41f) · [模拟器 SDK 导出表](https://github.com/MagicFoundation/PlatformSDKs/tree/341c3c0a23fad40765fd902eb37ebf68b085d44b/iPhoneSimulator16.4.sdk)

“文件”选择器通过扩展名解析 TAR 以兼容 iOS 15。共享导入器回归测试验证了归档损坏、翻译方向限制、私有暂存及回执重放。Linux 核心与备份测试套件通过了 102 项测试，另有 11 项可选启用的用例被跳过。Android x86-64 Web APK 已基于共享的移动端构建变更重新构建，并通过了签名与对齐检查。[Apple TAR 类型支持说明](https://developer.apple.com/documentation/uniformtypeidentifiers/uttypetararchive)

仍需在 iPhone 或 iPad 上对“文件”选择、废纸篓、就地启用及实际 OPUS-MT 输出进行运行时测试。需使用构建说明中所述的同一托管归档包，并在飞行模式下测试预览、常规精读、缓存复用及未启用版本的移除。构建说明（`typologue-app: README.md#ios-and-ipados`）

支持由模型定义源标签的移动端桥接层已针对 ARM64 iOS 及两种模拟器架构编译通过。ARM64 iOS 真机探针将更新后的翻译归档与语音运行时一并链接。两项模拟器链接检查则因不完整模拟器 SDK 中缺少系统导出表而受阻。[带标签的模型格式](../design/architecture/storage-and-backup.md#31-published-pack-and-local-installation-formats)

## 托管神经语音

经过修补的 Sherpa-ONNX v1.12.20 桥接层与 ONNX Runtime 1.17.1 已针对 ARM64 真机及两种模拟器架构编译通过。一个严格的 iOS 15 ARM64 Mach-O 探针将语音与翻译归档链接在一起，包括各自独立的原生依赖符号。ARM64 Rust 外壳探针链接了这两个提供程序及“文件”选择器，同时放行了由 Xcode 提供的 8 个 Swift 符号。两个模拟器 Rust 目标均编译通过，模拟器链接则需要完整的 Xcode SDK。移动端运行时配置（`typologue-app: README.md#mobile-offline-neural-speech`）

在 Linux 上，同一桥接层利用英语 VCTK 模型合成了 22.05 kHz PCM 音频，并针对损坏的分词器、无效计算图、输出容量不足及超时等情况正确返回了错误。iPhone 与 iPad 上针对“文件”选择、精确版本的试听预览与学习播放、就地更新与停用以及移除未启用版本的验收尚待完成。

所锁定 Sherpa-ONNX 运行时的可选 eSpeak 构建已使用 iPhoneOS 16.5 SDK 针对 arm64 iOS 15 完成交叉构建。独立与组合 Mach-O 探针均已链接词典与 eSpeak 入口点，组合探针中还包含了 CTranslate2 运行时。arm64 Rust 外壳也在选用可选 eSpeak 归档的配置下完成了交叉检查。iPhone 与 iPad 上的“文件”导入及韩语朗读播放仍需真机验证。移动端韩语语音（`typologue-app: README.md#korean-voices-in-mobile-builds`）

## 本地语言模型

已链接的 llama.cpp 运行时以 iOS 15 为部署目标，针对 ARM64 真机及 ARM64 与 Intel 模拟器均完成构建。独立原生链接解析了 GGUF 桥接层与 libC++。ARM64 真机 Rust 应用归档已集成了 llama.cpp、CTranslate2 和 Sherpa-ONNX 完成构建。一个组合原生探针将全部三个运行时与 UIKit 生命周期桥接层链接在一起，并解析了前台、后台及内存警告通知。两个模拟器 Rust 归档也已集成全部三个运行时完成构建，且原生 llama.cpp 与 CTranslate2 在两种模拟器架构上均已成功联合链接。

Linux 交叉工具链缺少用于完整真机应用链接的 Tauri Swift 目标文件，以及组合模拟器链接所需的若干框架导出符号。iPhone 与 iPad 真机上的推理运行、生命周期事件派发与内存占用情况仍有待验证。构建与模型导入（`typologue-app: README.md#mobile-offline-language-models`）

## 学习键盘

硬件键盘查询功能已在 ARM64 iOS 静态库中构建并通过 ARM64 模拟器 Rust 检查。一个 Mach-O 探针从真机归档中解析了原生查询接口，并通过其框架链接选项加载了 Game Controller。共享前端测试覆盖了虚拟按键过滤、焦点保留、输入法（IME）上屏顺序以及触摸重新打开键盘和页面导航后的延迟响应处理。[Game Controller 键盘 API](https://developer.apple.com/documentation/gamecontroller/gckeyboard)

Chromium 检查在模拟 iOS 宿主响应下运行了已编译的 Web 与 Flutter 前端。在竖屏常规精读与专注模式下，由浏览器驱动的按键推进了已保存的练习检查点，编辑器在应用键盘提示的状态下保持了焦点，且“开始输入”恢复了原有的输入方式。

iPhone 与 iPad 验收尚待完成。需在常规精读与专注模式下，通过“开始输入”打开软键盘，使用已连接的外接物理键盘输入，随后再通过触摸重新打开软键盘；检查直接输入模式下的首次按键与后续输入进度，并验证正在进行的日语组字能否在键盘被抑制前顺利上屏；在关闭该偏好设置、未连接物理键盘以及学习页面以外的文本输入框中重复上述测试。

## Xcode 与真机验收

创建并打开完整的 iOS 应用需要 macOS 与 Xcode。真机检查涵盖干净离线启动、加载内置入门语言包、竖屏键盘输入，以及播放内置录音与已安装的系统语音，同时也涵盖在后台停止语音合成后的前台恢复以及 iPhone 与 iPad 两种布局。

iPhone 与 iPad 上的选择器验收涵盖 ZIP 与 CSV 保存、“文件”选择与取消、拒绝格式错误的文件，以及确认替换备份后检查点与偏好设置的恢复。语言包验收还涵盖交换包导入、启用、回退至内置版本及移除未启用版本。上述交互式检查均尚待完成，交叉编译检查是在不含 Xcode 或 iOS 模拟器运行时的 Linux 环境下执行的。

针对原始文件清理，需在开关开启与关闭两种状态下分别使用“文件”应用中符合条件的 `.typopack` 文件进行测试。检查成功移动后的原文件是否可在“文件”应用中恢复，且已安装的语言包能够正常打开。在取消导入、归档损坏、原文件已被替换以及文件提供程序拒绝访问废纸篓的情况下重复测试，检查原文件或其替换文件是否仍保留在“文件”应用中，并核对安装成功时报告的处理结果。上述文件提供程序检查在 iPhone 与 iPad 上均尚待完成。
