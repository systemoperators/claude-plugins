# Supersurf

Supersurf tells you where and when to surf, at 2,435 surf spots in 46 countries. Ask where the surf is best tomorrow morning near a town, or how the waves and wind look at a spot this week. Ask when the tide is low, or where to take a lesson or rent a board. Each answer gives the wave height, the period and the wind in plain words. It says which forecast model the numbers come from and when they were made. No account is needed.

## What the plugin holds

- one MCP server, Supersurf, at https://mcp.supersurf.app/mcp over streamable HTTP. It needs no account and no sign-in; the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - supersurf-alarm: Explains Supersurf's surf alarm: picked spots and what good surf means to the person, checked the evening before and again before dawn, ringing at sunrise even in silent mode only when the surf will be good, a ring when a spot turns good during the day, and skipping tomorrow. Use when the person asks for a surf alarm, a dawn patrol alarm, an alert when the surf is good, or to be woken only when the waves are good.
  - supersurf-forecast: Answer where and when to surf, a spot's forecast and tides, and the surf schools near it, from Supersurf's forecasts. Use when the person asks where or when to surf, how the waves or wind look at a spot, when the tide turns, or where to take a lesson or rent a board.
  - supersurf-onboarding: Starts a person on Supersurf: what the iPhone app does (a surf forecast in plain words for their own spots, and an alarm that rings at sunrise only when the surf will be good), where to get it, what this connection answers, and what to ask first. Use when the person first asks about Supersurf, a surf forecast or surf report app, a surf alarm, or what Supersurf can do.
  - supersurf-pro: Explains what in Supersurf is free and what Supersurf Pro adds: three spots, seven days, the hour-by-hour table, tides, the map and widgets free; Pro, bought once with a free week, for the surf alarm, the ring when a spot turns good, every spot and 15 days ahead. Use when the person asks what Supersurf costs, whether it is free, whether there is a subscription, or what Pro gives.
  - supersurf-tides: Explains tides in Supersurf: tide times and heights at a surf spot from this connection, and in the iPhone app tides, sunrise, sunset and the moon worked out offline, with the tide hour by hour beside the waves and wind. Use when the person asks when high or low tide is at a beach or surf spot, for a tide chart or tide times, or whether the app works offline.

## Install

In Claude, add Supersurf from the directory. In Claude Code:

```
/plugin install supersurf --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.supersurf.app/mcp only when you ask for something Supersurf does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://supersurf.app
- Privacy policy: https://supersurf.app/privacy
- Terms: https://supersurf.app/terms
- Support: https://supersurf.app/contact

By system operator (System Operator LLC). MIT license.
