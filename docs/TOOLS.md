# MCP tool directory

Every tool name links to its own README. Each page points to the resource-specific setup, collection commands and verification steps. Optional tools appear only after their feature and private runtime configuration are enabled. This directory documents the public source; it is not proof that your client has discovered or authenticated every tool.

[Back to project](../README.md) · [Source setup](SETUP.md) · [Privacy](PRIVACY.md)

## Common refresh tracking

Available on the main and source MCP surfaces. Read tools appear by default; requests require explicit refresh opt-in. Source connectors enforce their existing source scope. Health/location push timing, historical Timeline imports, iCloud authentication and generated summaries retain their separate capabilities.

| Tool | Access |
| --- | --- |
| [`request_data_refresh`](tools/request_data_refresh/README.md) | Action / opt-in |
| [`data_refresh_status`](tools/data_refresh_status/README.md) | Read |
| [`data_source_status`](tools/data_source_status/README.md) | Read |

## Personal context

[Set up and sync Personal context](resources/context/README.md)

| Tool | Access |
| --- | --- |
| [`apple_contact_activity`](tools/apple_contact_activity/README.md) | Read |
| [`apple_message_attachment_info`](tools/apple_message_attachment_info/README.md) | Read |
| [`force_refresh_personal_context`](tools/force_refresh_personal_context/README.md) | Action / opt-in |
| [`get_personal_record`](tools/get_personal_record/README.md) | Read |
| [`open_personal_reminders`](tools/open_personal_reminders/README.md) | Read |
| [`personal_context_daily_summary`](tools/personal_context_daily_summary/README.md) | Read |
| [`personal_context_health`](tools/personal_context_health/README.md) | Read |
| [`personal_context_status`](tools/personal_context_status/README.md) | Read |
| [`personal_context_timeline`](tools/personal_context_timeline/README.md) | Read |
| [`read_apple_message_attachment_chunk`](tools/read_apple_message_attachment_chunk/README.md) | Read |
| [`read_apple_message_attachment_text`](tools/read_apple_message_attachment_text/README.md) | Read |
| [`search_personal_context`](tools/search_personal_context/README.md) | Read |
| [`upcoming_personal_events`](tools/upcoming_personal_events/README.md) | Read |
| [`view_apple_message_image`](tools/view_apple_message_image/README.md) | Read |

## Apple Home

[Setup, permissions and live verification](resources/home/README.md). Optional separate Mac-backed source; no archive or offline queue.

| Tool | Access |
| --- | --- |
| [`get_home_bridge_status`](tools/get_home_bridge_status/README.md) | Read |
| [`list_home_inventory`](tools/list_home_inventory/README.md) | Read |
| [`read_home_characteristic`](tools/read_home_characteristic/README.md) | Read |
| [`write_home_characteristic`](tools/write_home_characteristic/README.md) | Physical action |
| [`list_homekit_scenes`](tools/list_homekit_scenes/README.md) | Read |
| [`run_homekit_scene`](tools/run_homekit_scene/README.md) | Physical action |
| [`list_home_actions`](tools/list_home_actions/README.md) | Read |
| [`read_home_state`](tools/read_home_state/README.md) | Read contract |
| [`run_home_action`](tools/run_home_action/README.md) | Physical action |
| [`run_home_scene`](tools/run_home_scene/README.md) | Physical action |

## Apple Calendar

[Set up and sync Apple Calendar](resources/calendar/README.md)

| Tool | Access |
| --- | --- |
| [`apple_calendar_status`](tools/apple_calendar_status/README.md) | Read |
| [`apple_pim_capabilities`](tools/apple_pim_capabilities/README.md) | Read |
| [`apple_write_job_status`](tools/apple_write_job_status/README.md) | Read |
| [`cancel_apple_write_job`](tools/cancel_apple_write_job/README.md) | Action / opt-in |
| [`delete_apple_calendar_event`](tools/delete_apple_calendar_event/README.md) | Action / opt-in |
| [`edit_apple_calendar_attachments`](tools/edit_apple_calendar_attachments/README.md) | Action / opt-in |
| [`edit_apple_calendar_attendees`](tools/edit_apple_calendar_attendees/README.md) | Action / opt-in |
| [`force_refresh_apple_calendar`](tools/force_refresh_apple_calendar/README.md) | Action / opt-in |
| [`get_apple_calendar_record`](tools/get_apple_calendar_record/README.md) | Read |
| [`inspect_native_apple_calendar_event`](tools/inspect_native_apple_calendar_event/README.md) | Read |
| [`list_apple_calendars`](tools/list_apple_calendars/README.md) | Read |
| [`pending_apple_write_jobs`](tools/pending_apple_write_jobs/README.md) | Read |
| [`queue_apple_calendar_event`](tools/queue_apple_calendar_event/README.md) | Action / opt-in |
| [`search_apple_calendar`](tools/search_apple_calendar/README.md) | Read |
| [`set_apple_calendar_driving_time`](tools/set_apple_calendar_driving_time/README.md) | Action / opt-in |
| [`set_apple_calendar_travel_time`](tools/set_apple_calendar_travel_time/README.md) | Action / opt-in |
| [`upcoming_apple_calendar`](tools/upcoming_apple_calendar/README.md) | Read |
| [`update_apple_calendar_event`](tools/update_apple_calendar_event/README.md) | Action / opt-in |

