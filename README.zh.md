[English](README.md) | 简体中文

# Typologue 文档

Typologue 是一款本地优先的多语种打字与阅读学习软件，面向各类语言的学习者，通过模块化离线语言包承载不同语种的词典、注音与输入规则（开发阶段先以英语、日语和韩语完成了实验验证与语言包构建）。你可以通过逐句键入原版文学作品、日常情景对话或自选文章来放慢阅读节奏，在同一页面内随时对照读音、查词、理解语法、聆听发音并记录个人笔记。

本仓库全部文档均提供完整的英文与简体中文两个版本。

## 文档章节

- [使用说明](content/guide/README.zh.md)：下载与安装软件本体及 `.typopack` 语言包、日常打字精读、日语宽容罗马音、专注模式、长文分段阅读、错词与个人笔记回顾、导入电子书或网页、配置可选远端大模型，以及本地数据备份与恢复。
- [产品设计](content/design/README.zh.md)：产品理念与名字由来、同类工具对比、学习流程与界面设计、离线与远端模型辅助方案、核心数据与本地存储结构、产品路线图以及竖屏与宽屏界面线框图。
- [技术实现](content/implementation/README.zh.md)：Rust 核心引擎、SQLite 存储、日语假名图罗马音匹配算法、离线与远端模型管线、Web 与 Flutter 双前端中日韩排版以及五平台构建细节。
- [测试与验证](content/DEVELOPMENT_PROGRESS.zh.md)：五大平台功能覆盖与真机测试进展、本地小模型与词典查询基准测试，以及历史实测归档。
- [变更日志](content/CHANGELOG.zh.md)：版本发布里程碑、语言包演进与已退役的早期设计。

## 在线阅读与项目仓库

访问 [在线文档站点](https://typologue.github.io/typologue-docs/) 时，点击页面右上角语言切换器即可在任意页面切换 English 与 简体中文。

- GitHub 组织主页：[github.com/Typologue](https://github.com/Typologue)
- 软件本体与安装包：[Typologue/typologue-app](https://github.com/Typologue/typologue-app)（[Releases 下载](https://github.com/Typologue/typologue-app/releases)）
- 语言包与离线模型：[Typologue/typologue-resources](https://github.com/Typologue/typologue-resources)（[Releases 下载](https://github.com/Typologue/typologue-resources/releases)）
