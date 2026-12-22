---
name: deepcalc-sales-tax
description: "US sales tax rate by address, ZIP code, city or state, and economic nexus: where an online seller must register and collect, from the states' own rate files, with no account. Use when the person asks what sales tax to charge, for the sales tax rate of a place, to add tax to orders, or about nexus for Shopify, Stripe, Etsy or Amazon sales."
---

# US sales tax: the rate, and where to register

Free and with no sign-in, from Deepcalc's public datasets data/us-sales-tax and data/us-sales-tax-thresholds.

## The rate for a place

get_sales_tax_rate takes a street address, or a ZIP, or a city and state, and answers the combined state, county, city and district rate. Give the street address when there is one: a ZIP or a city can hold several rates, and the answer names the others. It covers every state with a sales tax but Colorado so far, and says so for Colorado.

For a list of orders, look up each different address once, then fill the rate and the tax into a new column of the person's file. For more than about 30 places, say how many there are and start with the ones that sell most.

Keep every decimal the state publishes (8.1875%, never 8.19%) and say the quarter the rates are from.

## Where a seller must register

check_sales_tax_thresholds takes each state's sales over its period; most count this calendar year or the last one. Give the seller's own sales apart from those through a marketplace (Amazon, Etsy, an app store), and the number of sales where known. It answers over, close or under for each state, with the threshold and the state's own page. Ask for the numbers by state, or add them up from the export the person attaches.

A seller also has to register where it has an office, staff or stock, whatever it sells there: ask once.

## Say with every answer

- The rate or threshold, the place it is for, and the dataset's address: https://deepcalc.com/data/us-sales-tax or https://deepcalc.com/data/us-sales-tax-thresholds
- Whether the item is taxed at all is another question: groceries, clothing, software and shipping differ by state, and these datasets hold rates, not what is exempt.
- Reference numbers, not tax advice. Registering, filing and paying are the person's own steps.

When the data does not answer, say so and name the state's tax office; never fill in a rate from memory.
