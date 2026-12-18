# Superclock

Superclock is an iPhone alarm app on Apple's AlarmKit. It rings like Clock and knows your day like Calendar.

Ask Claude to set or move an alarm, and it is on your iPhone in seconds, with Undo. Set an alarm for any date, name it, move it, pause it or remove it, start a timer on your phone, and limit your time in apps. Every change says who made it, removing an alarm always asks you first, and a notification with Undo tells you when an assistant changed one.

It needs the Superclock app on your iPhone: sign in with Apple in Settings under Account, then connect here with the same Apple ID. Your alarms stay on your phone, and you choose which kinds of alarms go up, with a switch for each in Settings under Account.

A limit made here counts once you pick its apps in Superclock on your iPhone. It cannot read your calendar, and it does not change the alarms in Apple's Clock.

## What the plugin holds

- one MCP server, Superclock, at https://mcp.superclock.app/mcp over streamable HTTP. Connecting opens Superclock's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - superclock-alarms: Set, change and remove real alarms on the person's iPhone with Superclock, start, stop and resume timers, set limits on time in apps, phone them for an alarm, see and undo changes, and send feedback. Use when the person asks for an alarm or to be woken at a time, a phone call for an alarm (a wake-up call, a medication call, a daily check-in call to a parent, a leave-now call, or a call in a few minutes), a timer, a limit on their time in apps, what changed on their alarms, or to undo a change.
  - superclock-cannot-do: What Superclock cannot do, so an assistant says so instead of pretending. Use when the person asks Superclock to pick the apps a limit counts, read their texts, calendar, Health or contacts, ring for a missed call, set an alarm on someone else's iPhone, or pay for a feature.
  - superclock-onboarding: Set up Superclock: connect it, then check an iPhone (or, for timers, a Mac) is signed in. Use when the person first connects Superclock, asks what it can do, or a tool answers that no iPhone or Mac is signed in.

## Install

In Claude, add Superclock from the directory. In Claude Code:

```
/plugin install superclock --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.superclock.app/mcp only when you ask for something Superclock does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://superclock.app/agents
- Privacy policy: https://superclock.app/privacy
- Terms: https://superclock.app/terms
- Support: https://superclock.app/contact

By system operator (System Operator LLC). MIT license.
