# Wireframe routes and notes

Each row shows one screen or a distinct open state. The portrait and widescreen links go to independent Markdown companions, each with an SVG, entry and exit paths, and the applicable product constraints. The controls in the route tables cover page changes, overlays and pickers. Toggles, filters, speech, input and status updates that stay in the same view are recorded in place.

[Paired gallery](preview.html) · [Accepted design feedback](../README.md#51-wireframe-feedback-for-ui-implementation)

## Shared navigation and overlays

The main navigation is the bottom bar in portrait and the left rail in widescreen. It opens the corresponding destination below. Settings uses the current learning-language profile. Selecting a navigation item preserves the caller’s saved reading state. Opening a modal or picker captures its exact origin. Cancel, Back and the keyboard dismissal action restore focus and the unchanged draft there. A submitted operation returns to the destination listed in that screen’s notes. Full-screen Focus Mode keeps its own explicit exit control.

| Tab | Destination |
| --- | --- |
| 练习 | [Portrait](notes/mobile/01e_practice_library.md) / [Widescreen](notes/widescreen/01e_practice_library_wide.md) |
| 发现 | [Portrait](notes/mobile/02_discover_articles.md) / [Widescreen](notes/widescreen/02_discover_articles_wide.md) |
| 收藏 | [Portrait](notes/mobile/07_saved_items.md) / [Widescreen](notes/widescreen/07_saved_items_wide.md) |
| 资源 | [Portrait](notes/mobile/03_resource_manager.md) / [Widescreen](notes/widescreen/03_resource_manager_wide.md) |
| 设置 | [Portrait](notes/mobile/04_settings.md) / [Widescreen](notes/widescreen/04_settings_wide.md) |

Local file-picker wireframes show the boundary and representative states for opening an article, opening a backup and choosing an export destination. The host renders its own picker. Local resource-import and cache tasks can update their status on the same screen.

## Study and reading

| Screen | Portrait notes | Widescreen notes |
| --- | --- | --- |
| [常规精读](preview.html#study) | [Markdown](notes/mobile/01_typing_practice.md) | [Markdown](notes/widescreen/01_typing_practice_wide.md) |
| [语法准备中](preview.html#grammar-pending) | [Markdown](notes/mobile/01d_typing_grammar_pending.md) | [Markdown](notes/widescreen/01d_typing_grammar_pending_wide.md) |
| [专注模式](preview.html#focus) | [Markdown](notes/mobile/01b_typing_practice_focus.md) | [Markdown](notes/widescreen/01b_typing_practice_focus_wide.md) |
| [专注查词](preview.html#focus-lookup) | [Markdown](notes/mobile/01c_focus_word_lookup.md) | [Markdown](notes/widescreen/01c_focus_word_lookup_wide.md) |
| [我的练习](preview.html#practice-library) | [Markdown](notes/mobile/01e_practice_library.md) | [Markdown](notes/widescreen/01e_practice_library_wide.md) |
| [当前句子](preview.html#study-sentence) | [Markdown](notes/mobile/01f_study_sentence.md) | [Markdown](notes/widescreen/01f_study_sentence_wide.md) |
| [当前单词](preview.html#study-word) | [Markdown](notes/mobile/01g_study_word.md) | [Markdown](notes/widescreen/01g_study_word_wide.md) |
| [长文选段](preview.html#portion-preview) | [Markdown](notes/mobile/09_portion_preview.md) | [Markdown](notes/widescreen/09_portion_preview_wide.md) |
| [双语选段](preview.html#portion-preview-bilingual) | [Markdown](notes/mobile/09b_portion_preview_bilingual.md) | [Markdown](notes/widescreen/09b_portion_preview_bilingual_wide.md) |
| [选择译文语言](preview.html#preview-language) | [Markdown](notes/mobile/09c_preview_language.md) | [Markdown](notes/widescreen/09c_preview_language_wide.md) |
| [课文概览](preview.html#overview) | [Markdown](notes/mobile/06_article_overview.md) | [Markdown](notes/widescreen/06_article_overview_wide.md) |
| [摘要准备中](preview.html#pending) | [Markdown](notes/mobile/06b_article_overview_pending.md) | [Markdown](notes/widescreen/06b_article_overview_pending_wide.md) |

## Discovery and import

| Screen | Portrait notes | Widescreen notes |
| --- | --- | --- |
| [发现与导入](preview.html#discover) | [Markdown](notes/mobile/02_discover_articles.md) | [Markdown](notes/widescreen/02_discover_articles_wide.md) |
| [导入课文（粘贴）](preview.html#import-text) | [Markdown](notes/mobile/02b_import_text.md) | [Markdown](notes/widescreen/02b_import_text_wide.md) |
| [导入课文（文件）](preview.html#import-file) | [Markdown](notes/mobile/02c_import_file.md) | [Markdown](notes/widescreen/02c_import_file_wide.md) |
| [导入课文（网址）](preview.html#import-url) | [Markdown](notes/mobile/02d_import_url.md) | [Markdown](notes/widescreen/02d_import_url_wide.md) |
| [筛选资讯来源](preview.html#source-filter) | [Markdown](notes/mobile/02e_source_filter.md) | [Markdown](notes/widescreen/02e_source_filter_wide.md) |
| [选择课文文件](preview.html#import-picker) | [Markdown](notes/mobile/02f_import_picker.md) | [Markdown](notes/widescreen/02f_import_picker_wide.md) |
| [移除离线副本](preview.html#offline-copy) | [Markdown](notes/mobile/02g_offline_copy.md) | [Markdown](notes/widescreen/02g_offline_copy_wide.md) |
| [离线副本已移除](preview.html#removed-copy) | [Markdown](notes/mobile/02h_removed_copy.md) | [Markdown](notes/widescreen/02h_removed_copy_wide.md) |

## Offline resources

| Screen | Portrait notes | Widescreen notes |
| --- | --- | --- |
| [离线资源](preview.html#resources) | [Markdown](notes/mobile/03_resource_manager.md) | [Markdown](notes/widescreen/03_resource_manager_wide.md) |
| [管理语言资料包](preview.html#language-pack) | [Markdown](notes/mobile/03b_language_pack.md) | [Markdown](notes/widescreen/03b_language_pack_wide.md) |
| [管理本地语言模型](preview.html#language-model) | [Markdown](notes/mobile/03c_language_model.md) | [Markdown](notes/widescreen/03c_language_model_wide.md) |
| [管理翻译模型](preview.html#translation-model) | [Markdown](notes/mobile/03d_translation_model.md) | [Markdown](notes/widescreen/03d_translation_model_wide.md) |
| [管理朗读语音包](preview.html#voice-pack) | [Markdown](notes/mobile/03e_voice_pack.md) | [Markdown](notes/widescreen/03e_voice_pack_wide.md) |
| [系统朗读语音](preview.html#system-speech) | [Markdown](notes/mobile/03k_system_speech.md) | [Markdown](notes/widescreen/03k_system_speech_wide.md) |
| [选择资源文件](preview.html#resource-file-picker) | [Markdown](notes/mobile/03h_resource_file_picker.md) | [Markdown](notes/widescreen/03h_resource_file_picker_wide.md) |
| [导入资源预览](preview.html#resource-import-review) | [Markdown](notes/mobile/03i_resource_import_review.md) | [Markdown](notes/widescreen/03i_resource_import_review_wide.md) |
| [正在导入](preview.html#resource-transfer) | [Markdown](notes/mobile/03f_resource_transfer.md) | [Markdown](notes/widescreen/03f_resource_transfer_wide.md) |
| [导入结果](preview.html#resource-import-result) | [Markdown](notes/mobile/03j_resource_import_result.md) | [Markdown](notes/widescreen/03j_resource_import_result_wide.md) |
| [确认卸载资源](preview.html#resource-remove) | [Markdown](notes/mobile/03g_remove_resource.md) | [Markdown](notes/widescreen/03g_remove_resource_wide.md) |

## Settings

| Screen | Portrait notes | Widescreen notes |
| --- | --- | --- |
| [设置（日语）](preview.html#settings) | [Markdown](notes/mobile/04_settings.md) | [Markdown](notes/widescreen/04_settings_wide.md) |
| [设置（英语）](preview.html#settings-english) | [Markdown](notes/mobile/04c_settings_english.md) | [Markdown](notes/widescreen/04c_settings_english_wide.md) |
| [设置（韩语）](preview.html#settings-korean) | [Markdown](notes/mobile/04r_settings_korean.md) | [Markdown](notes/widescreen/04r_settings_korean_wide.md) |
| [每日学习量](preview.html#daily-study) | [Markdown](notes/mobile/04b_daily_study.md) | [Markdown](notes/widescreen/04b_daily_study_wide.md) |
| [打字统计](preview.html#typing-statistics-settings) | [Markdown](notes/mobile/04s_typing_statistics.md) | [Markdown](notes/widescreen/04s_typing_statistics_wide.md) |
| [参考语言](preview.html#reference-languages) | [Markdown](notes/mobile/04d_reference_languages.md) | [Markdown](notes/widescreen/04d_reference_languages_wide.md) |
| [选择学习语言](preview.html#learning-language) | [Markdown](notes/mobile/04e_learning_language.md) | [Markdown](notes/widescreen/04e_learning_language_wide.md) |
| [选择参考语言](preview.html#reference-picker) | [Markdown](notes/mobile/04f_reference_picker.md) | [Markdown](notes/widescreen/04f_reference_picker_wide.md) |
| [添加参考语言](preview.html#add-reference) | [Markdown](notes/mobile/04p_add_reference.md) | [Markdown](notes/widescreen/04p_add_reference_wide.md) |
| [日语输入方式](preview.html#japanese-input) | [Markdown](notes/mobile/04g_japanese_input.md) | [Markdown](notes/widescreen/04g_japanese_input_wide.md) |
| [键盘快捷键](preview.html#shortcuts) | [Markdown](notes/mobile/04h_shortcuts.md) | [Markdown](notes/widescreen/04h_shortcuts_wide.md) |
| [修改快捷键](preview.html#shortcut-capture) | [Markdown](notes/mobile/04i_shortcut_capture.md) | [Markdown](notes/widescreen/04i_shortcut_capture_wide.md) |
| [课文解读设置](preview.html#analysis-settings) | [Markdown](notes/mobile/04j_analysis_settings.md) | [Markdown](notes/widescreen/04j_analysis_settings_wide.md) |
| [远端 API 配置](preview.html#api-profiles) | [Markdown](notes/mobile/04t_api_profiles.md) | [Markdown](notes/widescreen/04t_api_profiles_wide.md) |
| [编辑 API 配置](preview.html#api-profile-editor) | [Markdown](notes/mobile/04u_api_profile_editor.md) | [Markdown](notes/widescreen/04u_api_profile_editor_wide.md) |
| [模型路由](preview.html#model-routing) | [Markdown](notes/mobile/04v_model_routing.md) | [Markdown](notes/widescreen/04v_model_routing_wide.md) |
| [资讯来源](preview.html#feed-manager) | [Markdown](notes/mobile/04k_feed_manager.md) | [Markdown](notes/widescreen/04k_feed_manager_wide.md) |
| [编辑资讯来源](preview.html#feed-editor) | [Markdown](notes/mobile/04l_feed_editor.md) | [Markdown](notes/widescreen/04l_feed_editor_wide.md) |
| [备份与恢复](preview.html#backup) | [Markdown](notes/mobile/04m_backup.md) | [Markdown](notes/widescreen/04m_backup_wide.md) |
| [选择备份文件](preview.html#file-picker) | [Markdown](notes/mobile/04o_file_picker.md) | [Markdown](notes/widescreen/04o_file_picker_wide.md) |
| [保存导出文件](preview.html#save-file) | [Markdown](notes/mobile/04q_save_file.md) | [Markdown](notes/widescreen/04q_save_file_wide.md) |
| [确认恢复备份](preview.html#restore-confirm) | [Markdown](notes/mobile/04n_restore_confirm.md) | [Markdown](notes/widescreen/04n_restore_confirm_wide.md) |

## Review and personal records

| Screen | Portrait notes | Widescreen notes |
| --- | --- | --- |
| [课文回顾](preview.html#review) | [Markdown](notes/mobile/05_completion_summary.md) | [Markdown](notes/widescreen/05_completion_summary_wide.md) |
| [单词回顾](preview.html#words) | [Markdown](notes/mobile/05b_review_vocabulary.md) | [Markdown](notes/widescreen/05b_review_vocabulary_wide.md) |
| [语法回顾](preview.html#grammar) | [Markdown](notes/mobile/05c_review_grammar.md) | [Markdown](notes/widescreen/05c_review_grammar_wide.md) |
| [单词详情](preview.html#word-detail) | [Markdown](notes/mobile/05d_word_detail.md) | [Markdown](notes/widescreen/05d_word_detail_wide.md) |
| [课文原句](preview.html#occurrence) | [Markdown](notes/mobile/05e_passage_occurrence.md) | [Markdown](notes/widescreen/05e_passage_occurrence_wide.md) |
| [长文片段完成](preview.html#portion-complete) | [Markdown](notes/mobile/05f_portion_complete.md) | [Markdown](notes/widescreen/05f_portion_complete_wide.md) |
| [错词练习](preview.html#mistake-words) | [Markdown](notes/mobile/05g_mistake_words.md) | [Markdown](notes/widescreen/05g_mistake_words_wide.md) |
| [错词原句](preview.html#mistake-source) | [Markdown](notes/mobile/05h_mistake_source.md) | [Markdown](notes/widescreen/05h_mistake_source_wide.md) |
| [收藏与跨篇复习](preview.html#saved) | [Markdown](notes/mobile/07_saved_items.md) | [Markdown](notes/widescreen/07_saved_items_wide.md) |
| [编辑笔记](preview.html#note) | [Markdown](notes/mobile/07b_edit_note.md) | [Markdown](notes/widescreen/07b_edit_note_wide.md) |
| [语言要素](preview.html#elements) | [Markdown](notes/mobile/07c_language_elements.md) | [Markdown](notes/widescreen/07c_language_elements_wide.md) |
| [关系图](preview.html#relationship-graph) | [Markdown](notes/mobile/07d_relationship_graph.md) | [Markdown](notes/widescreen/07d_relationship_graph_wide.md) |

## Storage and cache

| Screen | Portrait notes | Widescreen notes |
| --- | --- | --- |
| [存储管理](preview.html#storage) | [Markdown](notes/mobile/08b_storage_manager.md) | [Markdown](notes/widescreen/08b_storage_manager_wide.md) |
| [其他本地数据](preview.html#storage-other) | [Markdown](notes/mobile/08c_storage_other.md) | [Markdown](notes/widescreen/08c_storage_other_wide.md) |
| [文章缓存](preview.html#cache) | [Markdown](notes/mobile/08_analysis_cache.md) | [Markdown](notes/widescreen/08_analysis_cache_wide.md) |
| [管理单篇缓存](preview.html#cache-article) | [Markdown](notes/mobile/08d_cache_article.md) | [Markdown](notes/widescreen/08d_cache_article_wide.md) |
| [确认精简缓存](preview.html#cache-slim) | [Markdown](notes/mobile/08e_cache_slim.md) | [Markdown](notes/widescreen/08e_cache_slim_wide.md) |
| [确认清除解读](preview.html#cache-clear) | [Markdown](notes/mobile/08f_cache_clear.md) | [Markdown](notes/widescreen/08f_cache_clear_wide.md) |
| [重新解析](preview.html#cache-rebuild) | [Markdown](notes/mobile/08g_cache_rebuild.md) | [Markdown](notes/widescreen/08g_cache_rebuild_wide.md) |