## Apple Reminders

[Set up and sync Apple Reminders](resources/reminder/README.md)

| Tool | Access |
| --- | --- |
| [`add_apple_reminder_subtasks`](tools/add_apple_reminder_subtasks/README.md) | Action / opt-in |
| [`apple_pim_capabilities`](tools/apple_pim_capabilities/README.md) | Read |
| [`apple_reminder_status`](tools/apple_reminder_status/README.md) | Read |
| [`apple_write_job_status`](tools/apple_write_job_status/README.md) | Read |
| [`cancel_apple_write_job`](tools/cancel_apple_write_job/README.md) | Action / opt-in |
| [`delete_apple_reminder`](tools/delete_apple_reminder/README.md) | Action / opt-in |
| [`edit_apple_reminder_attachments`](tools/edit_apple_reminder_attachments/README.md) | Action / opt-in |
| [`edit_apple_reminder_tags`](tools/edit_apple_reminder_tags/README.md) | Action / opt-in |
| [`force_refresh_apple_reminders`](tools/force_refresh_apple_reminders/README.md) | Action / opt-in |
| [`get_apple_reminder_record`](tools/get_apple_reminder_record/README.md) | Read |
| [`inspect_native_apple_reminder`](tools/inspect_native_apple_reminder/README.md) | Read |
| [`list_apple_reminder_lists`](tools/list_apple_reminder_lists/README.md) | Read |
| [`open_apple_reminders`](tools/open_apple_reminders/README.md) | Read |
| [`pending_apple_write_jobs`](tools/pending_apple_write_jobs/README.md) | Read |
| [`queue_apple_reminder`](tools/queue_apple_reminder/README.md) | Action / opt-in |
| [`search_apple_reminder`](tools/search_apple_reminder/README.md) | Read |
| [`set_apple_reminder_urgent`](tools/set_apple_reminder_urgent/README.md) | Action / opt-in |
| [`upcoming_apple_reminder`](tools/upcoming_apple_reminder/README.md) | Read |
| [`update_apple_reminder`](tools/update_apple_reminder/README.md) | Action / opt-in |

## Apple Contacts

[Set up and sync Apple Contacts](resources/contact/README.md)

| Tool | Access |
| --- | --- |
| [`apple_contact_activity`](tools/apple_contact_activity/README.md) | Read |
| [`apple_contact_status`](tools/apple_contact_status/README.md) | Read |
| [`apple_contact_timeline`](tools/apple_contact_timeline/README.md) | Read |
| [`force_refresh_apple_contacts`](tools/force_refresh_apple_contacts/README.md) | Action / opt-in |
| [`get_apple_contact_record`](tools/get_apple_contact_record/README.md) | Read |
| [`search_apple_contact`](tools/search_apple_contact/README.md) | Read |

## Apple Mail

[Set up and sync Apple Mail](resources/mail/README.md)

| Tool | Access |
| --- | --- |
| [`apple_mail_send_status`](tools/apple_mail_send_status/README.md) | Read |
| [`apple_mail_status`](tools/apple_mail_status/README.md) | Read |
| [`apple_mail_timeline`](tools/apple_mail_timeline/README.md) | Read |
| [`cancel_pending_apple_mail`](tools/cancel_pending_apple_mail/README.md) | Action / opt-in |
| [`force_refresh_apple_mail`](tools/force_refresh_apple_mail/README.md) | Action / opt-in |
| [`get_apple_mail_record`](tools/get_apple_mail_record/README.md) | Read |
| [`pending_apple_mail`](tools/pending_apple_mail/README.md) | Read |
| [`queue_approved_apple_mail`](tools/queue_approved_apple_mail/README.md) | Action / opt-in |
| [`search_apple_mail`](tools/search_apple_mail/README.md) | Read |

