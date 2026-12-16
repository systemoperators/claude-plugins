---
name: tinyphone-phones
description: "See and change a family's iPhones with Tinyphone: their modes, apps, requests and contacts. Use when the person asks what mode a phone is in or what it has, wants to put a mode on for good or for a while, answer what a phone asked for, or add or remove someone a phone can call."
---

# Tinyphone phones

Tinyphone gives each iPhone in a family only the apps chosen for it. A phone is in one mode at a time (Kid, Essentials, Dumbphone, iPod, Easy, Kiosk, Full Phone, or one the family made); the mode's apps stay and everything else is hidden.

## seeing the phones

- list_phones shows every phone with its mode, how it takes a change and what waits on it; give words to find one by name ("Maya's phone")
- get_phone shows one phone: which apps stay, the browser, the App Store, who can call, its contacts, schedules and its last changes
- list_requests shows what a phone asked for (an app, more time); answer only as the person says with respond_to_request

## changing a phone

- change_mode puts a mode on: one the phone has, or one of Tinyphone's it does not have yet, made and put on
- switch_mode_for_a_while puts another mode on for 15 minutes, an hour or 3 hours, then the phone goes back by itself
- add_contact adds someone the phone can call or text; remove_contact takes someone off, and asks first
- switch_mode_for_a_while and add_contact need Wireless Changes on that phone; for any other phone the answer says how to turn it on: say that
- say back what changed and when the phone gets it: a phone with Wireless Changes within seconds, any other the next time it is plugged into the family's Mac
- send_feedback, when they ask to tell the people who make Tinyphone something, or a tool could not do what they asked: a sentence or two, never the conversation or anything personal

A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.
