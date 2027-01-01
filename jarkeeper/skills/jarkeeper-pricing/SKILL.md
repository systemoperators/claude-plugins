---
name: jarkeeper-pricing
description: "App and subscription prices with Jarkeeper: downloads and proceeds by country before and after a price change, subscribers and trials, and how to test a new price so the result can be read. Use when the person asks whether to raise or lower their price, what a price change did, how their subscriptions are doing, or whether a sale worked."
---

# Should the price change?

The app's own past answers a price question. What other apps charge does not.

## What happened before

1. Ask the person when and where the price last changed. Every range ends on the newest day Apple has reported, so a week after the change days 7 sets the week after it against the week before it. For a change further back, use split_by week with days 90 or more and read the weeks on each side.
2. get_app_numbers with units, sales and proceeds, split by country, shows where the money comes from and how it compares with the period before. A price that cut downloads but raised proceeds can be the right move, so read both.
3. get_subscriptions gives each plan's paying subscribers now and before, trials started, payments and what a month brings.

## Testing a price

- Move one country or a few and leave the other storefronts alone. The untouched ones are the comparison.
- Apple adjusts prices across storefronts from the one the person chooses as the base. A change to the base moves them all, so the read loses its comparison.
- A subscription price change can keep current subscribers on their old price. Then it reads on new subscribers only, and that takes longer than a week.
- A sale has an end. With split_by week you see the weeks before it, its own weeks and the ones after. Read all three.
- Name the number it should move before it starts: proceeds a week, trials started, or paying subscribers.
