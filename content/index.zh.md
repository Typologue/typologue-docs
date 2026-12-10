# Typologue 文档

Typologue 是一款面向各类语言的本地优先打字阅读学习软件（开发阶段率先以英语、日语和韩语开展实验并提供了配套语言包）。你随时可以通过页面右上角的语言切换器在简体中文与 English 之间切换。

Typologue 全部仓库均开源托管于 [github.com/Typologue](https://github.com/Typologue)：[typologue-app](https://github.com/Typologue/typologue-app)（软件本体与各平台安装包）、[typologue-resources](https://github.com/Typologue/typologue-resources)（离线语言包、翻译模型与语音包）以及 [typologue-docs](https://github.com/Typologue/typologue-docs)（双语文档）。如果想马上安装体验，请直接阅读 [下载与安装](guide/00_Download_and_Install.md)。

## 文档导航

- [使用说明](guide/README.md)：配有 47 张真实界面截图的上手指南，串联软件与语言包安装、日常打字精读、日语宽容罗马音、专注模式、长篇名著分段阅读、错词与个人笔记回顾、导入自定义读物与离线模型、连接可选第三方大模型以及备份恢复。
- [产品设计](design/README.md)：阐述 Typologue 的设计思考——沉静无竞速的阅读理念、与同类工具的定位差异、各界面交互流程、离线与远端模型协作机制、跨平台架构、数据与本地存储结构、产品路线图以及 72 组竖屏与宽屏线框图。
- [技术实现](implementation/README.md)：面向开发者的工程解析，涵盖 Rust 核心引擎、不可变文章版本存储、假名图罗马音匹配、本地与远端模型管线、Web 与 Flutter 双前端中日韩排版算法及关键技术取舍。
- [测试与验证](DEVELOPMENT_PROGRESS.md)：五大平台当前功能与真机验证进展、[本地小模型评测](verification/local-llm-harness-and-web-agent-eval.md)、[词典查询性能测试](verification/phase2-dictionary-linux.md)及历史测试记录归档。
- [变更日志](CHANGELOG.md)：版本里程碑、语言包演进记录与已退役的早期设计。