## Apple Messages

[Set up and sync Apple Messages](resources/message/README.md)

| Tool | Access |
| --- | --- |
| [`apple_message_attachment_info`](tools/apple_message_attachment_info/README.md) | Read |
| [`apple_message_status`](tools/apple_message_status/README.md) | Read |
| [`apple_message_timeline`](tools/apple_message_timeline/README.md) | Read |
| [`force_refresh_apple_messages`](tools/force_refresh_apple_messages/README.md) | Action / opt-in |
| [`get_apple_message_record`](tools/get_apple_message_record/README.md) | Read |
| [`read_apple_message_attachment_chunk`](tools/read_apple_message_attachment_chunk/README.md) | Read |
| [`read_apple_message_attachment_text`](tools/read_apple_message_attachment_text/README.md) | Read |
| [`search_apple_message`](tools/search_apple_message/README.md) | Read |
| [`view_apple_message_image`](tools/view_apple_message_image/README.md) | Read |

## Apple Notes

[Set up and sync Apple Notes](resources/note/README.md)

| Tool | Access |
| --- | --- |
| [`apple_note_status`](tools/apple_note_status/README.md) | Read |
| [`apple_note_timeline`](tools/apple_note_timeline/README.md) | Read |
| [`force_refresh_apple_notes`](tools/force_refresh_apple_notes/README.md) | Action / opt-in |
| [`get_apple_note_record`](tools/get_apple_note_record/README.md) | Read |
| [`search_apple_note`](tools/search_apple_note/README.md) | Read |

## Apple Voice Memos

[Set up and sync Apple Voice Memos](resources/voice_memo/README.md)

| Tool | Access |
| --- | --- |
| [`apple_voice_memo_status`](tools/apple_voice_memo_status/README.md) | Read |
| [`apple_voice_memo_timeline`](tools/apple_voice_memo_timeline/README.md) | Read |
| [`force_refresh_apple_voice_memos`](tools/force_refresh_apple_voice_memos/README.md) | Action / opt-in |
| [`get_apple_voice_memo_record`](tools/get_apple_voice_memo_record/README.md) | Read |
| [`read_apple_voice_memo_transcript`](tools/read_apple_voice_memo_transcript/README.md) | Read |
| [`search_apple_voice_memo`](tools/search_apple_voice_memo/README.md) | Read |

## Canvas

[Set up and sync Canvas](resources/canvas/README.md)

| Tool | Access |
| --- | --- |
| [`canvas_grades`](tools/canvas_grades/README.md) | Read |
| [`canvas_inbox`](tools/canvas_inbox/README.md) | Read |
| [`canvas_module_items`](tools/canvas_module_items/README.md) | Read |
| [`canvas_modules`](tools/canvas_modules/README.md) | Read |
| [`canvas_pdf_info`](tools/canvas_pdf_info/README.md) | Read |
| [`canvas_search_explanations`](tools/canvas_search_explanations/README.md) | Read |
| [`canvas_status`](tools/canvas_status/README.md) | Read |
| [`canvas_summary_status`](tools/canvas_summary_status/README.md) | Read |
| [`force_refresh_canvas`](tools/force_refresh_canvas/README.md) | Action / opt-in |
| [`get_canvas_explanation`](tools/get_canvas_explanation/README.md) | Read |
| [`get_canvas_record`](tools/get_canvas_record/README.md) | Read |
| [`list_canvas_records`](tools/list_canvas_records/README.md) | Read |
| [`read_canvas_file_text`](tools/read_canvas_file_text/README.md) | Read |
| [`search_canvas`](tools/search_canvas/README.md) | Read |
| [`upcoming_canvas_assignments`](tools/upcoming_canvas_assignments/README.md) | Read |
| [`view_canvas_pdf_page`](tools/view_canvas_pdf_page/README.md) | Read |

## Apple Health

[Set up and sync Apple Health](resources/health/README.md)

| Tool | Access |
| --- | --- |
| [`apple_health_status`](tools/apple_health_status/README.md) | Read |
| [`list_apple_health_types`](tools/list_apple_health_types/README.md) | Read |
| [`read_apple_health_activity_days`](tools/read_apple_health_activity_days/README.md) | Read |
| [`read_apple_health_aggregates`](tools/read_apple_health_aggregates/README.md) | Read |
| [`read_apple_health_samples`](tools/read_apple_health_samples/README.md) | Read |
| [`read_apple_health_workout_route`](tools/read_apple_health_workout_route/README.md) | Read |
| [`read_apple_health_workout_series`](tools/read_apple_health_workout_series/README.md) | Read |
| [`read_apple_health_workouts`](tools/read_apple_health_workouts/README.md) | Read |

