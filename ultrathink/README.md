# Ultrathink

Ask Claude to work out money, dates and plans exactly, line by line, and keep the answer as a doc you can open, change and share.

Try asking:
• How much does each of us pay for a $186 dinner with a 20% tip, split four ways?
• I was in the Schengen area from October 1 to November 15. How many days do I have left?
• When can I call Kenji in Tokyo from Warsaw?

Claude can save the answer as a doc on ultrathink.com, where you change a number and every answer follows. It asks you before it shares a doc with anyone.

Everything is free.

You need no app and no account. Add Ultrathink, then ask a question with numbers or dates in it.

## What the plugin holds

- one MCP server, Ultrathink, at https://mcp.ultrathink.com/mcp over streamable HTTP. It needs no account and no sign-in; the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - ultrathink-days-off: Plan days off with Ultrathink: given how many days off a year and the country's public holidays, Ultrathink finds the breaks that give the most days away, bridging holidays and weekends. Use when the person asks when to take their days off, how to get the most time away, or which days bridge public holidays.
  - ultrathink-loans-and-tax: Work out loans and tax with Ultrathink: a mortgage's monthly payment and its total interest, rent against buying, VAT in or on a price, and sales tax. Use when the person asks about a loan or mortgage payment, the interest, renting against buying, or the tax in or on a price.
  - ultrathink-meeting-times: Find a meeting time across cities with Ultrathink: each person's city and hours, the length of the call, and Ultrathink picks the best and the fairest time with each person's local time, saying who is outside their hours and by how much. Use when the person asks for a call or meeting time that works for people in different cities or time zones.
  - ultrathink-notes: Write notes Ultrathink answers exactly: plain text, one calculation a line, with the answer beside each line. Money and exchange rates, units, percentages, dates and working days with public holidays, time zones, the sun and moon. Use when the person needs an exact number, date, amount or conversion, or wants calculations kept in a note they can change and share. For a plan, use its own skill: ultrathink-shifts, ultrathink-project-dates, ultrathink-days-off, ultrathink-meeting-times, ultrathink-split-the-bill, ultrathink-settle-up, ultrathink-schengen-days or ultrathink-loans-and-tax.
  - ultrathink-onboarding: Start with Ultrathink: the first call to make, how a doc is kept and opened again, and what asks first. Use when the person first connects Ultrathink or asks what it can do.
  - ultrathink-project-dates: Work out a project's dates with Ultrathink: tasks with their working days, what waits on what, public holidays and people's time off. Ultrathink counts working days exactly and says when each task and the whole project finish. Use when the person asks when a project or a launch is done, or how holidays and time off move its dates.
  - ultrathink-schengen-days: Count Schengen days with Ultrathink: the 90 days in any 180 rule for a visitor, from the trips taken, how many days are used today, how many are left, and when the next stay can start. Use when the person asks how many Schengen days they have used or left, or when they can go back.
  - ultrathink-settle-up: Settle up shared costs with Ultrathink: who paid what on a trip or in a flat, and Ultrathink says who sends whom how much, with the fewest transfers and to the cent. Use when several people paid for shared costs and the person asks who owes whom.
  - ultrathink-shifts: Plan a team's shifts with Ultrathink: a café, a shop, a clinic, volunteers. Ultrathink fills every shift it can and keeps every rule (days off, at most N shifts, nobody on both shifts, preferences), and the team opens one link to see the week and fill in their own rows. Use when the person asks to plan a week of shifts or a staff schedule, or asks why someone works a day.
  - ultrathink-split-the-bill: Split a bill with Ultrathink: the amount, the tip and how many people, worked out to the cent, including sums of several items and other currencies at today's rates. Use when the person asks what each person pays for a bill, with or without a tip.

## Install

In Claude, add Ultrathink from the directory. In Claude Code:

```
/plugin install ultrathink --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.ultrathink.com/mcp only when you ask for something Ultrathink does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://ultrathink.com
- Privacy policy: https://ultrathink.com/privacy
- Terms: https://ultrathink.com/privacy
- Support: mailto:hi@ultrathink.com

By system operator (System Operator LLC). MIT license.
