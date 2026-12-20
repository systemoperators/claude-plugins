---
name: tinyphone-young-kid
description: "Set up and run a young child's first iPhone with Tinyphone: calls and texts to family, the camera, maps and school apps, with no browser and no App Store. Use when a parent asks how to give a young child an iPhone, which mode suits a child, how to add family the child can call, or what to do when the child asks for more time."
---

# A young child's first iPhone

Start from Kid: Phone, Messages, Maps, Calendar, Notes, the camera, Duolingo and Google Classroom. No browser and no App Store, so nothing new gets on the phone. An old iPhone on iOS 18 or later works.

## setting it up

On the Mac, once (tinyphone-setup walks it step by step): sign in to Tinyphone for Mac first so the phone gets Wireless Changes, choose Set Up an iPhone…, then under Who Will Use This iPhone? pick A Child, which starts from Kid, give the name, and plug the phone in with a USB cable. About 15 minutes; the phone is erased once. The name becomes the phone's ("Maya's iPhone").

## after setup, from the chat

- add_contact adds the family, a name with a number or an email
- only those people calling and texting is set on the phone itself, Settings › Screen Time › Communication Limits › Contacts Only: Apple lets no app set it
- list_requests shows when the child asks for more time; respond_to_request with the parent's own yes or no. Yes gives Full Phone for the 15 minutes or the hour asked, then the phone goes back by itself
- switch_mode_for_a_while puts another of the phone's modes on for 15 minutes, an hour or 3 hours
- school hours: tinyphone-schedules
- another app, such as FaceTime or a school app: add_app_to_mode, by its App Store name; remove_app_from_mode takes one away again
- a website for school: change_web_access with approved_sites, then add_allowed_website for each

## Apple's settings to offer

Offer these and change them only when the person says so, with change_mode_settings and change_setting_bundle (allowed false). tinyphone-settings lists every other setting.

- Highest app age rating (ratingApps) 200 (9+): apps rated 9+ at most, for example
- Explicit music, podcasts and films (allowExplicitContent) off: nothing marked explicit in music, podcasts or films
- In-app purchases (allowInAppPurchases) off: nothing bought inside an app
- AirDrop (allowAirDrop) off: no photos from strangers nearby
- Adding Game Center friends (allowAddingGameCenterFriends) off: no new friends in games
- Lock Screen Access turned off (a bundle): Control Center, notifications, widgets, Wallet and Siri while the phone is locked
- Apple Intelligence turned off (a bundle): Claude, Mail summaries, smart replies and Visual Intelligence summaries
- Changes on the Phone turned off (a bundle): Passcode, accounts, erasing, computer pairing, eSIM, watch unpairing and app installs
- Ways Around the Rules turned off (a bundle): VPN apps, iCloud Private Relay, setting the time by hand, apps from websites and other stores, App Clips, hiding and locking apps, another default browser

## what to tell them

- the child cannot undo it from the phone; the way out is a full erase from a computer, which the parent would notice
- setup erases the phone once, and needs a Mac; app data and the Home Screen layout do not come back
- Tinyphone never reads messages or photos, and never where someone is, except a lost phone put in Lost Mode, which says so on its own screen.
