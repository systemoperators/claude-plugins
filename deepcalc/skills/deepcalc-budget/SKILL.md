---
name: deepcalc-budget
description: "Budget spreadsheet with working formulas: a monthly or yearly budget for a home, a trip, an event or a team, planned against actual, with totals and what is left. Use when the person asks to make, plan or track a budget or expenses, wants a budget template, or asks where their money goes."
---

# Make a budget that adds up

Ask at most two things: what it is for, and the numbers they have. With some numbers, make it at once and mark your guesses; do not interview the person.

## The sheet

One table on the first worksheet, one row per category:

| | A | B | C | D |
|---|---|---|---|---|
| 1 | Category | Planned | Actual | Left |
| 2 | Rent | 1200 | | =B2-C2 |
| 3 | Food | 400 | | =B3-C3 |
| 4 | Total | =SUM(B2:B3) | =SUM(C2:C3) | =SUM(D2:D3) |

- Income, when there is any, goes in its own cells above the table, and what is left over is income minus the total.
- For a year, use one column a month and a Year column with =SUM across.
- Every total covers every row above it. Put a rate (tax, savings) in its own labeled cell as a percent, never inside a formula.
- Give money cells a format like $#,##0 in the person's currency.

Check the total by adding the numbers yourself before you answer, and say the one thing worth knowing: what is left, or the largest category.

## Where to make it

- With Deepcalc connected and signed in: create_workbook with every cell at once. It is private; give the address it returns. The person has it on the web, Mac and iPhone.
- Otherwise make an .xlsx file with real formulas, not typed totals, and give it to them.

Later: run_what_if answers "what if rent goes up 100" and writes nothing; change_cells fills in what was spent, on a branch the person keeps.
