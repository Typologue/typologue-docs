# Interface Wireframes

Every page, dialog, picker, and state in Typologue has a paired mobile portrait wireframe ($360 \times 740$, `wireframes/mobile/`) and `3:2` widescreen wireframe ($1200 \times 800$, `wireframes/widescreen/`), each accompanied by a dedicated page note describing its entry and return paths and layout behavior.

Open the [Interactive Dual-Layout Gallery](preview.html) to inspect portrait and widescreen SVGs side by side, or see [Study Workflow and Interface](../study-and-interface.md) for how these views fit together.

## Main Navigation and Overlays

The five primary destinations appear as a bottom tab bar on portrait screens and a left navigation rail on widescreen displays. Switching tabs preserves your active reading state; closing any dialog, picker, or overlay via `Cancel`, `Back`, or `Esc` restores keyboard focus, scroll position, and unsaved drafts on the calling screen. Focus Mode retains its own explicit exit button.

| Tab | Destination Notes |
| --- | --- |
| Practice | [Portrait](notes/mobile/01e_practice_library.md) / [Widescreen](notes/widescreen/01e_practice_library_wide.md) |
| Discover | [Portrait](notes/mobile/02_discover_articles.md) / [Widescreen](notes/widescreen/02_discover_articles_wide.md) |
| Saved | [Portrait](notes/mobile/07_saved_items.md) / [Widescreen](notes/widescreen/07_saved_items_wide.md) |
| Resources | [Portrait](notes/mobile/03_resource_manager.md) / [Widescreen](notes/widescreen/03_resource_manager_wide.md) |
| Settings | [Portrait](notes/mobile/04_settings.md) / [Widescreen](notes/widescreen/04_settings_wide.md) |

File-picker wireframes illustrate the handoff boundary when opening local texts, resource archives, or backups; at runtime the host OS renders its native file dialog.

## Study and Reading

