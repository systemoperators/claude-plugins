---
name: deepcalc-vat
description: VAT rates for every EU country, standard and reduced, and VAT or GST registration for selling software, apps and digital services abroad (EU OSS, UK, Norway, Switzerland, Australia, Canada, Japan), with no account. Use when the person asks for a VAT rate, to add or remove VAT from a price, or whether they must register for VAT or GST in a country.
---

# VAT rates, and where a seller abroad must register

Free and with no sign-in, from Deepcalc's public datasets.

## A rate in the EU

data/eu-vat-rates holds the 27 member states from the European Commission's own database, read again every month. read_range on its rates worksheet (A1:J28) gives each country's standard, reduced, super-reduced and parking rates. The categories worksheet says what each reduced rate covers, with the country's note: read it before calling a book, a meal or a medicine reduced.

- Add VAT: price × (1 + rate). Take it out of a price that includes it: price ÷ (1 + rate), never price × (1 − rate).
- Digital services sold to consumers are taxed at the customer's country's rate.
- A sale to a business in another EU country is usually reverse charged: say so when the buyer has a VAT number, and that the invoice must say it.

## Registering from abroad

data/vat-registration-rules (rules worksheet, A1:O11) says when a seller with no presence in a country must register to sell digital services to consumers there. Each row gives the threshold (or none, from the first sale), the scheme, how often to file, and the tax office's own page. It holds the EU's non-Union OSS, the UK, Norway, Switzerland, the United Arab Emirates, Australia, Canada, Japan, Singapore and South Korea. It is about digital services, not goods.

- A threshold may count more than sales in that country: Switzerland counts worldwide turnover. Read the row's own words.
- Its review column says when a row is not fully checked (needs_review): pass that on.
- Sales through an app store or a marketplace usually count to the store: ask how they sell.

## Say with every answer

The rate or rule, its date, and the dataset's address: https://deepcalc.com/data/eu-vat-rates or https://deepcalc.com/data/vat-registration-rules. For another country, say these datasets do not hold it; never fill in a rate from memory. Reference numbers, not tax advice.
