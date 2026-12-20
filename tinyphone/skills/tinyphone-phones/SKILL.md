---
name: tinyphone-phones
description: "See and change a family's iPhones with Tinyphone: their modes, modes of their own, what each mode allows (apps, websites, the App Store, notifications, links, and any of Apple's settings), schedules, requests, contacts, changes, the phone itself and the family. Use when the person asks what a phone has or what changed on it, wants a mode on for good or for a while, a mode of their own, an app or website allowed or taken away, a schedule made or changed, a request answered, a phone locked, restarted, turned off, updated or erased, a change undone, or someone invited to manage the phones."
---

# Tinyphone phones

Tinyphone gives each iPhone in a family only the apps chosen for it. A phone is in one mode at a time (Kid, Essentials, Dumbphone, iPod, Easy, Kiosk, Full Phone, or one the family made); the mode's apps stay and everything else is hidden.

## seeing the phones

- list_phones shows every phone with its mode, how it takes a change and what waits on it; give words to find one by name ("Maya's phone")
- get_phone shows one phone: which apps stay, the browser, the App Store, who can call, its contacts, schedules and its last changes
- list_requests shows what a phone asked for (an app, more time); answer only as the person says with respond_to_request

## changing a phone

- change_mode puts a mode on: one the phone has, or one of Tinyphone's it does not have yet, made and put on
- switch_mode_for_a_while puts another mode on for 15 minutes, an hour or 3 hours, then the phone goes back by itself
- add_contact adds someone the phone can call or text; remove_contact takes someone off, and asks first
- create_mode makes a mode of the person's own with their name, from a ready-made mode or a copy of one of the phone's; change_mode_name and delete_mode (asks first). tinyphone-own-mode walks it

## what a mode allows

- get_mode shows one mode in full: its apps, the browser (off, only listed websites, or open) and the websites, the App Store, notifications, the website links on the Home Screen
- add_app_to_mode lets the phone have an app in a mode, by its App Store name; remove_app_from_mode hides one (its data stays on the phone). Settings stays on every phone
- change_web_access turns the browser off, limits it to listed websites, or opens it; add_allowed_website and remove_allowed_website change the list
- change_app_store_access hides or brings back the App Store; change_notifications mutes or unmutes notifications
- add_home_screen_link and remove_home_screen_link put a website on the Home Screen as an icon, or take it off
- each of these changes the mode the phone is in now unless a mode is named; a mode that is not on gets it the next time it is on
- who can call is set on the phone itself, in Settings › Screen Time › Communication Limits: no app can set it. Say so

## Apple's settings in a mode

- get_mode_settings shows any of Apple's settings in a mode (AirDrop, the camera, age ratings, Siri, Apple Intelligence, iCloud, the passcode, updates). Each comes with its value and where that comes from: set in the mode, the apps it keeps, a bundle, or Apple's default. Give group or words to find one; with neither it shows only what differs from Apple's default
- change_mode_settings sets them by Apple's names, several at once; null puts Apple's default back. A value Apple would refuse changes nothing and the answer gives Apple's range
- change_setting_bundle allows or turns off one of Tinyphone's bundles (Lock Screen Access, Apple Intelligence, Simple Passcodes and the others). Each is named for what it allows, so allowed false turns its settings off; a setting the mode sets itself stays over a bundle
- tinyphone-settings lists every setting by group, with what it takes
- change_phone_settings sets the phone's own settings, the same in every mode. They include roaming, Personal Hotspot, Bluetooth, its name and time zone, text size, default apps, encrypted DNS, calendars and Google accounts. get_phone lists what is set; null clears one. A phone takes these only over the air, with Wireless Changes on

## schedules, history and the phone itself

- create_schedule, update_schedule (on false pauses one) and delete_schedule (asks first): tinyphone-schedules says how
- list_phone_changes shows what changed, who changed it and from where; undo_phone_change undoes one marked undoable
- lock_phone locks the screen now; restart_phone, shut_down_phone and update_phone_ios ask first; check_for_ios_updates says which updates the phone can take
- a lost phone: start_lost_mode (asks first), then play_sound_on_phone and get_phone_location; stop_lost_mode when it is found. tinyphone-lost-phone walks it
- remove_screen_time_passcode removes a Screen Time passcode someone set on the phone; remove_phone_passcode removes a forgotten passcode; both ask first
- change_three_day_restart with on false stops the restart iPhones do after 3 days unused, for a phone that stays home; check_phone_contents asks the phone again what it holds
- erase_phone erases everything, then the phone comes back managed or is left empty; it asks first
- only the people who manage the phones may restart, turn off, update, use Lost Mode, clear a passcode or erase
- list_family_members shows who is in the family; invite_family_member asks first, then gives a join link the person sends themselves

## saying it back

- most changes need Wireless Changes on that phone; for any other phone the answer says how to turn it on: say that
- say back what changed and when the phone gets it: a phone with Wireless Changes within seconds, any other the next time it is plugged into the family's Mac
- send_feedback, when they ask to tell the people who make Tinyphone something, or a tool could not do what they asked: a sentence or two, never the conversation or anything personal

A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.