| Screen | Portrait Note | Widescreen Note |
| --- | --- | --- |
| [Standard Study](preview.html#study) | [Note](notes/mobile/01_typing_practice.md) | [Note](notes/widescreen/01_typing_practice_wide.md) |
| [Grammar Pending](preview.html#grammar-pending) | [Note](notes/mobile/01d_typing_grammar_pending.md) | [Note](notes/widescreen/01d_typing_grammar_pending_wide.md) |
| [Focus Mode](preview.html#focus) | [Note](notes/mobile/01b_typing_practice_focus.md) | [Note](notes/widescreen/01b_typing_practice_focus_wide.md) |
| [Focus Word Lookup](preview.html#focus-lookup) | [Note](notes/mobile/01c_focus_word_lookup.md) | [Note](notes/widescreen/01c_focus_word_lookup_wide.md) |
| [My Practice](preview.html#practice-library) | [Note](notes/mobile/01e_practice_library.md) | [Note](notes/widescreen/01e_practice_library_wide.md) |
| [Current Sentence](preview.html#study-sentence) | [Note](notes/mobile/01f_study_sentence.md) | [Note](notes/widescreen/01f_study_sentence_wide.md) |
| [Current Word](preview.html#study-word) | [Note](notes/mobile/01g_study_word.md) | [Note](notes/widescreen/01g_study_word_wide.md) |
| [Portion Selection](preview.html#portion-preview) | [Note](notes/mobile/09_portion_preview.md) | [Note](notes/widescreen/09_portion_preview_wide.md) |
| [Bilingual Portion Selection](preview.html#portion-preview-bilingual) | [Note](notes/mobile/09b_portion_preview_bilingual.md) | [Note](notes/widescreen/09b_portion_preview_bilingual_wide.md) |
| [Select Translation Language](preview.html#preview-language) | [Note](notes/mobile/09c_preview_language.md) | [Note](notes/widescreen/09c_preview_language_wide.md) |
| [Article Overview](preview.html#overview) | [Note](notes/mobile/06_article_overview.md) | [Note](notes/widescreen/06_article_overview_wide.md) |
| [Summary Pending](preview.html#pending) | [Note](notes/mobile/06b_article_overview_pending.md) | [Note](notes/widescreen/06b_article_overview_pending_wide.md) |

## Discover and Import

| Screen | Portrait Note | Widescreen Note |
| --- | --- | --- |
| [Discover and Import](preview.html#discover) | [Note](notes/mobile/02_discover_articles.md) | [Note](notes/widescreen/02_discover_articles_wide.md) |
| [Import Text (Paste)](preview.html#import-text) | [Note](notes/mobile/02b_import_text.md) | [Note](notes/widescreen/02b_import_text_wide.md) |
| [Import Text (File)](preview.html#import-file) | [Note](notes/mobile/02c_import_file.md) | [Note](notes/widescreen/02c_import_file_wide.md) |
| [Import Text (URL)](preview.html#import-url) | [Note](notes/mobile/02d_import_url.md) | [Note](notes/widescreen/02d_import_url_wide.md) |
| [Filter Feed Sources](preview.html#source-filter) | [Note](notes/mobile/02e_source_filter.md) | [Note](notes/widescreen/02e_source_filter_wide.md) |
| [Choose Text File](preview.html#import-picker) | [Note](notes/mobile/02f_import_picker.md) | [Note](notes/widescreen/02f_import_picker_wide.md) |
| [Remove Offline Copy](preview.html#offline-copy) | [Note](notes/mobile/02g_offline_copy.md) | [Note](notes/widescreen/02g_offline_copy_wide.md) |
| [Offline Copy Removed](preview.html#removed-copy) | [Note](notes/mobile/02h_removed_copy.md) | [Note](notes/widescreen/02h_removed_copy_wide.md) |

## Offline Resources

| Screen | Portrait Note | Widescreen Note |
| --- | --- | --- |
| [Offline Resources](preview.html#resources) | [Note](notes/mobile/03_resource_manager.md) | [Note](notes/widescreen/03_resource_manager_wide.md) |
| [Manage Language Pack](preview.html#language-pack) | [Note](notes/mobile/03b_language_pack.md) | [Note](notes/widescreen/03b_language_pack_wide.md) |
| [Manage Local Language Model](preview.html#language-model) | [Note](notes/mobile/03c_language_model.md) | [Note](notes/widescreen/03c_language_model_wide.md) |
| [Manage Translation Model](preview.html#translation-model) | [Note](notes/mobile/03d_translation_model.md) | [Note](notes/widescreen/03d_translation_model_wide.md) |
| [Manage Voice Pack](preview.html#voice-pack) | [Note](notes/mobile/03e_voice_pack.md) | [Note](notes/widescreen/03e_voice_pack_wide.md) |
| [System Speech Voices](preview.html#system-speech) | [Note](notes/mobile/03k_system_speech.md) | [Note](notes/widescreen/03k_system_speech_wide.md) |
| [Choose Resource File](preview.html#resource-file-picker) | [Note](notes/mobile/03h_resource_file_picker.md) | [Note](notes/widescreen/03h_resource_file_picker_wide.md) |
| [Resource Import Preview](preview.html#resource-import-review) | [Note](notes/mobile/03i_resource_import_review.md) | [Note](notes/widescreen/03i_resource_import_review_wide.md) |
| [Importing Resource](preview.html#resource-transfer) | [Note](notes/mobile/03f_resource_transfer.md) | [Note](notes/widescreen/03f_resource_transfer_wide.md) |
| [Import Result](preview.html#resource-import-result) | [Note](notes/mobile/03j_resource_import_result.md) | [Note](notes/widescreen/03j_resource_import_result_wide.md) |
| [Confirm Resource Removal](preview.html#resource-remove) | [Note](notes/mobile/03g_remove_resource.md) | [Note](notes/widescreen/03g_remove_resource_wide.md) |

## Settings

| Screen | Portrait Note | Widescreen Note |
| --- | --- | --- |
| [Settings (Japanese)](preview.html#settings) | [Note](notes/mobile/04_settings.md) | [Note](notes/widescreen/04_settings_wide.md) |
| [Settings (English)](preview.html#settings-english) | [Note](notes/mobile/04c_settings_english.md) | [Note](notes/widescreen/04c_settings_english_wide.md) |
| [Settings (Korean)](preview.html#settings-korean) | [Note](notes/mobile/04r_settings_korean.md) | [Note](notes/widescreen/04r_settings_korean_wide.md) |
| [Daily Study Amount](preview.html#daily-study) | [Note](notes/mobile/04b_daily_study.md) | [Note](notes/widescreen/04b_daily_study_wide.md) |
| [Typing Statistics](preview.html#typing-statistics-settings) | [Note](notes/mobile/04s_typing_statistics.md) | [Note](notes/widescreen/04s_typing_statistics_wide.md) |
| [Reference Languages](preview.html#reference-languages) | [Note](notes/mobile/04d_reference_languages.md) | [Note](notes/widescreen/04d_reference_languages_wide.md) |
| [Choose Learning Language](preview.html#learning-language) | [Note](notes/mobile/04e_learning_language.md) | [Note](notes/widescreen/04e_learning_language_wide.md) |
| [Choose Reference Language](preview.html#reference-picker) | [Note](notes/mobile/04f_reference_picker.md) | [Note](notes/widescreen/04f_reference_picker_wide.md) |
| [Add Reference Language](preview.html#add-reference) | [Note](notes/mobile/04p_add_reference.md) | [Note](notes/widescreen/04p_add_reference_wide.md) |
| [Japanese Input Method](preview.html#japanese-input) | [Note](notes/mobile/04g_japanese_input.md) | [Note](notes/widescreen/04g_japanese_input_wide.md) |
| [Keyboard Shortcuts](preview.html#shortcuts) | [Note](notes/mobile/04h_shortcuts.md) | [Note](notes/widescreen/04h_shortcuts_wide.md) |
| [Capture Shortcut](preview.html#shortcut-capture) | [Note](notes/mobile/04i_shortcut_capture.md) | [Note](notes/widescreen/04i_shortcut_capture_wide.md) |
| [Text Analysis Settings](preview.html#analysis-settings) | [Note](notes/mobile/04j_analysis_settings.md) | [Note](notes/widescreen/04j_analysis_settings_wide.md) |
| [Remote API Profiles](preview.html#api-profiles) | [Note](notes/mobile/04t_api_profiles.md) | [Note](notes/widescreen/04t_api_profiles_wide.md) |
| [Edit API Profile](preview.html#api-profile-editor) | [Note](notes/mobile/04u_api_profile_editor.md) | [Note](notes/widescreen/04u_api_profile_editor_wide.md) |
| [Model Routing](preview.html#model-routing) | [Note](notes/mobile/04v_model_routing.md) | [Note](notes/widescreen/04v_model_routing_wide.md) |
| [Feed Sources](preview.html#feed-manager) | [Note](notes/mobile/04k_feed_manager.md) | [Note](notes/widescreen/04k_feed_manager_wide.md) |
| [Edit Feed Source](preview.html#feed-editor) | [Note](notes/mobile/04l_feed_editor.md) | [Note](notes/widescreen/04l_feed_editor_wide.md) |
| [Backup and Restore](preview.html#backup) | [Note](notes/mobile/04m_backup.md) | [Note](notes/widescreen/04m_backup_wide.md) |
| [Choose Backup File](preview.html#file-picker) | [Note](notes/mobile/04o_file_picker.md) | [Note](notes/widescreen/04o_file_picker_wide.md) |
| [Save Export File](preview.html#save-file) | [Note](notes/mobile/04q_save_file.md) | [Note](notes/widescreen/04q_save_file_wide.md) |
| [Confirm Backup Restore](preview.html#restore-confirm) | [Note](notes/mobile/04n_restore_confirm.md) | [Note](notes/widescreen/04n_restore_confirm_wide.md) |

## Review and Personal Records

| Screen | Portrait Note | Widescreen Note |
| --- | --- | --- |
| [Passage Review](preview.html#review) | [Note](notes/mobile/05_completion_summary.md) | [Note](notes/widescreen/05_completion_summary_wide.md) |
| [Words Review](preview.html#words) | [Note](notes/mobile/05b_review_vocabulary.md) | [Note](notes/widescreen/05b_review_vocabulary_wide.md) |
| [Grammar Review](preview.html#grammar) | [Note](notes/mobile/05c_review_grammar.md) | [Note](notes/widescreen/05c_review_grammar_wide.md) |
| [Word Details](preview.html#word-detail) | [Note](notes/mobile/05d_word_detail.md) | [Note](notes/widescreen/05d_word_detail_wide.md) |
| [Source Sentence](preview.html#occurrence) | [Note](notes/mobile/05e_passage_occurrence.md) | [Note](notes/widescreen/05e_passage_occurrence_wide.md) |
| [Portion Complete](preview.html#portion-complete) | [Note](notes/mobile/05f_portion_complete.md) | [Note](notes/widescreen/05f_portion_complete_wide.md) |
| [Mistake Words](preview.html#mistake-words) | [Note](notes/mobile/05g_mistake_words.md) | [Note](notes/widescreen/05g_mistake_words_wide.md) |
| [Mistake Source Sentence](preview.html#mistake-source) | [Note](notes/mobile/05h_mistake_source.md) | [Note](notes/widescreen/05h_mistake_source_wide.md) |
| [Saved Items](preview.html#saved) | [Note](notes/mobile/07_saved_items.md) | [Note](notes/widescreen/07_saved_items_wide.md) |
| [Edit Note](preview.html#note) | [Note](notes/mobile/07b_edit_note.md) | [Note](notes/widescreen/07b_edit_note_wide.md) |
| [Language Elements](preview.html#elements) | [Note](notes/mobile/07c_language_elements.md) | [Note](notes/widescreen/07c_language_elements_wide.md) |
| [Relationship Graph](preview.html#relationship-graph) | [Note](notes/mobile/07d_relationship_graph.md) | [Note](notes/widescreen/07d_relationship_graph_wide.md) |

## Storage and Cache

| Screen | Portrait Note | Widescreen Note |
| --- | --- | --- |
| [Storage Manager](preview.html#storage) | [Note](notes/mobile/08b_storage_manager.md) | [Note](notes/widescreen/08b_storage_manager_wide.md) |
| [Other Local Data](preview.html#storage-other) | [Note](notes/mobile/08c_storage_other.md) | [Note](notes/widescreen/08c_storage_other_wide.md) |
| [Article Cache](preview.html#cache) | [Note](notes/mobile/08_analysis_cache.md) | [Note](notes/widescreen/08_analysis_cache_wide.md) |
| [Manage Article Cache](preview.html#cache-article) | [Note](notes/mobile/08d_cache_article.md) | [Note](notes/widescreen/08d_cache_article_wide.md) |
| [Confirm Cache Slimming](preview.html#cache-slim) | [Note](notes/mobile/08e_cache_slim.md) | [Note](notes/widescreen/08e_cache_slim_wide.md) |
| [Confirm Analysis Clearing](preview.html#cache-clear) | [Note](notes/mobile/08f_cache_clear.md) | [Note](notes/widescreen/08f_cache_clear_wide.md) |
| [Rebuild Cache](preview.html#cache-rebuild) | [Note](notes/mobile/08g_cache_rebuild.md) | [Note](notes/widescreen/08g_cache_rebuild_wide.md) |

Embedded monochrome icon paths inside the SVGs are from [Google Material Icons](https://github.com/google/material-design-icons) under the [Apache License 2.0](licenses/material-icons.txt).
