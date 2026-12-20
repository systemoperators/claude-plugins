---
name: tinyphone-work-phone
description: "Set up work iPhones and iPads with Tinyphone: staff phones with only the apps the job needs, the office in every phone's contacts, a work mode in working hours, changed from anywhere. Use when someone asks about phones for staff, a company phone, or running several work devices on one account."
---

# Phones and iPads for work

A work mode keeps the apps the job needs. On the phone's Apps and Rules pages at tinyphone.app: the work apps, the App Store off, the browser off or on Approved Websites Only, and notifications from people only. A till or a front desk iPad in one app: tinyphone-one-app-device.

## setting it up

On the Mac, once (tinyphone-setup walks it step by step): sign in to Tinyphone for Mac first so the phone gets Wireless Changes, choose Set Up an iPhone…, then under Who Will Use This iPhone? pick Someone Else, then the mode closest to the job, give the name, and plug the phone in with a USB cable. About 15 minutes; the phone is erased once. Each device is set up the same way, and each joins the same account.

## from the chat

- list_phones shows every device, its mode and how it takes a change; give words to find one ("front desk")
- add_contact puts the office, the manager or the next shift in a phone's contacts; remove_contact asks first
- change_mode for a lasting change; switch_mode_for_a_while opens a phone up for 15 minutes, an hour or 3 hours
- list_requests shows a phone asking for more time; respond_to_request with the manager's answer
- working hours: tinyphone-schedules
- owners and managers change every phone; a member changes only the phones that are theirs. Each change shows in the phone's History with who made it

## Apple's settings to offer

Offer these and change them only when the person says so, with change_mode_settings and change_setting_bundle (allowed false). tinyphone-settings lists every other setting.

- iCloud Drive and app data (allowCloudDocumentSync) off: documents stay out of personal iCloud Drive
- Encrypted backups (forceEncryptedBackup) on: backups are encrypted
- AirDrop as personal (forceAirDropUnmanaged) on: work apps share nothing by AirDrop
- Company files into personal apps (allowOpenFromManagedToUnmanaged) off: work documents open only in work apps
- Pairing, Erasing and eSIM Moves turned off (a bundle): Pairing with another computer, erasing from Settings, moving the eSIM, AutoFill without Face ID
- Updates Right Away turned off (a bundle): Updates install when Apple releases them, and notification settings can change

## what to tell them

- each device is set up once from a Mac with a cable, and that erases it once; devices are not enrolled through Apple Business Manager at first start yet
- who may call a phone is set on the phone itself, in Screen Time
- Tinyphone never reads messages or photos, and never where someone is, except a lost phone put in Lost Mode, which says so on its own screen.
