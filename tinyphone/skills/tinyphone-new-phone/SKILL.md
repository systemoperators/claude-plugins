---
name: tinyphone-new-phone
description: "A new or replacement iPhone in Tinyphone: setting up the new one, carrying a phone's own modes, contacts and schedules across, and the old phone handed down, erased or sold. Use when someone gets a new iPhone, replaces a broken or lost one, moves a kid to another phone, or wants to give away a phone Tinyphone manages."
---

# A new or replacement phone

Each phone is set up once on a Mac, and a new phone is a phone of its own: it does not take the old one's place by itself. What belonged to the old phone is carried across from here.

## the new phone

- set it up with Tinyphone for Mac over a cable, signed in so it gets Wireless Changes (tinyphone-setup). Setup erases it once; eSIMs stay, and photos, contacts, notes and messages in iCloud come back after sign-in. App data and the Home Screen layout do not
- list_phones afterwards shows it with its mode

## carrying things across

The old phone's own modes, its contacts and its schedules belong to that phone. Offer to copy them, then go one at a time:

1. get_phone on the old phone gives its modes, contacts and schedules; get_mode and get_mode_settings give what each mode of its own holds
2. on the new phone, create_mode with the same name, then the same apps, websites and settings: add_app_to_mode, change_web_access, add_allowed_website, change_mode_settings (tinyphone-own-mode)
3. add_contact for each contact, and create_schedule for each schedule
4. change_mode to the mode the old phone was in, then read the new phone back with get_phone
5. the wallpaper and the Home Screen's layout are set on the phone's page at tinyphone.app or in Tinyphone for Mac

## the old phone

- handed down: change_mode to what the next person needs (tinyphone-young-kid for a young child), and remove_contact for the people they will not call. change_phone_settings gives it a new name, the one it shows in Settings, AirDrop and Find My
- started over for someone else: erase_phone with set_up_again true erases it and brings it back managed over Wi-Fi, with no cable
- sold or given away: erase_phone with set_up_again false leaves it empty. Erasing asks first and cannot be undone
- both need Wireless Changes; without it, the Mac that set the phone up erases it over the cable
- lost or stolen: tinyphone-lost-phone first

A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.
