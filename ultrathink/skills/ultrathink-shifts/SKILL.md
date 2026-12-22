---
name: ultrathink-shifts
description: "Plan a team's shifts with Ultrathink: a café, a shop, a clinic, volunteers. Ultrathink fills every shift it can and keeps every rule (days off, at most N shifts, nobody on both shifts, preferences), and the team opens one link to see the week and fill in their own rows. Use when the person asks to plan a week of shifts or a staff schedule, or asks why someone works a day."
---

# Plan a team's shifts with Ultrathink

When people ask:

- "plan my café's week: open Mon to Sat, 7 to 11 and 11 to 15, two people a shift"
- "Ana can't do Tuesdays and Ben wants at most 4 shifts"
- "make next week's schedule for the shop"

A schedule is a doc of plain lines: when it is open, the shifts of a day, how many people a shift, the team, then one rule a line. Ultrathink's solver fills the week; the doc's plan says who works when, how many shifts each gets and whether every rule was kept. Write the rules as people say them, one each.

Never work out a number, a date or a plan yourself: write the lines, and say what Ultrathink answers. A line it cannot read comes back with why: rewrite that line as it says and call again.

## How it is written

### Café, week of Dec 7

create_doc with title "Café, week of Dec 7" and lines:

```
open Mon to Sat
shifts 7 to 11, 11 to 15
2 people a shift
team Ana, Ben, Chloe, Dev, Eli, Femi
Ana not Tue
Chloe not Sat
Eli only Mon to Wed
Ben at most 4 shifts
nobody works both shifts
Ana prefers mornings
why Ana on Mon
why Chloe on Sat
extra shift Sunday 9 to 13, 2 people
```

Ultrathink answers each line:

- open Mon to Sat → 6 days (Mon to Sat)
- shifts 7 to 11, 11 to 15 → 12 shifts (Mon to Sat · 07:00 to 11:00, 11:00 to 15:00)
- 2 people a shift → 24 of 24 (filled · every rule kept)
- team Ana, Ben, Chloe, Dev, Eli, Femi → 3 to 5 shifts (each · 6 people)
- Ana not Tue → Mon, Thu, Fri, Sat (every shift)
- Chloe not Sat → Mon to Fri (every shift)
- Eli only Mon to Wed → Mon, Tue, Wed (every shift)
- Ben at most 4 shifts → 4 shifts (kept)
- nobody works both shifts → no one twice a day (every shift)
- Ana prefers mornings → 4 of 4 mornings (every shift)
- why Ana on Mon → Ana Mon 07:00 to 11:00 (keeps Ana prefers mornings · fair shares)
- why Chloe on Sat → Chloe not on Sat (Chloe not Sat)
- extra shift Sunday 9 to 13, 2 people → Ana and Dev (every rule kept · shares 3 to 5 · or Ana and Femi · or Dev and Femi)

and the plan:

```
24 of 24 shifts filled, every rule kept.
Mon: 07:00 to 11:00 Eli, Ana; 11:00 to 15:00 Ben, Chloe
Tue: 07:00 to 11:00 Chloe, Eli; 11:00 to 15:00 Ben, Dev
Wed: 07:00 to 11:00 Eli, Dev; 11:00 to 15:00 Femi, Chloe
Thu: 07:00 to 11:00 Ana, Chloe; 11:00 to 15:00 Femi, Ben
Fri: 07:00 to 11:00 Ana, Chloe; 11:00 to 15:00 Dev, Femi
Sat: 07:00 to 11:00 Ana, Ben; 11:00 to 15:00 Dev, Femi
Shifts each: Ana 4, Ben 4, Chloe 5, Dev 4, Eli 3, Femi 4.
```

When the person says "Ana is off Thursday": update_doc with one change that adds the line "Ana not Thu" after the last line.

## After

Say back how many shifts were filled and any left open, then the link. To answer why someone works a day, or where an extra shift fits, add that line as written above (update_doc, after "end"). Say its answer; never reason it out yourself. When a shift cannot be filled, say which and why from the plan, and ask the person: allow someone a second shift, or ask another person. To let the team fill in their own rows, share_doc with share "fill" after the person says yes.
