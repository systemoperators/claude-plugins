---
name: bigmission-products
description: "Explains money by product in Bigmission: what each app or SaaS brought in, its costs, processor fees and ads, the margin it kept and its MRR, how a payee's costs and shared bills are split by usage, and Cloud Costs, which product each Cloudflare resource is for and what looks unused. Use when the person asks which product makes money, profit per app, unit economics, how to split the Cloudflare or AI bill across products, or what cloud resources they could turn off."
---

# Money by product

Products in Bigmission has one table, By Product: a line per product with where it sells, who pays and its MRR now. Then come its revenue, its costs with its processor's fees, ads when any line has some, and the margin left. The company's own line holds the costs no product carries yet. The period is Last Month, Last 3 Months, Year to Date, or any month or year.

## Giving costs to a product

- Under the table, each payee whose costs no product carries yet gets a pick: the company, a product, or split by usage. The pick is kept for every row from that payee after.
- Split by Usage divides a Cloudflare, Anthropic or PlanetScale bill so each product carries its share.
- An ad network's charges: "Which app are these ads for?" on To Do, answered here with set_payee_product.

## A product's page

Its move in a sentence, revenue by month, and whether more advertising pays for an app with downloads. Subscribers when it sells on Stripe, and what it costs down to what it kept: fees, its own costs and its share of each bill. Beside them: what would change if the person stopped working on it, and its share of every app's money this year.

## Cloud Costs

Products › Cloud Costs splits the Cloudflare bill across the products: what the resources explain, the plan fees and usage no resource carries. Chips pick the resources. No Product Yet offers Pin to the likely product, or Keep Every Guess; Pinned has the rest. Unused lists each unused resource with why, and what removing it saves a month. A product rule gives a product every resource whose name or zone matches some words, so a new worker or bucket lands on its own. A pin beats a rule.

## In this chat

list_products gives every product's figures for a period and get_product one product's page; give each figure as Bigmission's, with its link. Pins, rules and splits are set on bigmission.com.
