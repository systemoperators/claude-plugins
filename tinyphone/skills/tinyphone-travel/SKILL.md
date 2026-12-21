---
name: tinyphone-travel
description: "A Tinyphone phone away from home: roaming, schedules on the phone's own clock, apps and websites for the trip, changes with no Mac nearby, and a phone lost abroad. Use when someone travels with a phone Tinyphone manages, asks about roaming, time zones or a trip mode, or a kid goes away to camp or abroad."
---

# A phone away from home

## before leaving

- list_phones says how each phone takes a change. A phone that changes only on the Mac takes nothing until it is home and plugged in again: turn on Wireless Changes at the Mac, over the cable, before the trip (tinyphone-phone-not-changing says how)
- everything below needs Wireless Changes and the phone online, on Wi-Fi or mobile data

## roaming

change_phone_settings sets the phone's own settings, the same in every mode; get_phone lists what is set:
- dataRoaming false: the phone uses no mobile data abroad
- voiceRoaming false: no calls on another country's network
- personalHotspot false: no other device uses the phone's internet
- null clears one, so the phone keeps what it has

## the clock

A schedule keeps the phone's own clock: the phone tells Tinyphone its time zone, so a bedtime at 21:00 starts at 21:00 where the phone is. After a flight, check_phone_contents asks the phone again now. For a holiday, update_schedule with on false pauses the school schedule, and on true brings it back.

## apps and websites for the trip

- add_app_to_mode for an app the trip needs (an airline, a translator), remove_app_from_mode on the way home
- add_allowed_website for a website, while the browser is on listed websites only
- a Travel mode of their own holds all of it (tinyphone-own-mode): change_mode puts it on, and back again at home
- switch_mode_for_a_while gives Full Phone for 15 minutes, an hour or 3 hours, to buy a ticket or check in

## a phone that leaves your hand

- the bundle Pairing, Erasing and eSIM Moves: change_setting_bundle with allowed false turns off pairing with another computer, erasing from Settings, moving the eSIM and AutoFill without Face ID. Offer it for border crossings and festivals
- lost or stolen: tinyphone-lost-phone, which reaches the phone wherever it is online
