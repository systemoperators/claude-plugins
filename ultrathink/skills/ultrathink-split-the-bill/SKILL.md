---
name: ultrathink-split-the-bill
description: "Split a bill with Ultrathink: the amount, the tip and how many people, worked out to the cent, including sums of several items and other currencies at today's rates. Use when the person asks what each person pays for a bill, with or without a tip."
---

# Split a bill with Ultrathink

When people ask:

- "dinner for 4, $400 and a 15% tip: what does each of us pay?"
- "split €142 and €64 between 3"
- "how much each with a 20% tip?"

A split is a few lines: the bill, the tip, how many people, then the total and each person's share as lines that use them. For a quick answer use calculate_math with the same lines; to keep it for the group, create_doc.

Never work out a number, a date or a plan yourself: write the lines, and say what Ultrathink answers. A line it cannot read comes back with why: rewrite that line as it says and call again.

## How it is written

### Dinner

create_doc with title "Dinner" and lines:

```
bill = $400
tip = 15%
people = 4
With tip: bill + tip
Each: with tip / people
```

Ultrathink answers each line:

- bill = $400 → $400
- tip = 15% → 15%
- people = 4 → 4
- With tip: bill + tip → $460
- Each: with tip / people → $115

### Lunch

create_doc with title "Lunch" and lines:

```
bill = €142 + €64
tip = 10%
people = 3
With tip: bill + tip
Each: with tip / people
```

Ultrathink answers each line:

- bill = €142 + €64 → €206
- tip = 10% → 10%
- people = 3 → 3
- With tip: bill + tip → €226.60
- Each: with tip / people → €75.53

## After

Say what each person pays and the total. For who paid what over a trip, use ultrathink-settle-up instead.
