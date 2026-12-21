# Deepcalc

Ask about your spreadsheets in Deepcalc and get answers from the actual cells: what a model assumes, whether a total leaves out a row, what happens to cash if growth changes. Claude reads your workbooks, runs the same checks as the Check tab in Deepcalc, and tries numbers on a copy without writing anything. Give it an .xlsx or .csv and it opens it as a private workbook. When it changes cells, the changes go on a branch of their own, never into the workbook itself: you keep them or not in Changes, on the web or in Deepcalc for Mac. Keeping a branch, deleting one and publishing ask you first, every time. It also reads public datasets with no sign-in: the World Bank's GDP, population, life expectancy, inflation and CO2 for every country, plus currencies, US states and US sales tax. Every number comes with its source.

## What the plugin holds

- one MCP server, Deepcalc, at https://mcp.deepcalc.com/mcp over streamable HTTP. Connecting opens Deepcalc's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - deepcalc-apps: Deepcalc's apps and which does what: the Mac app for xlsx and csv files with Quick Look in Finder, the iPhone and iPad app with its formula key row, and deepcalc.com in the browser; working with no account, and signing in to have the same spreadsheets on every device. Use when the person asks for a spreadsheet app for Mac or iPhone, how to open or edit Excel or csv files, an alternative to Excel or Numbers, or how to get a file into Deepcalc.
  - deepcalc-formulas: Spreadsheet formulas from Deepcalc's docs: what each error value means (#DIV/0!, #N/A, #REF!, #VALUE!, #SPILL! and the rest) and how to fix it, the ideas behind formulas like $ references and spill ranges, the Excel-compatible function reference, and the grid's limits. Use when the person asks why a formula shows an error, how a function works, what $ does in a reference, or how many rows a sheet can hold.
  - deepcalc-history: Deepcalc's history, branches and comments: history for every cell, branches to try an idea, a way back to any earlier version, the Changes tab, and comments that Excel reads too. Use when the person asks to see an older version of a spreadsheet, undo a change, track changes, try an idea without touching the original, review what an assistant changed, or comment on a cell.
  - deepcalc-onboarding: Deepcalc for someone new: what the Mac, iPhone and iPad app and deepcalc.com do and where to get them, the workbooks Deepcalc's tools can open, making or importing one when there are none, and how changes wait on a branch. Use when the person first asks about Deepcalc, a spreadsheet app for Excel and csv files, or their spreadsheets, or when no workbook is known yet.
  - deepcalc-pricing: Deepcalc's prices: the Mac, iPhone and iPad apps free with no purchase, account plans (Free, Starter, Pro) that differ by how many workbooks they hold, rate limits and support, and the answer when a plan's limit is reached. Use when the person asks whether Deepcalc is free, what a plan gives, how to upgrade, or why a new workbook was refused with a plan cap.
  - deepcalc-public-data: Deepcalc's public datasets, read with no sign-in: World Bank indicators, countries, currencies, US states, US sales tax, US federal income tax brackets and EU VAT rates, each number with its source; a few countries compared over time, published as a page when asked. Use when the person asks for a country's or a US state's numbers, a currency, a sales tax, income tax or VAT rate, or to compare places over the years.
  - deepcalc-workbooks: Deepcalc workbooks: reading, checking and changing them, trying numbers without writing, what a branch changes, keeping or deleting it, and publishing a workbook when asked. Use when the person asks what a spreadsheet says or assumes, whether it is right, what if a number changed, or asks to make, import, change or share a workbook.

## Install

In Claude, add Deepcalc from the directory. In Claude Code:

```
/plugin install deepcalc --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.deepcalc.com/mcp only when you ask for something Deepcalc does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://deepcalc.com
- Privacy policy: https://deepcalc.com/privacy
- Terms: https://deepcalc.com/terms
- Support: https://deepcalc.com/contact

By system operator (System Operator LLC). MIT license.
