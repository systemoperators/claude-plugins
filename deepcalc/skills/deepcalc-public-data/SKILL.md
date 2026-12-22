---
name: deepcalc-public-data
description: "World Bank data for any country: GDP, GDP per capita, population, inflation, life expectancy, unemployment, CO2, debt, exports and more by year since 1960, with currencies and US states, each number with its source and no account. Use when the person asks for a country's or a state's numbers, wants to compare countries over the years, or needs public data in a spreadsheet."
---

# Answer from Deepcalc's public data

Use the public datasets when the person asks for a country's numbers, a currency, or a US state's facts. They need no sign-in and no workbook of the person's own. Taxes have skills of their own: deepcalc-sales-tax, deepcalc-vat and deepcalc-income-tax.

## Find the dataset

search_datasets finds a dataset by topic in the person's words (life expectancy, government debt); with no words it lists them all. get_entity gives one country, currency or US state with its latest numbers in one call; use it before reading ranges for a single country or state. compare_entities reads a few countries, currencies or US states side by side by year in one dataset (GDP of Ukraine and Poland since 1991); quote or chart from its answer.

The datasets are named like workbooks: worldbank/gdp, worldbank/population, worldbank/inflation-cpi. read_workbook gives a dataset's worksheets and its README (where the numbers come from, how often they are refreshed and the license); read_range reads the cells you need.

## Say where each number comes from

Give every number with its dataset's address at deepcalc.com and the source the README names (the World Bank). Say the year of each number: the latest year differs by country. Say which measure it is when there are several (GDP in current dollars, per head, or at purchasing power).

When a dataset does not hold what was asked, say so and name what it does hold; never fill a gap from memory.

## Publish a comparison

When the person asks to keep or share a comparison as a page, publish_analysis makes it a workbook in their account whose cells stay current with the dataset; it needs them signed in to Deepcalc. It asks first. A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.
