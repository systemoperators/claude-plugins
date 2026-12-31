---
name: outliner-settings
description: "Outliner's own settings: how it is set up now, where each setting is, and the ones Claude can change for the person (window or edge of the screen, text size, the icons in the Dock and the menu bar, the widgets, calendars and Reminders lists to hide, search by meaning). Use when the person asks how Outliner is set up, where a setting is, how to turn something on or off in Outliner, or asks for larger text, another widget or a calendar out of the way."
---

# Outliner's settings

The person can ask:
- Make the text in Outliner larger.
- Put Outliner in a window, or at the left edge of the screen.
- Hide the habits widget and show today's note.
- Leave the Birthdays calendar out of Today.
- Where do I choose what Claude may do?
- Is Outliner still reading my mail, and how much space does it take?

## The tools

- list_outliner_settings: every setting with what it is now, whether it can be changed here, and a link to its page of Settings.
- list_connected_apple_apps: how Outliner stands now. It has the apps, what is still being read, search by meaning, the space Outliner takes and every setting in one answer.
- update_outliner_settings: changes one or more of them in one call. With dry_run it only says what would change.

Changing a setting is free on every plan, as it is in the app. The answer says what each setting was and what it is now. undo_outliner_change takes it back with the id or the group from the answer.

## What can be changed

- show_as is window, left-edge or right-edge.
- text_size is normal or large.
- dock and menu_bar are on or off. One of the two icons stays on, so the person can always open Outliner.
- show_widget and hide_widget take next, today, people, habits, counters, daily, recent and notes, or the titles the app shows, such as Next Up.
- hide_calendar takes calendars by id or title. A hidden calendar leaves Today, Next Up and the event list, and search still finds its events.
- hide_list takes Reminders lists by id or title. Outliner stops reading a hidden list, so its reminders leave search too. Say that before you hide one.

- search_by_meaning is on or off. It finds things without their exact words and runs on the Mac.

## Search by meaning and what is still being read

- Read search_by_meaning in list_connected_apple_apps. Its state is off, no_model, downloading, waiting, reading, paused or on. A Mac that does not send it has an Outliner older than 1.23, where the person turns it on in Settings › General.
- When suggest is true and the person looks for something without its exact words, offer it one time. Say the size of the download, which is download_mb, and turn it on after they agree.
- When suggest is false, do not offer it. The person said no before, or the Mac has no room for it.
- may_be_missing says what a search can miss now. Tell the person when a search found little.
- Turning it off keeps the downloaded model on the Mac.

## What only the person changes

Give the person the link that list_outliner_settings has for it, and say what to press there.

- Showing a hidden calendar or list again is in Settings › Apps.
- What Claude May Do and the switch that stops the Mac from going to sleep are in Settings › Claude.
- Connected apps, permission to change them and Sync in the Background are in Settings › Apps.
- Outliner Pro is in Settings › Account.
- Share anonymous usage is in Settings › General.

## Examples

- "The text in Outliner is too small": call update_outliner_settings with text_size large, then say it can be undone.
- "Hide my Birthdays calendar in Outliner": call update_outliner_settings with hide_calendar Birthdays, and say that search still finds the birthdays.
- "Show my Groceries list in Outliner again": call list_outliner_settings and give the link of lists_hidden. The person turns the list on there.
- "Is everything read yet?": call list_connected_apple_apps. Say what may_be_missing says, or that everything is read when it is empty.
- "Why is Reminders missing?": call list_connected_apple_apps, since that is about an app and not a setting.
