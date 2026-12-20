# Superclock

Superclock is an iPhone alarm app on Apple's AlarmKit. It rings like Clock and knows your day like Calendar.

Ask Claude to set or move an alarm, and it is on your iPhone in seconds, with Undo. Set an alarm for any date, name it, move it, pause it or remove it, start a timer on your phone, and limit your time in apps. Every change says who made it, removing an alarm always asks you first, and a notification with Undo tells you when an assistant changed one.

It needs the Superclock app on your iPhone: sign in with Apple in Settings under Account, then connect here with the same Apple ID. Your alarms stay on your phone, and you choose which kinds of alarms go up, with a switch for each in Settings under Account.

A limit made here counts once you pick its apps in Superclock on your iPhone. It cannot read your calendar, and it does not change the alarms in Apple's Clock.

## What the plugin holds

- one MCP server, Superclock, at https://mcp.superclock.app/mcp over streamable HTTP. Connecting opens Superclock's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - superclock-alarms: Set, change and remove real alarms on the person's iPhone with Superclock, see and undo changes, and send feedback. Use when the person asks for an alarm or to be woken at a time, backups a few minutes apart, alerts for the stops on a train, subway or bus ride, a day in blocks, what changed on their alarms, or to undo a change.
  - superclock-apps: Explains which Superclock app does what: the iPhone app that plans and rings every alarm, Superclock for Mac, alarms on Apple Watch, superclock.app in the browser and timer links that need no app, and what this connection reaches. Use when the person asks whether Superclock works on Mac or Apple Watch, in a browser, where their alarms live, whether they need an account, or which device rings.
  - superclock-calls: Phone the person, or someone they care for, for an alarm with Superclock: wake-up calls, medication calls, daily check-in calls to a parent, leave-now calls and rescue calls, to any iPhone, Android or landline. Use when the person asks to be called, a wake-up call, a call if they sleep through an alarm, a call to take a pill, a call to check on a parent, a call when it is time to leave, or a call in a few minutes.
  - superclock-cannot-do: What Superclock cannot do, so an assistant says so instead of pretending. Use when the person asks Superclock to pick the apps a limit counts, read their texts, calendar, Health or contacts, ring for a missed call, set an alarm on someone else's iPhone, or pay for a feature.
  - superclock-limits: Set, change and remove limits on time in apps with Superclock: minutes a day or a week, then an alarm, a block, or both. Use when the person asks to limit their time in apps (social media, games, video), to be told when their time is up, to block apps after a while, or to change or remove a limit.
  - superclock-mac: Explains Superclock for Mac: an alarm takes the screen on every display with sound even when the Mac is muted, the iPhone waits and rings only if it is not stopped, alarms before meetings with Join, a floating timer above a full-screen presentation, the menu bar, and keys to stop and snooze. Use when the person asks for an alarm or timer on their Mac, a Mac alarm clock, a timer over a presentation or Keynote, or how the Mac and iPhone share alarms.
  - superclock-onboarding: Starts a person on Superclock: what the iPhone and Mac apps do, where to get them, the first things to ask, then connecting and checking an iPhone (or, for timers, a Mac) is signed in. Use when the person first asks about Superclock, an alarm clock app that rings through silent, what it can do, or a tool answers that no iPhone or Mac is signed in.
  - superclock-pro: Explains what in Superclock is free and what Superclock Pro adds: free alarms, several alarms as one, sunrise, prayer times, medication, timers, Siri and the Mac app; Pro for meetings, reminders that ring, trips, widgets, own sounds, sharing, colors and icons, and phone calls after the free ones; the 7-day trial, no subscription; and what this connection answers when Pro is needed. Use when the person asks what Superclock costs, whether it is free, what Pro gives, about a subscription, or why a color, icon or call was refused.
  - superclock-reminders: Set reminders that ring on the person's iPhone until they stop them, with Superclock, and a phone call for one if they want. Use when the person asks to be reminded to do something at a time (take the bins out, call the bank, water the plants), a reminder that keeps ringing until it is done, or a reminder that phones them.
  - superclock-sleep: Explains Superclock for sleep: alarms that ring again until they are up and get louder, a silent alarm on Apple Watch that wakes nobody else, the Bedside clock for the nightstand and StandBy, a nap timer with a 20-minute power nap, and the sleep calculator in 90-minute cycles. Use when the person asks how to wake up on time, a heavy sleeper or snooze-proof alarm, an alarm that does not wake a partner, a nightstand clock, a nap or power nap, or when to go to bed.
  - superclock-timers: Start, stop and resume timers with Superclock, ringing on the person's iPhone or Mac, naps and power naps included. Use when the person asks for a timer, a countdown, "in 20 minutes", a nap or power nap, a cooking, laundry or focus timer, which timers are running, or to stop or resume one.
  - superclock-trips: Explains Superclock for travel: a trip that moves mornings toward the destination's time zone before a flight to ease jet lag, the time where the people they know live, and alarms on the day of a flight. Use when the person asks about jet lag, a time zone change, waking up for a flight, what time it is where a friend or family member lives, or calling someone at a good time for them.
  - superclock-widgets-siri: Explains Superclock's widgets, Live Activity, Control Center button, Siri and Shortcuts: the next alarm on the Home Screen and Lock Screen, recent timers one tap away, people's time, app limits, Pause and Stop on the Lock Screen, and asking Siri to set, move, snooze or stop an alarm or run a timer. Use when the person asks about a Superclock widget, the Lock Screen or Dynamic Island, Control Center, Siri, Shortcuts, or a floating timer.

## Install

In Claude, add Superclock from the directory. In Claude Code:

```
/plugin install superclock --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.superclock.app/mcp only when you ask for something Superclock does, and the call carries only what that tool needs.

send_feedback sends the people who make Superclock a sentence or two about what failed or was missing. Claude sends it when you ask, or when a tool could not do what you asked. It never carries the conversation, names, contact details or anything else personal. Data handling is in the privacy policy below.

## Links

- Documentation: https://superclock.app/agents
- Privacy policy: https://superclock.app/privacy
- Terms: https://superclock.app/terms
- Support: https://superclock.app/contact

By system operator (System Operator LLC). MIT license.
