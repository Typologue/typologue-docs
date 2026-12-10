# 存储管理（宽屏）

查看本地数据总量，并打开单项资源或文章缓存的详细信息。

[SVG](../../widescreen/08b_storage_manager_wide.svg) · [另一布局说明](../mobile/08b_storage_manager.md) · [界面图库](../../preview.html#storage)

## 进入与返回

- 从[离线资源](03_resource_manager_wide.md)通过 `存储管理 / 查看存储明细` 进入。
- 从[设置（日语）](04_settings_wide.md)通过 `存储管理` 进入。
- 从[设置（英语）](04c_settings_english_wide.md)通过 `存储管理` 进入。
- 从[设置（韩语）](04r_settings_korean_wide.md)通过 `存储管理` 进入。
- 从[其他本地数据](08c_storage_other_wide.md)通过 `返回` 进入。
- 从[文章缓存](08_analysis_cache_wide.md)通过 `返回` 进入。

当下方操作返回调用方时，回到来源页面，保留其选中状态与滚动位置，并将键盘焦点返回到打开该详情的控件。若刷新后该条目已被移除，则显示其不可用状态并保持“返回”可用。

| 控件或事件 | 去向与行为 |
| --- | --- |
| 查看日语资料包 | [管理语言资料包](03b_language_pack_wide.md) |
| 查看课文解读模型 | [管理本地语言模型](03c_language_model_wide.md) |
| 查看日语译中文模型 | [管理翻译模型](03d_translation_model_wide.md) |
| 查看日语朗读语音 | [管理朗读语音包](03e_voice_pack_wide.md) |
| 查看系统朗读语音 | 当宿主设备具备可播放语音时，跳转至[系统朗读语音](03k_system_speech_wide.md)。 |
| 管理文章缓存 | [文章缓存](08_analysis_cache_wide.md) |
| 查看文章缓存行 | [管理单篇缓存](08d_cache_article_wide.md) |
| 查看其他本地数据 | [其他本地数据](08c_storage_other_wide.md) |
| 返回 | [来源页面](../../README.md#shared-navigation-and-overlays)。返回离线资源目录或设置入口页面。 |

## 布局与已采纳约束

在同一概览下将资源项与文章缓存分列显示。

为每一项使用一致的十进制单位标明大小。使用按比例分段进度条，并在图例中展示名称与容量。确保小占比分类清晰可读，且共享字节只计入一次。

[存储管理](../../../product/vision-and-prd.md#331-storage-management) · [存储空间统计](../../../architecture/storage-and-backup.md#7-storage-inventory-and-size-accounting)
