---
name: superclock-reminders
description: Set reminders that ring on the person's iPhone until they stop them, with Superclock, and a phone call for one if they want. Use when the person asks to be reminded to do something at a time (take the bins out, call the bank, water the plants), a reminder that keeps ringing until it is done, or a reminder that phones them.
---

# Superclock reminders

Apple's reminders are notifications, easy to miss on a silent iPhone. A reminder in Superclock is an alarm named for the thing to do: it rings, and rings again until they stop it.

## setting one

- add_alarm with label as the thing to do, in their words ("Take the bins out"), and a time with a date or weekdays
- to ring until it is done, give againEveryMinutes and times: every 10 minutes, up to 6 times, unless they say otherwise. Stopping it on the iPhone is done
- a reminder that phones them: callAfterMinutes 0 and callPurpose reminder; on the call, 1 is done and 2 calls again in 10 minutes. superclock-calls has how a number is added
- say back what you set, the day in words, and how often it rings again

## changing

- list_alarms finds one by its name; change_alarm changes only what they asked; remove_alarm removes one, and asks first
- a reminder made in Superclock from Apple Reminders rings until they tick it off there; that kind is made in the app, not here

## asking first

remove_alarm asks first. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

## feedback

send_feedback, when they ask to tell the people who make Superclock something, or a tool could not do what they asked: a sentence or two about Superclock, never the conversation or anything personal.
