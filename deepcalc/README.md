# Deepcalc

Ask Claude to find mistakes in an Excel or CSV file, clean it up, compare two versions, or build a budget, a loan calculator or a financial model.

Try asking:
• Check my budget spreadsheet for mistakes.
• What if churn were 5% in my plan?
• Compare Poland's GDP with Ukraine's since 1991.

Claude can change cells in your Deepcalc spreadsheets. Its changes wait on a copy until you keep them, and it asks you before it keeps, deletes or publishes anything.

Public numbers need no account. A free account holds 100 workbooks, and paid plans hold more.

Your own Deepcalc spreadsheets need a Deepcalc account. Connect Deepcalc in Claude and sign in, then ask about a workbook.

## What the plugin holds

- one MCP server, Deepcalc, at https://mcp.deepcalc.com/mcp over streamable HTTP. Public tools work without an account. Tools that access your account open Deepcalc's sign-in page (OAuth 2.1) when needed. The plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - deepcalc-apps: Deepcalc's apps and which does what: the Mac app for xlsx and csv files with Quick Look in Finder, the iPhone and iPad app with its formula key row, and deepcalc.com in the browser; working with no account, and signing in to have the same spreadsheets on every device. Use when the person asks for a spreadsheet app for Mac or iPhone, how to open or edit Excel or csv files, an alternative to Excel or Numbers, or how to get a file into Deepcalc.
  - deepcalc-budget: Budget spreadsheet with working formulas: a monthly or yearly budget for a home, a trip, an event or a team, planned against actual, with totals and what is left. Use when the person asks to make, plan or track a budget or expenses, wants a budget template, or asks where their money goes.
  - deepcalc-check-excel: Excel and CSV file check: formula errors, totals that miss a row, numbers typed over formulas, numbers stored as text and hidden constants, found in an .xlsx or .csv spreadsheet with no account. Use when the person attaches or names a spreadsheet and asks to check, audit, review or debug it, find mistakes, or asks why a total looks wrong.
  - deepcalc-clean-csv: CSV cleanup: duplicate rows, extra spaces, mixed date formats, currency signs in numbers, empty rows and one name spelled several ways, fixed in a clean copy with no account. Use when the person asks to clean, tidy, normalize, deduplicate or fix a csv or an export, or a messy list, contacts or orders file.
  - deepcalc-compare-spreadsheets: Spreadsheet compare: the difference between two versions of an Excel or CSV file, cell by cell, with rows added, rows removed, changed numbers and changed formulas, with no account. Use when the person has two spreadsheets and asks what changed, for a diff, which version is newer or right, or to reconcile two lists.
  - deepcalc-financial-model: Financial model in a spreadsheet: a startup or small business forecast with revenue, costs, profit, cash and runway, built from inputs you can change, plus unit economics and break-even. Use when the person asks for a business plan, revenue forecast, SaaS or startup model, cash flow projection, runway, pricing or margin analysis.
  - deepcalc-formulas: Spreadsheet formulas from Deepcalc's docs: what each error value means (#DIV/0!, #N/A, #REF!, #VALUE!, #SPILL! and the rest) and how to fix it, the ideas behind formulas like $ references and spill ranges, the Excel-compatible function reference, and the grid's limits. Use when the person asks why a formula shows an error, how a function works, what $ does in a reference, or how many rows a sheet can hold.
  - deepcalc-history: Deepcalc's history, branches and comments: history for every cell, branches to try an idea, a way back to any earlier version, the Changes tab, and comments that Excel reads too. Use when the person asks to see an older version of a spreadsheet, undo a change, track changes, try an idea without touching the original, review what an assistant changed, or comment on a cell.
  - deepcalc-income-tax: US federal income tax brackets and calculator for 2024, 2025 and 2026: the tax on an income by filing status, marginal and average rate, standard deduction, Social Security and Medicare, in the IRS's own numbers with no account. Use when the person asks what tax they pay on a salary, which bracket they are in, or for the standard deduction.
  - deepcalc-loan-calculator: Loan and mortgage calculator: the monthly payment, total interest and an amortization schedule in a spreadsheet with working formulas, and what extra payments or another rate save. Use when the person asks about a mortgage, car loan, student loan or refinancing, a monthly payment, or how long a debt takes to pay off.
  - deepcalc-onboarding: Deepcalc for someone new: what the Mac, iPhone and iPad app and deepcalc.com do and where to get them, the workbooks Deepcalc's tools can open, making or importing one when there are none, and how changes wait on a branch. Use when the person first asks about Deepcalc, a spreadsheet app for Excel and csv files, or their spreadsheets, or when no workbook is known yet.
  - deepcalc-pricing: Deepcalc's prices: the Mac, iPhone and iPad apps free with no purchase, account plans (Free, Starter, Pro) that differ by how many workbooks they hold, rate limits and support, and the answer when a plan's limit is reached. Use when the person asks whether Deepcalc is free, what a plan gives, how to upgrade, or why a new workbook was refused with a plan cap.
  - deepcalc-public-data: World Bank data for any country: GDP, GDP per capita, population, inflation, life expectancy, unemployment, CO2, debt, exports and more by year since 1960, with currencies and US states, each number with its source and no account. Use when the person asks for a country's or a state's numbers, wants to compare countries over the years, or needs public data in a spreadsheet.
  - deepcalc-sales-tax: US sales tax rate by address, ZIP code, city or state, and economic nexus: where an online seller must register and collect, from the states' own rate files, with no account. Use when the person asks what sales tax to charge, for the sales tax rate of a place, to add tax to orders, or about nexus for Shopify, Stripe, Etsy or Amazon sales.
  - deepcalc-vat: VAT rates for every EU country, standard and reduced, and VAT or GST registration for selling software, apps and digital services abroad (EU OSS, UK, Norway, Switzerland, Australia, Canada, Japan), with no account. Use when the person asks for a VAT rate, to add or remove VAT from a price, or whether they must register for VAT or GST in a country.
  - deepcalc-workbooks: Spreadsheets kept in Deepcalc: read, check and change a workbook, ask what if a number changed, import an Excel or csv file, and share it as a page; changes wait on a branch the person keeps. Use when the person asks what a spreadsheet says or assumes, whether it is right, what if a number changed, or asks to make, import, change or share a workbook.

## Install

In Claude, add Deepcalc from the directory. In Claude Code:

```
/plugin install deepcalc --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Three skills carry a Python script: `check_spreadsheet.py` finds mistakes in a spreadsheet, `clean_csv.py` writes a clean copy of a csv, and `compare_spreadsheets.py` says what changed between two files. Claude runs one only when you ask for that, where Claude itself runs: in its own sandbox in the Claude apps, or on your computer in Claude Code. They use Python's standard library, read only the files you name, open no network connection and install nothing. Only `clean_csv.py` writes, to a new file, never over the one it read. There is no hook.

For your Deepcalc spreadsheets and the public datasets, Claude sends a tool call to https://mcp.deepcalc.com/mcp only when you ask for something Deepcalc does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://deepcalc.com
- Privacy policy: https://deepcalc.com/privacy
- Terms: https://deepcalc.com/terms
- Support: https://deepcalc.com/contact

By system operator (System Operator LLC). MIT license.
