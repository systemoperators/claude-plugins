# Supersurf

Ask Claude where and when to surf, how the waves, wind and tide look at a spot, and where to take a lesson or rent a board. It covers more than 2,000 surf spots in 46 countries.

Try asking:
• Where should I surf tomorrow morning near Lisbon?
• How is the surf at Ericeira this week?
• When is low tide at Supertubos tomorrow?

Claude reads the forecasts, and each answer says which forecast model it comes from and when it was made. The one thing it sends is a note you write to the people who make Supersurf.

Everything here is free, with no account. In the Supersurf app for iPhone, Supersurf Pro rings at dawn when the surf will be good.

You need nothing to start: ask about a town or a spot by its name. The Supersurf app for iPhone keeps your own spots.

## What the plugin holds

- one MCP server, Supersurf, at https://mcp.supersurf.app/mcp over streamable HTTP. It needs no account and no sign-in; the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - supersurf-alarm: Supersurf's surf alarm: their spots checked the evening before and again before dawn, ringing at sunrise, even in silent mode, only when the surf will be good; a ring when a spot turns good; and skipping tomorrow. Use when the person asks for a surf alarm, a dawn patrol alarm, an alert when the surf is good, or to be woken only when the waves are good.
  - supersurf-forecast: Surf forecasts from Supersurf: where and when to surf, a spot's waves, wind and tides, and the surf schools near it. Use when the person asks where or when to surf, how the waves or wind look at a spot, when the tide turns, or where to take a lesson or rent a board.
  - supersurf-onboarding: Supersurf for someone new: what the iPhone app does (a surf forecast in plain words for their own spots, and an alarm that rings at sunrise only when the surf will be good), where to get it, what Supersurf's tools answer, and what to ask first. Use when the person first asks about Supersurf, a surf forecast or surf report app, a surf alarm, or what Supersurf can do.
  - supersurf-pro: Supersurf's free plan and Supersurf Pro: three spots, seven days, the hour-by-hour table, tides, the map and widgets free; Pro, bought once with a free week, adds the surf alarm, the ring when a spot turns good, every spot and 15 days ahead. Use when the person asks what Supersurf costs, whether it is free, whether there is a subscription, or what Pro gives.
  - supersurf-tides: Tides in Supersurf: tide times and heights at a surf spot from Supersurf's tools, and in the iPhone app tides, sunrise, sunset and the moon worked out offline, hour by hour beside the waves and wind. Use when the person asks when high or low tide is at a beach or surf spot, for a tide chart or tide times, or whether the app works offline.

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
