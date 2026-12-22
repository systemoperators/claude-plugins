---
name: ultrathink-settle-up
description: "Settle up shared costs with Ultrathink: who paid what on a trip or in a flat, and Ultrathink says who sends whom how much, with the fewest transfers and to the cent. Use when several people paid for shared costs and the person asks who owes whom."
---

# Settle up shared costs with Ultrathink

When people ask:

- "we went skiing: Ana paid the chalet €1,200, Ben the food €300, Cleo the lift passes €480. Who owes whom?"
- "settle up the flat's costs this month"
- "how do we split the trip fairly?"

Shared costs are a doc of one line a payment: what, the amount, paid by @name. Ultrathink answers the total, each person's share and balance, and the transfers that settle everyone.

Never work out a number, a date or a plan yourself: write the lines, and say what Ultrathink answers. A line it cannot read comes back with why: rewrite that line as it says and call again.

## How it is written

### Ski trip

create_doc with title "Ski trip" and lines:

```
Chalet: €1,200 paid by @Ana
Food: €300 paid by @Ben
Lift passes: €480 paid by @Cleo
```

Ultrathink answers each line:

- Chalet: €1,200 paid by @Ana → €1,200 (€400 each)
- Food: €300 paid by @Ben → €300 (€100 each)
- Lift passes: €480 paid by @Cleo → €480 (€160 each)

and the plan:

```
€1,980 in all, €660 each.
Ben sends Ana €360. Cleo sends Ana €180.
Ana gets €540, Ben owes €360, Cleo owes €180.
```

## After

Say the transfers first (who sends whom how much), then each person's balance, then the link. To let everyone add their own payments, share_doc with share "fill" after the person says yes.
