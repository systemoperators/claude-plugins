---
name: superclock-onboarding
description: "Set up Superclock: connect it, then check an iPhone (or, for timers, a Mac) is signed in. Use when the person first connects Superclock, asks what it can do, or a tool answers that no iPhone or Mac is signed in."
---

# Superclock onboarding

Call list_alarms. The first call connects Superclock: the person signs in on the Superclock page and allows it. Then say which alarms are there, or that there are none yet.

Alarms ring on the iPhone. A timer rings on an iPhone or a Mac. When a tool answers that no iPhone is signed in, alarms have nowhere to ring yet; when start_timer answers that no iPhone or Mac is, the timer has nowhere to ring. Tell them, in three steps:

1. get Superclock from the App Store, on the iPhone, or on the Mac for timers
2. sign in with the same Apple ID they used here: on the iPhone, Settings, Account, Sign in with Apple; on the Mac, Superclock, Settings, Account, Sign in with Apple
3. tell you when it is done, and ask again

remove_alarm, undo_change, stop_timer, remove_limit and remove_phone ask first. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

Follow superclock-alarms, superclock-timers, superclock-reminders, superclock-limits and superclock-calls for the work itself.
