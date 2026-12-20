---
name: tinyphone-own-mode
description: "Make a mode of your own on a phone with Tinyphone, with its own name and just the apps, websites and Apple settings wanted: Exams, Weekend, Homework, Travel. Use when none of the ready-made modes fits, when the person wants a copy of a mode to change, or to rename or delete a mode."
---

# A mode of your own

The ready-made modes (Kid, Essentials, Dumbphone, iPod, Easy, Kiosk, Full Phone) are starting points. A mode of the person's own has their name and holds what they choose.

## making it

1. Pick where it starts: the ready-made mode closest to what they want, or one of the phone's own modes to copy (get_phone lists them). When nothing is close, Full Phone allows everything, and they take away from there.
2. create_mode with the phone, the name and start. It is made on the phone, not put on. The same name again answers the mode already made.
3. Change it, naming the new mode in each call:
   - apps: add_app_to_mode and remove_app_from_mode, by the app's name
   - the browser: change_web_access, then add_allowed_website for each website
   - the App Store, notifications and Home Screen links: change_app_store_access, change_notifications, add_home_screen_link
   - Apple's settings: get_mode_settings with words to find one, change_mode_settings to set it, change_setting_bundle for a bundle; tinyphone-settings lists them all
4. Read it back with get_mode and say what it holds in a few lines.
5. Put it on: change_mode for good, switch_mode_for_a_while for a while, or a schedule (tinyphone-schedules).

## an example

Exams for Maya: create_mode from Dumbphone named Exams; add_app_to_mode Calculator and Google Classroom; change_web_access approved_sites with the school's website; change_setting_bundle Apple Intelligence allowed false; then a schedule on weekdays from 16:00 to 18:00.

## later

- change_mode_name gives one of the phone's own modes a new name; a ready-made mode keeps its name, so make one from it instead
- delete_mode asks first. The mode on now, one a schedule turns on and the phone's only mode stay; the answer says what to change first
- the wallpaper and the Home Screen's layout are set on the phone's page at tinyphone.app or in Tinyphone for Mac

A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.
