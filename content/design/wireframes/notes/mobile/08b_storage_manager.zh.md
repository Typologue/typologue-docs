# 存储管理（竖屏）

查看本地数据总量，并打开单个离线资源或文章缓存的详细信息。

[SVG](../../mobile/08b_storage_manager.svg) · [另一布局说明](../widescreen/08b_storage_manager_wide.md) · [线稿图库](../../preview.html#storage)

## 进入与返回

- 从[离线资源](03_resource_manager.md)通过 `存储管理 / 查看存储明细` 进入。
- 从[设置（日语）](04_settings.md)通过 `存储管理` 进入。
- 从[设置（英语）](04c_settings_english.md)通过 `存储管理` 进入。
- 从[设置（韩语）](04r_settings_korean.md)通过 `存储管理` 进入。
- 从[其他本地数据](08c_storage_other.md)通过 `返回` 返回。
- 从[文章缓存](08_analysis_cache.md)通过 `返回` 返回。

当下方操作返回调用方时，按原来源视图执行返回或取消，保留其当前选中项与滚动位置，并将键盘焦点归还到打开详情的控件。若刷新后该条目已被移除，显示不可用状态并保持“返回”可用。

| 控件或事件 | 目标页面与行为 |
| --- | --- |
| 查看日语资料包 | [管理语言资料包](03b_language_pack.md) |
| 查看课文解读模型 | [管理本地语言模型](03c_language_model.md) |
| 查看日语译中文模型 | [管理翻译模型](03d_translation_model.md) |
| 查看日语朗读语音 | [管理朗读语音包](03e_voice_pack.md) |
| 查看系统朗读语音 | 若宿主设备存在可播放语音，打开[系统朗读语音](03k_system_speech.md)。 |
| 管理文章缓存 | [文章缓存](08_analysis_cache.md) |
| 查看文章缓存行 | [管理单篇缓存](08d_cache_article.md) |
| 查看其他本地数据 | [其他本地数据](08c_storage_other.md) |
| 返回 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回进入时的资源目录或设置页面。 |

## 布局与已采纳约束

纵向堆叠总览、图例、已安装资源列表与文章缓存列表。

为每一项使用统一的十进制单位展示大小。采用按比例分段进度条，并在图例中标明类别名称与占用大小。确保小占比类别清晰可读，且共享字节只统计一次。

[存储管理](../../../product/vision-and-prd.md#331-storage-management) · [存储计量](../../../architecture/storage-and-backup.md#7-storage-inventory-and-size-accounting)
