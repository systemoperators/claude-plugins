---
name: tinyphone-settings
description: "Find and change any of Apple's settings in a Tinyphone mode: AirDrop, the camera, age ratings for apps, films and books, Siri, Apple Intelligence, iCloud, accounts, the passcode, Bluetooth and Wi-Fi, updates, and the bundles of them. Use when the person asks to turn a phone feature off or on beyond its apps and websites, asks what a mode does to a setting, or asks whether Tinyphone can set something."
---

# Apple's settings in a Tinyphone mode

Each mode carries Apple's settings as well as its apps. Tinyphone can set 196 of them, in 17 groups. A setting's value comes from the first of four places that has it. In order: the mode itself, the apps the mode keeps (the App Store off, say), a bundle the mode turns off, and Apple's default.

## finding a setting

- get_mode_settings with words finds settings by what they do ("camera", "age rating", "AirDrop"); with group it lists one group; with neither it lists what differs from Apple's default
- the groups, and the file listing every setting in each:
  - Apps and the App Store (apps): references/apps.md
  - Messages, calls and people (people): references/people.md
  - Sharing and nearby devices (sharing): references/sharing.md
  - Age ratings and content (content): references/content.md
  - Safari and the web (web): references/web.md
  - Apple Intelligence (ai): references/ai.md
  - Siri, dictation and the keyboard (siri): references/siri.md
  - iCloud, accounts and passwords (icloud): references/icloud.md
  - Changes in Settings (settings): references/settings.md
  - Wi-Fi, cellular and VPN (network): references/network.md
  - Lock Screen and unlocking (lock): references/lock.md
  - Privacy and ads (privacy): references/privacy.md
  - Apple Watch, Mac and other devices (devices): references/devices.md
  - Games (games): references/games.md
  - Calculator and Math (math): references/math.md
  - Updates and security (updates): references/updates.md
  - School and company (work): references/work.md

## changing it

- change_mode_settings with Apple's names and the values, several at once: { "allowAirDrop": false, "ratingApps": 300 }
- null puts Apple's default back; a value Apple would refuse changes nothing, and the answer gives what Apple takes
- the apps a mode keeps are changed with add_app_to_mode and remove_app_from_mode, never as settings
- say back what changed and when the phone gets it, as the answer says

## bundles

Each of Tinyphone's bundles is named for what it allows, and turning one off turns all its settings off at once. change_setting_bundle with allowed false turns one off, and allowed true brings it back; a setting the mode sets itself stays over a bundle.

- Lock Screen Access: Control Center, notifications, widgets, Wallet and Siri while the phone is locked.
- Autocorrect and Predictions: Predictions, swipe typing, spell check and Look Up.
- Apple Intelligence: Claude, Mail summaries, smart replies and Visual Intelligence summaries.
- Siri: Siri, locked or not.
- Online Dictation and Translation: Dictation and translation can use Apple's servers.
- Apps Can Ask to Track: Apps may ask to track activity across other companies' apps and websites.
- Private Browsing and Clearing History: Safari's private tabs, and clearing what was visited.
- Simple Passcodes: A short or simple passcode like 1234 works. Off, the phone asks for six digits or more.
- Pairing, Erasing and eSIM Moves: Pairing with another computer, erasing from Settings, moving the eSIM, AutoFill without Face ID.
- Changes on the Phone: Passcode, accounts, erasing, computer pairing, eSIM, watch unpairing and app installs.
- Ways Around the Rules: VPN apps, iCloud Private Relay, setting the time by hand, apps from websites and other stores, App Clips, hiding and locking apps, another default browser.
- Updates Right Away: Updates install when Apple releases them, and notification settings can change.

## the phone's own settings

Besides a mode's settings, each phone has its own, the same in every mode. get_phone lists what is set; change_phone_settings changes them by these names, several at once: { "dataRoaming": false, "accessibility.textSize": 9 }. null clears one, so the phone keeps what it has. A phone takes them only over the air, with Wireless Changes on. The whole list is in references/phone.md.

## what no setting does

- Developer Mode: Apple has no setting for it. Only allowHostPairing, off, keeps the phone from pairing with any computer but the family's Mac
- who can call and text: Contacts Only is set on the phone itself, in Settings › Screen Time › Communication Limits
- retired by Apple before iOS 18, so no phone uses them: allowPhotoStream, allowVoiceDialing, forceITunesStorePasswordEntry, forceWiFiWhitelisting
