---
name: deepcalc-income-tax
description: "US federal income tax brackets and calculator for 2024, 2025 and 2026: the tax on an income by filing status, marginal and average rate, standard deduction, Social Security and Medicare, in the IRS's own numbers with no account. Use when the person asks what tax they pay on a salary, which bracket they are in, or for the standard deduction."
---

# US federal income tax

Free and with no sign-in, from data/us-federal-income-tax: the IRS's own tables for 2024 to 2026, each row with the document and section it comes from.

## Work out the tax

1. Ask for what is missing: the year, the filing status (single, married filing jointly, married filing separately, head of household) and the income. Say which year you use.
2. read_range on the standard_deduction worksheet (A1:D13). Taxable income is income minus the deduction, never under zero.
3. read_range on the brackets worksheet (A1:G85): one row a bracket with its rate, where it starts and the tax on the income below it. The tax is that tax_below plus the rate times the amount over the start.
4. Give the tax, the top rate and the average rate (tax ÷ income). Being in the 24% bracket does not mean paying 24%: say it when the person mixes them up.

To check your work: 2026, single, a taxable income of $100,000 is a tax of $16,712.

A salary also pays Social Security and Medicare: the payroll worksheet holds the rates and the wage base. The amounts worksheet holds the extra deductions for age 65 and blindness.

## What it does not hold

State income tax, credits, capital gains rates, the alternative minimum tax and the self-employed's own deductions. Name the ones that matter to this person, because they change the answer.

Give the dataset's address, https://deepcalc.com/data/us-federal-income-tax, and the IRS document the row names. This is an estimate, not tax advice; the person's return decides.