## Travel and Timeline

[Set up and sync Travel and Timeline](resources/travel/README.md)

| Tool | Access |
| --- | --- |
| [`get_historical_travel_segment`](tools/get_historical_travel_segment/README.md) | Read |
| [`get_iphone_travel_event`](tools/get_iphone_travel_event/README.md) | Read |
| [`iphone_travel_status`](tools/iphone_travel_status/README.md) | Read |
| [`read_historical_travel_segments`](tools/read_historical_travel_segments/README.md) | Read |
| [`read_iphone_travel_locations`](tools/read_iphone_travel_locations/README.md) | Read |

## Remembered places

[Set up and sync Remembered places](resources/places/README.md)

| Tool | Access |
| --- | --- |
| [`get_visited_place`](tools/get_visited_place/README.md) | Read |
| [`location_dictionary_status`](tools/location_dictionary_status/README.md) | Read |
| [`read_place_visits`](tools/read_place_visits/README.md) | Read |
| [`search_visited_places`](tools/search_visited_places/README.md) | Read |

## Obsidian

[Set up and sync Obsidian](resources/obsidian/README.md)

| Tool | Access |
| --- | --- |
| [`force_refresh_obsidian`](tools/force_refresh_obsidian/README.md) | Action / opt-in |
| [`obsidian_append_note`](tools/obsidian_append_note/README.md) | Action / opt-in |
| [`obsidian_list_files`](tools/obsidian_list_files/README.md) | Read |
| [`obsidian_list_vaults`](tools/obsidian_list_vaults/README.md) | Read |
| [`obsidian_read_attachment_chunk`](tools/obsidian_read_attachment_chunk/README.md) | Read |
| [`obsidian_read_note`](tools/obsidian_read_note/README.md) | Read |
| [`obsidian_replace_in_note`](tools/obsidian_replace_in_note/README.md) | Action / opt-in |
| [`obsidian_search_notes`](tools/obsidian_search_notes/README.md) | Read |
| [`obsidian_sync_status`](tools/obsidian_sync_status/README.md) | Read |
| [`obsidian_trash_note`](tools/obsidian_trash_note/README.md) | Action / opt-in |
| [`obsidian_write_note`](tools/obsidian_write_note/README.md) | Action / opt-in |

## iCloud Drive

[Set up and sync iCloud Drive](resources/icloud-drive/README.md)

| Tool | Access |
| --- | --- |
| [`create_icloud_drive_folder`](tools/create_icloud_drive_folder/README.md) | Action / opt-in |
| [`icloud_drive_file_info`](tools/icloud_drive_file_info/README.md) | Read |
| [`icloud_drive_status`](tools/icloud_drive_status/README.md) | Read |
| [`list_icloud_drive`](tools/list_icloud_drive/README.md) | Read |
| [`list_icloud_drive_segments`](tools/list_icloud_drive_segments/README.md) | Read |
| [`move_icloud_drive_file`](tools/move_icloud_drive_file/README.md) | Action / opt-in |
| [`read_icloud_drive_chunk`](tools/read_icloud_drive_chunk/README.md) | Read |
| [`read_icloud_drive_text`](tools/read_icloud_drive_text/README.md) | Read |
| [`search_icloud_drive`](tools/search_icloud_drive/README.md) | Read |
| [`smart_search_icloud_drive`](tools/smart_search_icloud_drive/README.md) | Read |
| [`tag_icloud_drive_file`](tools/tag_icloud_drive_file/README.md) | Action / opt-in |

## Instagram Saved videos

[Set up and sync Instagram Saved videos](resources/instagram/README.md)

| Tool | Access |
| --- | --- |
| [`get_video_evidence`](tools/get_video_evidence/README.md) | Read |
| [`get_video_frame`](tools/get_video_frame/README.md) | Read |
| [`get_video_storyboard`](tools/get_video_storyboard/README.md) | Read |
| [`list_saved_videos`](tools/list_saved_videos/README.md) | Read |
| [`search_saved_videos`](tools/search_saved_videos/README.md) | Read |

Browser-backed Canvas: [`canvas_browser_status`](tools/canvas_browser_status/README.md) · [`refresh_canvas_browser`](tools/refresh_canvas_browser/README.md).
