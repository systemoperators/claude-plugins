---
name: tinyphone-lost-phone
description: "A lost or stolen iPhone that Tinyphone manages: locking it with a message, making it ring, seeing where it is, unlocking it when found, or erasing it. Use when a phone is lost, left somewhere, stolen, or needs to ring to be found in the house."
---

# A lost phone

These need the phone to have Wireless Changes and the person to be one who manages the phones. Apple answers a phone's place and plays its sound only in Lost Mode, so Lost Mode comes first.

1. start_lost_mode asks first. Once they say yes, the phone locks with a message on its screen. Nothing on it is erased.
2. play_sound_on_phone makes it ring, to find it in the house or nearby.
3. get_phone_location gives the last place the phone said and a map link. It asks the phone again each time; call again after a minute for a newer place.
4. Found: stop_lost_mode, and the phone opens with its passcode again.

## when it is not coming back

erase_phone with set_up_again false erases everything on it and asks first. Erasing cannot be undone, and the phone can no longer be found after it. Offer it only when the person says the phone is gone for good.

## what to say

- say the phone shows Lost Mode on its own screen, so whoever holds it knows
- the place is the phone's own answer, with how close it is in metres; an old place says when it may be old
- a phone without Wireless Changes cannot be reached from here: Apple's Find My is the way, if it is on

A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.
