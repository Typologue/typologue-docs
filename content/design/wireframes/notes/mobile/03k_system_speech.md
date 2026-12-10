# System Speech (Portrait)

View the system speech engine and audition its available languages.

[SVG](../../mobile/03k_system_speech.svg) · [Widescreen notes](../widescreen/03k_system_speech_wide.md) · [Gallery](../../preview.html#system-speech)

| Control | Destination and behavior |
| --- | --- |
| 查看（系统朗读语音） | Open from [离线资源](03_resource_manager.md) or [存储管理](08b_storage_manager.md) when the host has a playable voice. |
| 试听 | Play the local sample for the language beside the speaker. Starting another sample replaces the current one. |
| 返回 | Stop preview playback and return to the list that opened the detail, preserving its scroll position. |

Show `0 B` for app-owned storage, then stack the provider name and installed languages below it. Give each preview a language-specific accessible label and a 48-logical-pixel touch target. The host handles voice installation and removal. The wireframe shows the eSpeak NG provider on Linux. Windows and macOS use their own system provider names and available languages in the same detail. Desktop system speech (`app/README.md`)
