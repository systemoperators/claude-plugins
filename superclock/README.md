# Superclock

Superclock is an iPhone alarm app on Apple's AlarmKit. It rings like Clock and knows your day like Calendar.

Ask Claude to set or move an alarm, and it is on your iPhone in seconds, with Undo. Set an alarm for any date, name it, move it, pause it or remove it, start a timer on your phone, and limit your time in apps. Every change says who made it, removing an alarm always asks you first, and a notification with Undo tells you when an assistant changed one.

It needs the Superclock app on your iPhone: sign in with Apple in Settings under Account, then connect here with the same Apple ID. Your alarms stay on your phone, and you choose which kinds of alarms go up, with a switch for each in Settings under Account.

A limit made here counts once you pick its apps in Superclock on your iPhone. It cannot read your calendar, and it does not change the alarms in Apple's Clock.

## What the plugin holds

- one MCP server, Superclock, at https://mcp.superclock.app/mcp over streamable HTTP. Connecting opens Superclock's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - superclock-alarms: Set, change and remove real alarms on the person's iPhone with Superclock, see and undo changes, and send feedback. Use when the person asks for an alarm or to be woken at a time, backups a few minutes apart, alerts for the stops on a train, subway or bus ride, a day in blocks, what changed on their alarms, or to undo a change.
  - superclock-calls: Phone the person, or someone they care for, for an alarm with Superclock: wake-up calls, medication calls, daily check-in calls to a parent, leave-now calls and rescue calls, to any iPhone, Android or landline. Use when the person asks to be called, a wake-up call, a call if they sleep through an alarm, a call to take a pill, a call to check on a parent, a call when it is time to leave, or a call in a few minutes.
  - superclock-cannot-do: What Superclock cannot do, so an assistant says so instead of pretending. Use when the person asks Superclock to pick the apps a limit counts, read their texts, calendar, Health or contacts, ring for a missed call, set an alarm on someone else's iPhone, or pay for a feature.
  - superclock-limits: Set, change and remove limits on time in apps with Superclock: minutes a day or a week, then an alarm, a block, or both. Use when the person asks to limit their time in apps (social media, games, video), to be told when their time is up, to block apps after a while, or to change or remove a limit.
  - superclock-onboarding: Set up Superclock: connect it, then check an iPhone (or, for timers, a Mac) is signed in. Use when the person first connects Superclock, asks what it can do, or a tool answers that no iPhone or Mac is signed in.
  - superclock-reminders: Set reminders that ring on the person's iPhone until they stop them, with Superclock, and a phone call for one if they want. Use when the person asks to be reminded to do something at a time (take the bins out, call the bank, water the plants), a reminder that keeps ringing until it is done, or a reminder that phones them.
  - superclock-timers: Start, stop and resume timers with Superclock, ringing on the person's iPhone or Mac, naps and power naps included. Use when the person asks for a timer, a countdown, "in 20 minutes", a nap or power nap, a cooking, laundry or focus timer, which timers are running, or to stop or resume one.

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
