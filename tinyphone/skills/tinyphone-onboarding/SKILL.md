---
name: tinyphone-onboarding
description: "Tinyphone for someone new: an iPhone that keeps only the apps they pick, on their own phone or a kid's or a parent's; where to get the iPhone app, the family's phones, and setting one up when there are none. Use when the person first connects Tinyphone, asks what it can do or where to get it, or has no phones in it yet."
---

# Tinyphone onboarding

Tinyphone makes an iPhone keep only the apps the person picks. Two ways:

- Their own iPhone, in a minute, with the Tinyphone app and no account: a mode pauses every other app with Apple's Screen Time (tinyphone-own-iphone).
- A kid's or a parent's iPhone, set up once with a Mac and a cable, so the apps not picked are gone and the phone cannot undo it. After that it changes from anywhere, here too.

## The apps

- Tinyphone for iPhone and Tinyphone for Mac are not out yet: https://tinyphone.app/?ref=tinyphone-plugin gets the downloads the day they are. Never link a store page; there is none yet.
- Free and Plus: https://tinyphone.app/pricing. Give the person that page when they ask what it costs, never a number: prices differ by country.

Free covers the iPhone app and one phone from a Mac. Plus is one payment, never a subscription: any number of phones, the person's own modes, changes from anywhere (here too), schedules and the phones' requests. Everything shipped is free while Tinyphone is in early access, until there is a way to pay.

## First things to try

- "What mode is Maya's phone in?"
- "Put Maya's phone in Dumbphone mode for an hour"
- "Let Maya open wikipedia.org"

## Connecting

Call list_phones. The first call connects Tinyphone: the person signs in on the Tinyphone page, with the same account as their Tinyphone apps, and allows it. Then say which phones there are and the mode each is in.

When there are no phones yet, the family has not set one up from a Mac. Offer to walk them through it (the tinyphone-setup skill), one step at a time.

When a phone answers that it changes only when plugged into the Mac, a change waits for the next time it is plugged in. To change it from anywhere, it needs Wireless Changes: plug the phone into the Mac, and in Tinyphone for Mac, signed in, choose the phone, then Turn On Wireless Changes. A phone set up while Tinyphone for Mac is signed in has it on already.

Removing a contact asks first. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

Follow tinyphone-phones for the work itself, and tinyphone-settings for any of Apple's settings in a mode. Then the skill for the case:

- a kind of person or place: tinyphone-young-kid, tinyphone-teen, tinyphone-older-parent, tinyphone-focus-phone (their own phone), tinyphone-one-app-device (Kiosk, iPod), tinyphone-work-phone
- school hours, nights and weekends: tinyphone-schedules; a mode of their own: tinyphone-own-mode
- what a phone asked for: tinyphone-requests
- a second parent or a grandparent managing the phones: tinyphone-family-members
- a new or replacement phone: tinyphone-new-phone; a phone away from home: tinyphone-travel
- a change that has not reached a phone: tinyphone-phone-not-changing; a lost phone: tinyphone-lost-phone
- the app itself: tinyphone-own-iphone (their own phone with no Mac), tinyphone-compare (Screen Time, Gabb, Light Phone and others), tinyphone-guided-access
