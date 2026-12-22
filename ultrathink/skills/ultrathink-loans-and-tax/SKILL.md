---
name: ultrathink-loans-and-tax
description: "Work out loans and tax with Ultrathink: a mortgage's monthly payment and its total interest, rent against buying, VAT in or on a price, and sales tax. Use when the person asks about a loan or mortgage payment, the interest, renting against buying, or the tax in or on a price."
---

# Work out loans and tax with Ultrathink

When people ask:

- "what is the monthly payment on a $300,000 mortgage at 6.5% for 30 years?"
- "how much of a £120 invoice is VAT?"
- "should I rent at €1,550 or buy a €420,000 flat?"

Money is written a line at a time with names, so later lines use earlier ones. Write the price, the deposit, the loan, the rate and the years, then the payment on the loan at the rate over the years. VAT is written "incl" or "ex", a sales tax as a percent added.

Never work out a number, a date or a plan yourself: write the lines, and say what Ultrathink answers. A line it cannot read comes back with why: rewrite that line as it says and call again.

## How it is written

### Flat in Lisbon

create_doc with title "Flat in Lisbon" and lines:

```
price = €420,000
deposit = 20% of price
loan = price - deposit
rate = 3.6%
years = 25
Monthly: payment on loan at rate over years
Interest: monthly × 12 × years - loan
Rent instead: €1,550
Buying costs more by: monthly - rent instead
```

Ultrathink answers each line:

- price = €420,000 → €420,000
- deposit = 20% of price → €84,000
- loan = price - deposit → €336,000
- rate = 3.6% → 3.6%
- years = 25 → 25
- Monthly: payment on loan at rate over years → €1,700.17 (a month for 25 years)
- Interest: monthly × 12 × years - loan → €174,051
- Rent instead: €1,550 → €1,550
- Buying costs more by: monthly - rent instead → €150.17

### Taxes

create_doc with title "Taxes" and lines:

```
£120 incl 20% VAT
€500 ex 21% VAT
$89.99 + 8.875%
total interest on a $300,000 mortgage at 6.5% over 30 years
```

Ultrathink answers each line:

- £120 incl 20% VAT → £120 (£100 before VAT, VAT £20)
- €500 ex 21% VAT → €500 (€605 with VAT, VAT €105)
- $89.99 + 8.875% → $97.98
- total interest on a $300,000 mortgage at 6.5% over 30 years → $382,633

## After

Say the answer the person asked for first, then the lines that make it, then the link if it was saved. A rate or a tax the person did not give is never assumed: ask for it.
