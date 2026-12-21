---
name: jarkeeper-pricing
description: "App and subscription prices read with jarkeeper: what past price changes did to downloads and proceeds, by country, subscribers and trials before and after, and how to test a new price so the result can be read. Use when the person asks whether to raise or lower their price, what a price change did, how their subscriptions are doing, or whether a sale worked."
---

# Should the price change?

A price question is answered from the app's own past, not from what other apps charge.

## What happened before

1. list_changes for the app lists past price moves with their before and after, and the id of each result.
2. get_change_result reads each one: downloads and purchases the week after against the week before and a country it did not touch. A price that cut downloads but raised proceeds can be the right move, so read both.
3. get_app_numbers with units, sales and proceeds, split by country, shows where the money comes from today.
4. get_subscriptions gives each plan's paying subscribers now and before, trials started, payments and what a month brings.

## Testing a price

- Move one country or a few, not every storefront: the untouched ones are the comparison.
- Apple adjusts prices across storefronts from the one the person chooses as the base. A change to the base moves them all, so the read loses its comparison.
- A subscription price change can keep current subscribers on their old price. Then it reads on new subscribers only, and that takes longer than a week.
- A sale is a change with an end. Record it with log_change (surface price) when jarkeeper did not see it, with its last day in the note.
- Name the number it should move before it starts: proceeds a week, trials started, or paying subscribers.
