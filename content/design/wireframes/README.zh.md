# 界面线框图

Typologue 的每一个页面、弹窗、选择器与核心加载状态都配有成对的手机竖屏线框图（$360 \times 740$，`wireframes/mobile/`）与 `3:2` 宽屏线框图（$1200 \times 800$，`wireframes/widescreen/`），并附有单独的页面交互说明，记录各页面的进入与返回路径及排版要点。

点击打开 [双布局对照画廊](preview.html) 可并排浏览各页面的竖屏与宽屏矢量图；整体功能串联可参阅 [学习流程与界面设计](../study-and-interface.md)。

## 主导航与弹窗返回规则

五个主导航入口在手机竖屏下排列为底部标签栏，在宽屏下排列为左侧导航栏。切换导航栏不会丢失当前阅读进度；从任意弹窗、选择器或浮层点击“取消”、“返回”或按 `Esc` 关闭时，键盘焦点、列表滚动位置及未提交草稿都会回到原入口位置。专注模式保留其独立的退出按钮。

| 主导航项 | 页面说明 |
| --- | --- |
| 练习 | [竖屏](notes/mobile/01e_practice_library.md) / [宽屏](notes/widescreen/01e_practice_library_wide.md) |
| 发现 | [竖屏](notes/mobile/02_discover_articles.md) / [宽屏](notes/widescreen/02_discover_articles_wide.md) |
| 收藏 | [竖屏](notes/mobile/07_saved_items.md) / [宽屏](notes/widescreen/07_saved_items_wide.md) |
| 资源 | [竖屏](notes/mobile/03_resource_manager.md) / [宽屏](notes/widescreen/03_resource_manager_wide.md) |
| 设置 | [竖屏](notes/mobile/04_settings.md) / [宽屏](notes/widescreen/04_settings_wide.md) |

涉及打开本地文本、资源归档或导出备份的文件选择器线框图用于示意交互衔接边界，实际运行时调用各操作系统的原生文件对话框。

## 学习与阅读

