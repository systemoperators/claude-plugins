---
name: ultrathink-project-dates
description: "Work out a project's dates with Ultrathink: tasks with their working days, what waits on what, public holidays and people's time off. Ultrathink counts working days exactly and says when each task and the whole project finish. Use when the person asks when a project or a launch is done, or how holidays and time off move its dates."
---

# Work out a project's dates with Ultrathink

When people ask:

- "when do we launch if design takes 5 days and building 10 after it?"
- "plan the website project from Dec 1 with US holidays"
- "Ben is off Dec 24 to Jan 1: when are we done?"

A project is a doc of lines: the start, one task a line with its working days (and what it comes after, and who), the country for its public holidays, then time off a line. Ultrathink works out each task's first and last day, skipping weekends, holidays and the person's time off.

Never work out a number, a date or a plan yourself: write the lines, and say what Ultrathink answers. A line it cannot read comes back with why: rewrite that line as it says and call again.

## How it is written

### Website launch

create_doc with title "Website launch" and lines:

```
start Dec 1
Design 5 workdays, Ana
Build 10 workdays after Design, Ben
Test 3 workdays after Build
holidays United States
Ben off Dec 24 to Jan 1
```

Ultrathink answers each line:

- start Dec 1 → Tue, Dec 1 (3 tasks · done Thu, Dec 24)
- Design 5 workdays, Ana → Dec 1 to Dec 7 (5 working days · Ana)
- Build 10 workdays after Design, Ben → Dec 8 to Dec 21 (10 working days · Ben)
- Test 3 workdays after Build → Dec 22 to Dec 24 (3 working days)
- holidays United States → none in the plan
- Ben off Dec 24 to Jan 1 → 5 working days (moves nothing)

and the plan:

```
Done Thu, Dec 24, 2026.
Design (Ana): Tue, Dec 1, 2026 to Mon, Dec 7, 2026, 5 workdays
Build (Ben): Tue, Dec 8, 2026 to Mon, Dec 21, 2026, 10 workdays
Test: Tue, Dec 22, 2026 to Thu, Dec 24, 2026, 3 workdays
```

When the person says "design takes 8 days": update_doc with one change to the Design line: the same line with 8 workdays.

## After

Say the finish date first, then each task's dates, then the link. When a task moves, say which dates moved (update_doc answers what moved).
