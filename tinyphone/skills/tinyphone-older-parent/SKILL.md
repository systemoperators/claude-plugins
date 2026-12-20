---
name: tinyphone-older-parent
description: "Set up an iPhone for a parent or grandparent who finds the iPhone hard, with Tinyphone: a few apps laid out plainly, no browser for scam links, nothing to install by accident, changed from far away. Use when someone asks about a simpler iPhone for an older parent, big tiles or larger text, or adding someone to a grandparent's phone."
---

# An iPhone for a parent or grandparent

Start from Easy: Phone, Messages, FaceTime, Photos, the camera, Maps and WhatsApp. No browser for scam links to open in and no App Store, so nothing gets installed by accident. It can be the iPhone they already have.

## setting it up

On the Mac, once (tinyphone-setup walks it step by step): sign in to Tinyphone for Mac first so the phone gets Wireless Changes, choose Set Up an iPhone…, then under Who Will Use This iPhone? pick An Older Parent, which starts from Easy, give the name, and plug the phone in with a USB cable. About 15 minutes; the phone is erased once.

## on the phone itself, once

Apple keeps these on the phone; no app or Mac can set them, so Tinyphone for Mac lists the steps:
- big tiles: Settings › Accessibility › Assistive Access
- larger and bold text: Settings › Accessibility › Display & Text Size
- only family can call: Settings › Screen Time › Communication Limits › Contacts Only

## from far away, from the chat

- with Wireless Changes a change reaches the phone in seconds, so nobody drives over; without it, the next time the phone is plugged into the Mac
- list_phones says when the phone was last seen
- add_contact puts a new grandchild or the doctor in their contacts; remove_contact asks first
- list_requests shows when the phone asks for help; respond_to_request yes marks it seen, then call them
- get_phone shows what the phone keeps now and what changed lately, with who changed it

## Apple's settings to offer

Offer these and change them only when the person says so, with change_mode_settings and change_setting_bundle (allowed false). tinyphone-settings lists every other setting.

- Accounts (allowAccountModification) off: no account removed or changed by mistake
- Clock set automatically (forceAutomaticDateAndTime) on: the clock stays right
- Notification settings (allowNotificationsModification) off: notifications stay as they were set
- Updates Right Away turned off (a bundle): Updates install when Apple releases them, and notification settings can change

## what to tell them

- setup erases the phone once; photos, contacts and messages in iCloud come back after they sign in, app data such as WhatsApp chats does not
- a Mac is needed for the setup
- Tinyphone never reads messages or photos, and never where someone is, except a lost phone put in Lost Mode, which says so on its own screen.