| 页面 | 竖屏说明 | 宽屏说明 |
| --- | --- | --- |
| [标准学习](preview.html#study) | [查看说明](notes/mobile/01_typing_practice.md) | [查看说明](notes/widescreen/01_typing_practice_wide.md) |
| [语法准备中](preview.html#grammar-pending) | [查看说明](notes/mobile/01d_typing_grammar_pending.md) | [查看说明](notes/widescreen/01d_typing_grammar_pending_wide.md) |
| [专注模式](preview.html#focus) | [查看说明](notes/mobile/01b_typing_practice_focus.md) | [查看说明](notes/widescreen/01b_typing_practice_focus_wide.md) |
| [专注查词](preview.html#focus-lookup) | [查看说明](notes/mobile/01c_focus_word_lookup.md) | [查看说明](notes/widescreen/01c_focus_word_lookup_wide.md) |
| [我的练习](preview.html#practice-library) | [查看说明](notes/mobile/01e_practice_library.md) | [查看说明](notes/widescreen/01e_practice_library_wide.md) |
| [当前句子](preview.html#study-sentence) | [查看说明](notes/mobile/01f_study_sentence.md) | [查看说明](notes/widescreen/01f_study_sentence_wide.md) |
| [当前单词](preview.html#study-word) | [查看说明](notes/mobile/01g_study_word.md) | [查看说明](notes/widescreen/01g_study_word_wide.md) |
| [长文选段](preview.html#portion-preview) | [查看说明](notes/mobile/09_portion_preview.md) | [查看说明](notes/widescreen/09_portion_preview_wide.md) |
| [双语选段](preview.html#portion-preview-bilingual) | [查看说明](notes/mobile/09b_portion_preview_bilingual.md) | [查看说明](notes/widescreen/09b_portion_preview_bilingual_wide.md) |
| [选择译文语言](preview.html#preview-language) | [查看说明](notes/mobile/09c_preview_language.md) | [查看说明](notes/widescreen/09c_preview_language_wide.md) |
| [课文概览](preview.html#overview) | [查看说明](notes/mobile/06_article_overview.md) | [查看说明](notes/widescreen/06_article_overview_wide.md) |
| [摘要准备中](preview.html#pending) | [查看说明](notes/mobile/06b_article_overview_pending.md) | [查看说明](notes/widescreen/06b_article_overview_pending_wide.md) |

## 发现与导入

| 页面 | 竖屏说明 | 宽屏说明 |
| --- | --- | --- |
| [发现与导入](preview.html#discover) | [查看说明](notes/mobile/02_discover_articles.md) | [查看说明](notes/widescreen/02_discover_articles_wide.md) |
| [导入课文（粘贴）](preview.html#import-text) | [查看说明](notes/mobile/02b_import_text.md) | [查看说明](notes/widescreen/02b_import_text_wide.md) |
| [导入课文（文件）](preview.html#import-file) | [查看说明](notes/mobile/02c_import_file.md) | [查看说明](notes/widescreen/02c_import_file_wide.md) |
| [导入课文（网址）](preview.html#import-url) | [查看说明](notes/mobile/02d_import_url.md) | [查看说明](notes/widescreen/02d_import_url_wide.md) |
| [筛选资讯来源](preview.html#source-filter) | [查看说明](notes/mobile/02e_source_filter.md) | [查看说明](notes/widescreen/02e_source_filter_wide.md) |
| [选择课文文件](preview.html#import-picker) | [查看说明](notes/mobile/02f_import_picker.md) | [查看说明](notes/widescreen/02f_import_picker_wide.md) |
| [移除离线副本](preview.html#offline-copy) | [查看说明](notes/mobile/02g_offline_copy.md) | [查看说明](notes/widescreen/02g_offline_copy_wide.md) |
| [离线副本已移除](preview.html#removed-copy) | [查看说明](notes/mobile/02h_removed_copy.md) | [查看说明](notes/widescreen/02h_removed_copy_wide.md) |

## 离线资源

| 页面 | 竖屏说明 | 宽屏说明 |
| --- | --- | --- |
| [离线资源](preview.html#resources) | [查看说明](notes/mobile/03_resource_manager.md) | [查看说明](notes/widescreen/03_resource_manager_wide.md) |
| [管理语言资料包](preview.html#language-pack) | [查看说明](notes/mobile/03b_language_pack.md) | [查看说明](notes/widescreen/03b_language_pack_wide.md) |
| [管理本地语言模型](preview.html#language-model) | [查看说明](notes/mobile/03c_language_model.md) | [查看说明](notes/widescreen/03c_language_model_wide.md) |
| [管理翻译模型](preview.html#translation-model) | [查看说明](notes/mobile/03d_translation_model.md) | [查看说明](notes/widescreen/03d_translation_model_wide.md) |
| [管理朗读语音包](preview.html#voice-pack) | [查看说明](notes/mobile/03e_voice_pack.md) | [查看说明](notes/widescreen/03e_voice_pack_wide.md) |
| [系统朗读语音](preview.html#system-speech) | [查看说明](notes/mobile/03k_system_speech.md) | [查看说明](notes/widescreen/03k_system_speech_wide.md) |
| [选择资源文件](preview.html#resource-file-picker) | [查看说明](notes/mobile/03h_resource_file_picker.md) | [查看说明](notes/widescreen/03h_resource_file_picker_wide.md) |
| [导入资源预览](preview.html#resource-import-review) | [查看说明](notes/mobile/03i_resource_import_review.md) | [查看说明](notes/widescreen/03i_resource_import_review_wide.md) |
| [正在导入](preview.html#resource-transfer) | [查看说明](notes/mobile/03f_resource_transfer.md) | [查看说明](notes/widescreen/03f_resource_transfer_wide.md) |
| [导入结果](preview.html#resource-import-result) | [查看说明](notes/mobile/03j_resource_import_result.md) | [查看说明](notes/widescreen/03j_resource_import_result_wide.md) |
| [确认卸载资源](preview.html#resource-remove) | [查看说明](notes/mobile/03g_remove_resource.md) | [查看说明](notes/widescreen/03g_remove_resource_wide.md) |

## 设置

| 页面 | 竖屏说明 | 宽屏说明 |
| --- | --- | --- |
| [设置（日语）](preview.html#settings) | [查看说明](notes/mobile/04_settings.md) | [查看说明](notes/widescreen/04_settings_wide.md) |
| [设置（英语）](preview.html#settings-english) | [查看说明](notes/mobile/04c_settings_english.md) | [查看说明](notes/widescreen/04c_settings_english_wide.md) |
| [设置（韩语）](preview.html#settings-korean) | [查看说明](notes/mobile/04r_settings_korean.md) | [查看说明](notes/widescreen/04r_settings_korean_wide.md) |
| [每日学习量](preview.html#daily-study) | [查看说明](notes/mobile/04b_daily_study.md) | [查看说明](notes/widescreen/04b_daily_study_wide.md) |
| [打字统计](preview.html#typing-statistics-settings) | [查看说明](notes/mobile/04s_typing_statistics.md) | [查看说明](notes/widescreen/04s_typing_statistics_wide.md) |
| [参考语言](preview.html#reference-languages) | [查看说明](notes/mobile/04d_reference_languages.md) | [查看说明](notes/widescreen/04d_reference_languages_wide.md) |
| [选择学习语言](preview.html#learning-language) | [查看说明](notes/mobile/04e_learning_language.md) | [查看说明](notes/widescreen/04e_learning_language_wide.md) |
| [选择参考语言](preview.html#reference-picker) | [查看说明](notes/mobile/04f_reference_picker.md) | [查看说明](notes/widescreen/04f_reference_picker_wide.md) |
| [添加参考语言](preview.html#add-reference) | [查看说明](notes/mobile/04p_add_reference.md) | [查看说明](notes/widescreen/04p_add_reference_wide.md) |
| [日语输入方式](preview.html#japanese-input) | [查看说明](notes/mobile/04g_japanese_input.md) | [查看说明](notes/widescreen/04g_japanese_input_wide.md) |
| [键盘快捷键](preview.html#shortcuts) | [查看说明](notes/mobile/04h_shortcuts.md) | [查看说明](notes/widescreen/04h_shortcuts_wide.md) |
| [修改快捷键](preview.html#shortcut-capture) | [查看说明](notes/mobile/04i_shortcut_capture.md) | [查看说明](notes/widescreen/04i_shortcut_capture_wide.md) |
| [课文解读设置](preview.html#analysis-settings) | [查看说明](notes/mobile/04j_analysis_settings.md) | [查看说明](notes/widescreen/04j_analysis_settings_wide.md) |
| [远端 API 配置](preview.html#api-profiles) | [查看说明](notes/mobile/04t_api_profiles.md) | [查看说明](notes/widescreen/04t_api_profiles_wide.md) |
| [编辑 API 配置](preview.html#api-profile-editor) | [查看说明](notes/mobile/04u_api_profile_editor.md) | [查看说明](notes/widescreen/04u_api_profile_editor_wide.md) |
| [模型路由](preview.html#model-routing) | [查看说明](notes/mobile/04v_model_routing.md) | [查看说明](notes/widescreen/04v_model_routing_wide.md) |
| [资讯来源](preview.html#feed-manager) | [查看说明](notes/mobile/04k_feed_manager.md) | [查看说明](notes/widescreen/04k_feed_manager_wide.md) |
| [编辑资讯来源](preview.html#feed-editor) | [查看说明](notes/mobile/04l_feed_editor.md) | [查看说明](notes/widescreen/04l_feed_editor_wide.md) |
| [备份与恢复](preview.html#backup) | [查看说明](notes/mobile/04m_backup.md) | [查看说明](notes/widescreen/04m_backup_wide.md) |
| [选择备份文件](preview.html#file-picker) | [查看说明](notes/mobile/04o_file_picker.md) | [查看说明](notes/widescreen/04o_file_picker_wide.md) |
| [保存导出文件](preview.html#save-file) | [查看说明](notes/mobile/04q_save_file.md) | [查看说明](notes/widescreen/04q_save_file_wide.md) |
| [确认恢复备份](preview.html#restore-confirm) | [查看说明](notes/mobile/04n_restore_confirm.md) | [查看说明](notes/widescreen/04n_restore_confirm_wide.md) |

## 复习与个人记录

| 页面 | 竖屏说明 | 宽屏说明 |
| --- | --- | --- |
| [课文回顾](preview.html#review) | [查看说明](notes/mobile/05_completion_summary.md) | [查看说明](notes/widescreen/05_completion_summary_wide.md) |
| [单词回顾](preview.html#words) | [查看说明](notes/mobile/05b_review_vocabulary.md) | [查看说明](notes/widescreen/05b_review_vocabulary_wide.md) |
| [语法回顾](preview.html#grammar) | [查看说明](notes/mobile/05c_review_grammar.md) | [查看说明](notes/widescreen/05c_review_grammar_wide.md) |
| [单词详情](preview.html#word-detail) | [查看说明](notes/mobile/05d_word_detail.md) | [查看说明](notes/widescreen/05d_word_detail_wide.md) |
| [课文原句](preview.html#occurrence) | [查看说明](notes/mobile/05e_passage_occurrence.md) | [查看说明](notes/widescreen/05e_passage_occurrence_wide.md) |
| [长文片段完成](preview.html#portion-complete) | [查看说明](notes/mobile/05f_portion_complete.md) | [查看说明](notes/widescreen/05f_portion_complete_wide.md) |
| [错词练习](preview.html#mistake-words) | [查看说明](notes/mobile/05g_mistake_words.md) | [查看说明](notes/widescreen/05g_mistake_words_wide.md) |
| [错词原句](preview.html#mistake-source) | [查看说明](notes/mobile/05h_mistake_source.md) | [查看说明](notes/widescreen/05h_mistake_source_wide.md) |
| [收藏与跨篇复习](preview.html#saved) | [查看说明](notes/mobile/07_saved_items.md) | [查看说明](notes/widescreen/07_saved_items_wide.md) |
| [编辑笔记](preview.html#note) | [查看说明](notes/mobile/07b_edit_note.md) | [查看说明](notes/widescreen/07b_edit_note_wide.md) |
| [语言要素](preview.html#elements) | [查看说明](notes/mobile/07c_language_elements.md) | [查看说明](notes/widescreen/07c_language_elements_wide.md) |
| [关系图](preview.html#relationship-graph) | [查看说明](notes/mobile/07d_relationship_graph.md) | [查看说明](notes/widescreen/07d_relationship_graph_wide.md) |

## 存储与缓存

| 页面 | 竖屏说明 | 宽屏说明 |
| --- | --- | --- |
| [存储管理](preview.html#storage) | [查看说明](notes/mobile/08b_storage_manager.md) | [查看说明](notes/widescreen/08b_storage_manager_wide.md) |
| [其他本地数据](preview.html#storage-other) | [查看说明](notes/mobile/08c_storage_other.md) | [查看说明](notes/widescreen/08c_storage_other_wide.md) |
| [文章缓存](preview.html#cache) | [查看说明](notes/mobile/08_analysis_cache.md) | [查看说明](notes/widescreen/08_analysis_cache_wide.md) |
| [管理单篇缓存](preview.html#cache-article) | [查看说明](notes/mobile/08d_cache_article.md) | [查看说明](notes/widescreen/08d_cache_article_wide.md) |
| [确认精简缓存](preview.html#cache-slim) | [查看说明](notes/mobile/08e_cache_slim.md) | [查看说明](notes/widescreen/08e_cache_slim_wide.md) |
| [确认清除解读](preview.html#cache-clear) | [查看说明](notes/mobile/08f_cache_clear.md) | [查看说明](notes/widescreen/08f_cache_clear_wide.md) |
| [重新解析](preview.html#cache-rebuild) | [查看说明](notes/mobile/08g_cache_rebuild.md) | [查看说明](notes/widescreen/08g_cache_rebuild_wide.md) |

线框图内嵌的单色图标路径来自 [Google Material Icons](https://github.com/google/material-design-icons)，遵循 [Apache License 2.0](licenses/material-icons.txt) 开源许可。
