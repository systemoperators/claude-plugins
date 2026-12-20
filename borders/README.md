# Borders.me

Borders.me tells you how long the wait is at a land border crossing or an airport's passport control, from the border agencies' own numbers and drivers' phones. Ask how long the line is at Medyka now, or when the wait is usually shortest at San Ysidro on Saturday. Tell it when you need to be through, and it says when to join the line. It also ranks the crossings into a country by the drive from your town plus the wait. Every number says who made it and when. No account is needed.

## What the plugin holds

- one MCP server, Borders.me, at https://mcp.borders.me/mcp over streamable HTTP. It needs no account and no sign-in; the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - borders-airports: Explains airport waits on Borders: passport control on arrival in the United States from CBP, security in Canada and Sweden on the site and in the app, each airport's floors showing where the control is, and getting there. Use when the person asks about the wait at airport passport control, immigration or security, a US airport arrival wait, or where passport control is in a terminal.
  - borders-alerts: Explains Borders alerts: Tell me when it drops, a mail when a crossing's wait falls under the minutes the person chooses (on borders.me with no account, in the app with Pro), and the Pro note the night before a calendar trip that crosses a border. Use when the person asks to be told when the border wait drops, for a border wait alert or notification, or about border crossings on their calendar.
  - borders-crossings: Answer how long the wait is at a border crossing or an airport, when it is usually short, when to join the line and which crossing to take. Use when the person asks about the wait or the line at a land border crossing or an airport's passport control, the best time to cross, when to leave to be through by a time, or which crossing into a country is fastest.
  - borders-in-the-line: Explains the Borders iPhone app while waiting at a border: I'm in the line counts the person's own minutes on the Lock Screen, the Dynamic Island and Apple Watch, Through posts their wait for the next driver, and the phone can measure the wait by itself. Use when the person asks how to track their wait in the line, about the Live Activity, the Apple Watch, posting their wait, or how waits are measured where there is no official number.
  - borders-onboarding: Starts a person on Borders: what the iPhone app and borders.me show, where to get the app, which borders and airports it covers, where the numbers come from, and the first three things to ask. Use when the person asks what Borders or borders.me is, for a border wait times app, or how to start with border and airport waits.
  - borders-pro: Explains what in Borders is free and what Borders Pro adds: every wait number, the Live Activity and the Watch free always, Pro for alerts, calendar trips, the crossings log and widgets; Pro is one purchase in the app, and everything this connection answers is free. Use when the person asks what Borders costs, whether it is free, what Pro gives, or whether there is a subscription.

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
