---
name: outliner-settings
description: "Outliner's own settings: how it is set up now, where each setting is, and the ones Claude can change for the person (window or edge of the screen, text size, the icons in the Dock and the menu bar, the widgets, calendars and Reminders lists to hide). Use when the person asks how Outliner is set up, where a setting is, how to turn something on or off in Outliner, or asks for larger text, another widget or a calendar out of the way."
---

# Outliner's settings

The person can ask:
- Make the text in Outliner larger.
- Put Outliner in a window, or at the left edge of the screen.
- Hide the habits widget and show today's note.
- Leave the Birthdays calendar out of Today.
- Where do I choose what Claude may do?

## The tools

- list_outliner_settings: every setting with what it is now, whether it can be changed here, and a link to its page of Settings.
- update_outliner_settings: changes one or more of them in one call. With dry_run it only says what would change.

Changing a setting is free on every plan, as it is in the app. The answer says what each setting was and what it is now. undo_outliner_change takes it back with the id or the group from the answer.

## What can be changed

- show_as is window, left-edge or right-edge.
- text_size is normal or large.
- dock and menu_bar are on or off. One of the two icons stays on, so the person can always open Outliner.
- show_widget and hide_widget take next, today, people, habits, counters, daily, recent and notes, or the titles the app shows, such as Next Up.
- hide_calendar takes calendars by id or title. A hidden calendar leaves Today, Next Up and the event list, and search still finds its events.
- hide_list takes Reminders lists by id or title. Outliner stops reading a hidden list, so its reminders leave search too. Say that before you hide one.

## What only the person changes

Give the person the link that list_outliner_settings has for it, and say what to press there.

- Showing a hidden calendar or list again is in Settings › Apps.
- What Claude May Do and Keep Mac awake while plugged in are in Settings › Claude.
- Connected apps, permission to change them and Sync in the Background are in Settings › Apps.
- Outliner Pro is in Settings › Account.
- Share anonymous usage is in Settings › General.

## Examples

- "The text in Outliner is too small": call update_outliner_settings with text_size large, then say it can be undone.
- "Hide my Birthdays calendar in Outliner": call update_outliner_settings with hide_calendar Birthdays, and say that search still finds the birthdays.
- "Show my Groceries list in Outliner again": call list_outliner_settings and give the link of lists_hidden. The person turns the list on there.
- "Why is Reminders missing?": call list_connected_apple_apps, since that is about an app and not a setting.
