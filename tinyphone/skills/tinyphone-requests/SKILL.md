---
name: tinyphone-requests
description: "Requests from a phone in Tinyphone: more time, an app or help, and how each is answered. Use when the person asks whether a phone is asking for something, wants to say yes or no to more time or an app, or asks how a phone asks."
---

# Requests from a phone

A phone with Wireless Changes can ask the people who manage it for something: more time (15 minutes or an hour, with a few words why), an app by its name, or help. The phone never changes its own mode; a request waits until someone answers it.

## seeing them

- list_requests shows every request that waits, with the phone, what was asked and when; give the phone for one phone's
- list_phones says how many wait on each phone
- say each one back in a line ("Maya asks for an hour more, since 16:10") and ask what to answer. Never answer for the person, and never answer several at once without their word on each

## answering

- more time: respond_to_request yes puts Full Phone on for the 15 minutes or the hour asked, then the phone goes back by itself, even while a schedule holds it. No tells the phone
- an app: the yes is adding the app on the phone's Apps page at tinyphone.app; adding it there answers the request. An app not on the phone yet is installed while the phone has Full Phone for a while. respond_to_request yes cannot add an app; respond_to_request no says no
- help: respond_to_request yes marks it seen; then call them
- the phone shows the answer on its own screen; a request answered on tinyphone.app or by someone else is no longer listed

## who answers

Owners and managers answer any phone's requests; a member answers only for the phones that are theirs. list_family_members shows who is who.

## a lasting answer

When the same request keeps coming, offer a lasting change instead: add_app_to_mode for an app needed every day, change_mode for another mode, or a schedule (tinyphone-schedules). The request still waits until it is answered.
