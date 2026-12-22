---
name: ultrathink-meeting-times
description: "Find a meeting time across cities with Ultrathink: each person's city and hours, the length of the call, and Ultrathink picks the best and the fairest time with each person's local time, saying who is outside their hours and by how much. Use when the person asks for a call or meeting time that works for people in different cities or time zones."
---

# Find a meeting time across cities with Ultrathink

When people ask:

- "when can I call Kenji in Tokyo from Warsaw?"
- "a 45 minute call with New York, London and Tokyo next Tuesday"
- "find a time that works for all of us"

A meeting is a doc of a line a person (name, city, hours) and a line for the call's length. Ultrathink answers the best time, the first that works, and the fairest, where the stretch outside hours is split between people. Each is given in every person's own time. A person's line with no answer is a city Ultrathink does not know, and that person is left out of the time. Rewrite the line with a large city in the same time zone (San Diego as Los Angeles) before saying any time.

Never work out a number, a date or a plan yourself: write the lines, and say what Ultrathink answers. A line it cannot read comes back with why: rewrite that line as it says and call again.

## How it is written

### Call with Kenji

create_doc with title "Call with Kenji" and lines:

```
Me in Warsaw 9 to 18
Kenji in Tokyo 9 to 18
45 min call
```

Ultrathink answers each line:

- Me in Warsaw 9 to 18 → 09:00 to 18:00 Warsaw
- Kenji in Tokyo 9 to 18 → 01:00 to 10:00 Warsaw
- 45 min call → 09:00 Warsaw, 17:00 Tokyo (Mon, Nov 30 · inside everyone's hours)

and the plan:

```
Best: Mon, Nov 30, 2026, 09:00 Warsaw, 17:00 Tokyo (inside everyone's hours)
```

### Three cities

create_doc with title "Three cities" and lines:

```
Olena in Kyiv 9 to 18
Sam in New York 9 to 18
Kenji in Tokyo 9 to 18
30 min call
```

Ultrathink answers each line:

- Olena in Kyiv 9 to 18 → 09:00 to 18:00 Kyiv
- Sam in New York 9 to 18 → 16:00 to 01:00 Kyiv
- Kenji in Tokyo 9 to 18 → 02:00 to 11:00 Kyiv
- 30 min call → 16:00 Kyiv, 09:00 New York, 23:00 Tokyo (Mon, Nov 30 · 5 h 30 min past Kenji's hours · or 13:15 Kyiv)

and the plan:

```
Best: Mon, Nov 30, 2026, 16:00 Kyiv, 09:00 New York, 23:00 Tokyo (Kenji 330 min past their hours)
Fairest: Mon, Nov 30, 2026, 13:15 Kyiv, 06:15 New York, 20:15 Tokyo (Sam 165 min before their hours; Kenji 165 min past their hours)
```

## After

Say the best time in each person's own time and who it is hard for, then the fairest, then the link. Never convert a time yourself: every time is Ultrathink's.
