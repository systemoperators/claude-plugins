---
name: tinyphone-phone-not-changing
description: "A Tinyphone phone that does not take a change: Wireless Changes off, a phone not connected yet, one that is off or offline, or a schedule holding it. Use when a change made here or on tinyphone.app has not reached the phone, a phone changes only on the Mac, or it was last seen long ago."
---

# A phone that does not take a change

Start with list_phones: for each phone it says how it takes a change, the mode it is in and why, and when it was last seen. Then find which of these it is.

## it changes only on the Mac

Wireless Changes is off, so a change waits for the next time the phone is plugged into the family's Mac. To turn it on: plug the phone into the Mac, and in Tinyphone for Mac, signed in, choose the phone, then Turn On Wireless Changes. Someone may have turned it off on purpose, for a phone that should change only at the Mac; ask before suggesting it.

## it has not connected yet

Wireless Changes is on, but the phone has not joined: on the phone, tap Wireless Changes on the Home Screen, then Install in Settings.

## it was last seen a while ago

The phone is off, out of battery or without internet. A change waits and reaches it within seconds once it is back online. iPhones also restart by themselves after 3 days unused; for a phone that stays at home and must stay connected, change_three_day_restart with on false stops that.

## the change is there, but something else holds the phone

- a schedule: change_mode while a schedule holds the phone puts the mode on when the schedule ends. list_phones names the schedule
- a mode for a while: the phone goes back to its own mode by itself when the time is up
- list_phone_changes shows whether the change was made, who made it and from where

## what Tinyphone shows looks old

check_phone_contents asks the phone again for its apps, settings and security; get_phone shows the answer a minute later.

## still stuck

- a phone erased back to normal from a computer is no longer managed, and its last seen stops moving: it is set up again on the Mac (tinyphone-setup)
- if nothing here explains it, send_feedback with what failed and the tool, never anything personal
