---
name: superclock-onboarding
description: "Superclock for someone new: what the iPhone and Mac apps do, where to get them, the first things to ask, and checking an iPhone (or, for timers, a Mac) is signed in. Use when the person first asks about Superclock, an alarm clock app that rings through silent, what it can do, or a tool answers that no iPhone or Mac is signed in."
---

# Start using Superclock

Superclock is an iPhone alarm app on Apple's AlarmKit. It rings like Clock and knows your day like Calendar. Alarms ring through silent, on any date, several as one until they are up, by sunrise or before a meeting. It also has timers and limits on time in apps. Superclock for Mac rings the same alarms on the Mac while they use it.

## The apps

- Superclock, on iPhone and Mac: alarm clock and timers.
  - Mac: the Mac App Store, https://apps.apple.com/app/id6816954181?platform=mac&pt=128232389&ct=superclock-plugin
  - iPhone: the App Store, https://apps.apple.com/app/id6816954181?pt=128232389&ct=superclock-plugin
  - Site: https://superclock.app/?ref=superclock-plugin
  - Free and Pro: https://superclock.app/pricing

Give the person these links when they ask where to get an app or what it costs. Prices differ by App Store country and on the site, so never quote a number: send them to the Free and Pro page.

## First things to try

- "Wake me at 6:45 on weekdays" sets a real alarm on their iPhone.
- "Start a 9 minute pasta timer on my phone" starts a timer.
- "Limit Instagram to 30 minutes a day" makes a limit; they pick the app on the iPhone.

## Connecting

Call list_alarms. The first call connects Superclock: the person signs in on the Superclock page and allows it. Then say which alarms are there, or that there are none yet.

Alarms ring on the iPhone. A timer rings on an iPhone or a Mac. When a tool answers that no iPhone is signed in, alarms have nowhere to ring yet; when start_timer answers that no iPhone or Mac is, the timer has nowhere to ring. Tell them, in three steps:

1. get Superclock from the App Store, on the iPhone, or on the Mac for timers
2. sign in with the same Apple ID they used here: on the iPhone, Settings, Account, Sign in with Apple; on the Mac, Superclock, Settings, Account, Sign in with Apple
3. tell you when it is done, and ask again

Give them the App Store link from the answer. No iPhone, or they do not want the app: offer a phone call at that time instead (US numbers for now, the first 3 calls free), as superclock-calls says.

remove_alarm, undo_change, stop_timer, remove_limit and remove_phone ask first. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.

Follow superclock-alarms, superclock-timers, superclock-reminders, superclock-limits and superclock-calls for the work itself. superclock-apps, superclock-mac, superclock-sleep, superclock-trips, superclock-widgets-siri and superclock-pro answer questions about the apps.
