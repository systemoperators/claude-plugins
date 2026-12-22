---
name: ultrathink-days-off
description: "Plan days off with Ultrathink: given how many days off a year and the country's public holidays, Ultrathink finds the breaks that give the most days away, bridging holidays and weekends. Use when the person asks when to take their days off, how to get the most time away, or which days bridge public holidays."
---

# Plan days off with Ultrathink

When people ask:

- "I have 15 days off in 2027 in the US: when should I take them?"
- "best days to take off around the holidays"
- "how do I get the most time off next year in Germany?"

Days off is a doc of two lines and any wishes: how many days off in which year, the country for its holidays, then a wish a line ("at least a week in August"). Ultrathink answers the breaks with their dates, the days to take and the days away.

Never work out a number, a date or a plan yourself: write the lines, and say what Ultrathink answers. A line it cannot read comes back with why: rewrite that line as it says and call again.

## How it is written

### Days off in the US, 2027

create_doc with title "Days off in the US, 2027" and lines:

```
15 days off in 2027
holidays United States
```

Ultrathink answers each line:

- 15 days off in 2027 → 37 days (15 of 15 days off taken · 0 left)
- holidays United States → 15 holidays (in 2027 · 12 on working days)

and the plan:

```
37 days away for 15 of 15 days off.
Sat, Jun 12, 2027 to Sun, Jun 20, 2027 (Juneteenth National Independence Day (observed)): 9 days away, take 4 days
Sat, Jun 26, 2027 to Mon, Jul 5, 2027 (Independence Day): 10 days away, take 5 days
Thu, Nov 11, 2027 to Sun, Nov 14, 2027 (Veterans Day): 4 days away, take 1 day
Thu, Nov 25, 2027 to Sun, Nov 28, 2027 (Thanksgiving Day): 4 days away, take 1 day
Fri, Dec 24, 2027 to Sun, Jan 2, 2028 (Christmas Day (observed)): 10 days away, take 4 days
```

### Days off in Germany, 2027

create_doc with title "Days off in Germany, 2027" and lines:

```
25 days off in 2027
holidays Germany
```

Ultrathink answers each line:

- 25 days off in 2027 → 51 days (24 of 25 days off taken · 1 left)
- holidays Germany → 9 holidays (in 2027 · 5 on working days)

and the plan:

```
51 days away for 24 of 25 days off, 1 left.
Fri, Jan 1, 2027 to Sun, Jan 10, 2027 (New Year's Day): 10 days away, take 5 days
Sat, Mar 20, 2027 to Mon, Mar 29, 2027 (Good Friday): 10 days away, take 4 days
Sat, Apr 24, 2027 to Sun, May 2, 2027 (Labor Day): 9 days away, take 5 days
Thu, May 6, 2027 to Sun, May 9, 2027 (Ascension Day): 4 days away, take 1 day
Sat, May 15, 2027 to Sun, May 23, 2027 (Pentecost Monday): 9 days away, take 4 days
Sat, Dec 25, 2027 to Sun, Jan 2, 2028 (Christmas Day): 9 days away, take 5 days
```

## After

Say the total days away for the days taken, then each break with the days to take, then the link.
