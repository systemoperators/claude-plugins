# Borders.me

Borders.me tells you how long the wait is at a land border crossing or an airport's passport control, from the border agencies' own numbers and drivers' phones. Ask how long the line is at Medyka now, or when the wait is usually shortest at San Ysidro on Saturday. Tell it when you need to be through, and it says when to join the line. It also ranks the crossings into a country by the drive from your town plus the wait. Every number says who made it and when. No account is needed.

## What the plugin holds

- one MCP server, Borders.me, at https://mcp.borders.me/mcp over streamable HTTP. It needs no account and no sign-in; the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - borders-crossings: Answer how long the wait is at a border crossing or an airport, when it is usually short, when to join the line and which crossing to take. Use when the person asks about the wait or the line at a land border crossing or an airport's passport control, the best time to cross, when to leave to be through by a time, or which crossing into a country is fastest.
  - borders-onboarding: What Borders is, its iPhone app, what is free and what Pro adds, and what to ask first. Use when the person asks what Borders or borders.me is, whether it costs anything, what the iPhone app or Apple Watch does, or how to start with border and airport waits.

## Install

In Claude, add Borders.me from the directory. In Claude Code:

```
/plugin install borders --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.borders.me/mcp only when you ask for something Borders.me does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://borders.me
- Privacy policy: https://borders.me/privacy
- Terms: https://borders.me/terms
- Support: https://borders.me/contact

By system operator (System Operator LLC). MIT license.
