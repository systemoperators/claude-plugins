---
name: tinyphone-focus-phone
description: "Turn your own iPhone, or an old one from a drawer, into a phone with fewer apps with Tinyphone: Essentials, Dumbphone or iPod, and another mode for a while when you need it. Use when someone wants a dumb phone, a focus phone, a quiet second phone, or fewer apps on their own iPhone."
---

# Your own phone with fewer apps

Pick by how quiet:
- Essentials: Phone, Messages, Maps, Notes, Calendar, the camera, Music, WhatsApp and Kindle; the browser on Approved Websites Only
- Dumbphone: Phone, Messages, Maps, the camera, Music and Clock. No browser, and nothing pings but people
- iPod: Music, Photos and the camera, and only the songs put on it

An old iPhone on iOS 18 or later can be the quiet second phone; the two-phone guide is at https://tinyphone.app/guides/two-phones.

## setting it up

On the Mac, once (tinyphone-setup walks it step by step): sign in to Tinyphone for Mac first so the phone gets Wireless Changes, choose Set Up an iPhone…, then under Who Will Use This iPhone? pick Me, With Fewer Apps, which starts from Essentials (Someone Else for Dumbphone or iPod), give the name, and plug the phone in with a USB cable. About 15 minutes; the phone is erased once.

## from the chat

- change_mode switches for good: Essentials on weekdays, Dumbphone for the weekend
- switch_mode_for_a_while puts another of the phone's modes on for 15 minutes, an hour or 3 hours, such as Full Phone to pay a bill in the bank's app, then goes back by itself
- a weekend or an evening that turns on by itself: tinyphone-schedules
- an app needed every day: add it on the phone's Apps page at tinyphone.app

## Apple's settings to offer

Offer these and change them only when the person says so, with change_mode_settings and change_setting_bundle (allowed false). tinyphone-settings lists every other setting.

- Web results in search (allowSpotlightInternetResults) off: search finds what is on the phone, not the web
- Apple News (allowNews) off: no Apple News
- Game Center (allowGameCenter) off: no Game Center
- Lock Screen Access turned off (a bundle): Control Center, notifications, widgets, Wallet and Siri while the phone is locked
- Apple Intelligence turned off (a bundle): Claude, Mail summaries, smart replies and Visual Intelligence summaries
- Siri turned off (a bundle): Siri, locked or not
- Autocorrect and Predictions turned off (a bundle): Predictions, swipe typing, spell check and Look Up

## what to tell them

- with Wireless Changes on, the person can undo a mode from the chat in seconds. For more distance, Turn Off Wireless Changes in Tinyphone for Mac: then every change waits for the Mac and the cable
- a determined adult with a computer can erase the phone back to normal; it holds for bad nights, not for someone set on getting out
- setup erases the phone once; app data and the Home Screen layout do not come back
