---
name: deepcalc-financial-model
description: "Financial model in a spreadsheet: a startup or small business forecast with revenue, costs, profit, cash and runway, built from inputs you can change, plus unit economics and break-even. Use when the person asks for a business plan, revenue forecast, SaaS or startup model, cash flow projection, runway, pricing or margin analysis."
---

# Build a financial model

Start from what the business sells and the few numbers that drive it. Ask for what only the person knows (price, customers today, cash, monthly costs); mark every number you assumed.

## Three parts, on one worksheet

1. Inputs at the top, each in its own labeled cell: price, customers at start, monthly growth, monthly churn, cost to serve, ad spend, salaries, cash today. Percents are typed as percents (6%), never as 6.
2. The months across, one row a line, the same formula in every month:
   - Customers: last month × (1 + growth − churn)
   - Revenue: customers × price
   - Costs: each cost its own row, then their total
   - Profit: revenue − costs
   - Cash: last month's cash + this month's profit
3. Results the person asked for: revenue in month 12, the first month with a profit, and the lowest cash and when.

Rules that keep it right:

- No number inside a formula: a 15% overhead is an input with a name, not `*1.15`.
- Fix input references with $ (`$B$4`) so a row copies across unchanged.
- Runway is cash divided by the monthly loss, and only when there is a loss: `=IF(B20<0,$B$9/-B20,"profitable")`.

For unit economics: margin per customer (price − cost to serve), customers needed to break even (fixed costs ÷ margin), and months to earn back what a customer cost to win.

## Check it before you show it

Work out the first two months by hand and compare. Then run check_workbook, or deepcalc-check-excel's script on a file. Say which two or three inputs move the result most, and what happens when each is worse: run_what_if tries them without writing.

## Where to make it

With Deepcalc connected and signed in, create_workbook takes every cell at once and answers the address. Otherwise make an .xlsx with live formulas. A forecast is arithmetic on assumptions: say so in one line, and never call it a prediction.
