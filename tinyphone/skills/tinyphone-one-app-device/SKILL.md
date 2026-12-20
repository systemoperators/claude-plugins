---
name: tinyphone-one-app-device
description: "Give an iPad or an old iPhone one job with Tinyphone: one app full screen with Kiosk (a till, a check-in screen, a photo frame, the shop's music), or a music player with iPod. Use when someone asks about kiosk mode, locking an iPad to one app, a shared iPad on a counter, or an old iPhone as a music player."
---

# One app on an iPad or an old iPhone

- Kiosk keeps the device in one app, full screen, with no Home Screen and no way out from the device itself. It starts with Music; the one app is chosen on the device's Apps page at tinyphone.app (The One App) or in Tinyphone for Mac
- iPod keeps Music, Photos and the camera, and only the songs put on it: Apple Music's streaming is off

## setting it up

On the Mac, once (tinyphone-setup walks it step by step): sign in to Tinyphone for Mac first so the phone gets Wireless Changes, choose Set Up an iPhone…, then under Who Will Use This iPhone? pick Someone Else, then Kiosk or iPod, give the name, and plug the phone in with a USB cable. About 15 minutes; the phone is erased once. An iPad is set up the same way.

The one app is installed first: on the Apps page, an app not on the device yet is installed while it has Full Phone for a while.

## from the chat

- change_mode to Kiosk locks it to its app; change_mode to Full Phone or another mode undoes it
- switch_mode_for_a_while gives Full Phone for 15 minutes, an hour or 3 hours, then Kiosk comes back by itself
- get_phone shows the app it keeps and its modes; list_phones when it was last seen

## Apple's settings to offer

Offer these and change them only when the person says so, with change_mode_settings and change_setting_bundle (allowed false). tinyphone-settings lists every other setting.

- AirDrop (allowAirDrop) off: nothing arrives from nearby
- Screenshots and screen recording (allowScreenShot) off: no screenshots or screen recordings
- Notification settings (allowNotificationsModification) off: notifications stay as they were set
- Lock Screen Access turned off (a bundle): Control Center, notifications, widgets, Wallet and Siri while the phone is locked
- Siri turned off (a bundle): Siri, locked or not
- Changes on the Phone turned off (a bundle): Passcode, accounts, erasing, computer pairing, eSIM, watch unpairing and app installs
- Ways Around the Rules turned off (a bundle): VPN apps, iCloud Private Relay, setting the time by hand, apps from websites and other stores, App Clips, hiding and locking apps, another default browser

## what to tell them

- the way out is the Mac over the cable, or tinyphone.app, the iPhone app and here once the device has Wireless Changes
- each device is set up once from a Mac with a cable, and that erases it once
