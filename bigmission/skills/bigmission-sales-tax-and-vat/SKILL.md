---
name: bigmission-sales-tax-and-vat
description: "Sales tax and VAT for a small US software company, as Bigmission tracks them: US economic nexus thresholds by state counted from Stripe sales, when to register and Stripe Tax, EU OSS and UK VAT from the first sale, and who pays VAT on Stripe and App Store sales. Use when the person asks about sales tax nexus, whether they must collect sales tax in a state, VAT on SaaS or app sales to Europe, OSS, reverse charge, or whether Apple handles VAT."
---

# Sales tax and VAT

## US sales tax: economic nexus

Since South Dakota v. Wayfair (2018), a state can require tax collection from an out-of-state seller on sales alone.

- $100,000 of sales into the state in a year in 41 states and DC; $250,000 in Alabama and Mississippi; $500,000 in California, Texas and New York (New York also needs more than 100 sales).
- 15 states and DC also count 200 sales, either one enough (Connecticut needs both).
- Delaware, Montana, New Hampshire and Oregon have no sales tax.
- SaaS sold to consumers is taxable in 19 states and DC, partly in Alabama, Arizona and Mississippi. Register only where the product is taxable and the threshold is crossed.

Bigmission keeps the count from Stripe sales in Taxes › Sales tax: a row per place with its sales against its rule. Then what that means: nothing to do, close, register there, or quarters to file. A place's page has the steps to register and Mark Registered, Turn On Stripe Tax, and each quarter's Mark Filed, Mark Paid and Export CSV. Stripe Tax works out and collects the tax; Bigmission never applies a rate itself.

## EU and UK VAT

- No threshold for a company outside the EU selling digital services to consumers: VAT is owed from the first sale.
- EU: one registration in the non-Union OSS covers all 27 countries, with one quarterly return.
- UK: register with HMRC.
- Selling through Stripe, the company is the merchant of record: it collects the VAT and pays it on the OSS return.
- Selling through Stripe's Managed Payments, Stripe is the merchant of record: it adds 3.5% to its fees and files the tax itself in more than 80 countries, the EU, the UK and the US among them. Elsewhere the tax stays the company's.
- Selling through the App Store, Apple is the merchant of record and pays the VAT; the company reports nothing for it.
- A sale to an EU business is reverse charged: the buyer accounts for the VAT.
- A service bought from an EU or UK supplier carries no VAT for a US company.

Nothing here is tax or legal advice. In this chat, get_tax_summary and list_deadlines give the company's own figures and dates.
