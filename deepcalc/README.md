# Deepcalc

Ask about your spreadsheets in Deepcalc and get answers from the actual cells: what a model assumes, whether a total leaves out a row, what happens to cash if growth changes. Claude reads your workbooks, runs the same checks as the Check tab in Deepcalc, and tries numbers on a copy without writing anything. Give it an .xlsx or .csv and it opens it as a private workbook. When it changes cells, the changes go on a branch of their own, never into the workbook itself: you keep them or not in Changes, on the web or in Deepcalc for Mac. Keeping a branch, deleting one and publishing ask you first, every time. It also reads public datasets with no sign-in: the World Bank's GDP, population, life expectancy, inflation and CO2 for every country, plus currencies, US states and US sales tax. Every number comes with its source.

## What the plugin holds

- one MCP server, Deepcalc, at https://mcp.deepcalc.com/mcp over streamable HTTP. Connecting opens Deepcalc's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - deepcalc-onboarding: Starts a person on Deepcalc: finds the workbooks this connection can open, offers to make or import one when there are none, and says how changes wait on a branch. Use when the person first asks about their spreadsheets in Deepcalc, or no workbook is known yet.
  - deepcalc-public-data: Answers from Deepcalc's public datasets with no sign-in: World Bank indicators, countries, currencies, US states, US sales tax, the US federal income tax brackets and EU VAT rates, each number with its source; compares a few countries over time and publishes the comparison as a page when asked. Use when the person asks for a country's or a US state's numbers, a currency, a sales tax, income tax or VAT rate, or to compare places over the years.
  - deepcalc-workbooks: Reads, checks and changes Deepcalc workbooks, tries numbers without writing, shows what a branch changes, keeps or deletes it, and publishes a workbook when asked. Use when the person asks what a spreadsheet says or assumes, whether it is right, what if a number changed, or asks to make, import, change or share a workbook.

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
