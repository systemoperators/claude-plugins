---
name: ultrathink-schengen-days
description: "Count Schengen days with Ultrathink: the 90 days in any 180 rule for a visitor, from the trips taken, how many days are used today, how many are left, and when the next stay can start. Use when the person asks how many Schengen days they have used or left, or when they can go back."
---

# Count Schengen days with Ultrathink

When people ask:

- "I was in the Schengen area in June, August and October: how many days do I have left?"
- "can I stay 20 more days without breaking the 90/180 rule?"
- "when can I go back to Europe?"

Schengen days are a doc whose title says the rule, then one trip a line with its dates, then the lines that ask: days used, days left, the next stay. Ultrathink counts the days in the 180 that end today, both days of a trip included.

Never work out a number, a date or a plan yourself: write the lines, and say what Ultrathink answers. A line it cannot read comes back with why: rewrite that line as it says and call again.

## How it is written

### Schengen: 90 days in any 180

create_doc with title "Schengen: 90 days in any 180" and lines:

```
Trip: Jun 10 to Jun 30
Trip: Aug 1 to Aug 31
Trip: Oct 5 to Oct 25
Days used
Days left
```

Ultrathink answers each line:

- Trip: Jun 10 to Jun 30 → 21 days (Wed Jun 10 → Tue Jun 30)
- Trip: Aug 1 to Aug 31 → 31 days (Sat Aug 1 → Mon Aug 31)
- Trip: Oct 5 to Oct 25 → 21 days (Mon Oct 5 → Sun Oct 25)
- Days used → 73 (73 of 90 used in Jun 1 → Nov 27)
- Days left → 17 (73 of 90 used in Jun 1 → Nov 27)

## After

Say the days used and left as of today, then when the next stay can start, then the link. Counting moves every day: read the doc again on another day rather than saying an old count.
