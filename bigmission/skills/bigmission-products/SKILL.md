---
name: bigmission-products
description: "Money by product in Bigmission: the sales, proceeds, costs and profit of each app or SaaS, what sells inside it, what Apple and Stripe take, the company costs, and Cloudflare by product, which product each Cloudflare resource is for and what looks unused. Use when the person asks which product makes money, profit per app, unit economics, which product a cost belongs to, or what cloud resources they could turn off."
---

# Money by product

Products in Bigmission has one table, By Product: a line per product with where it sells, who pays and its MRR now. Then come its sales (what customers paid), its proceeds (what is left after the sales tax and the stores' fees), its ads, its other costs and its profit. The company costs come off once, under the products. The period is This Month, Last Month, the last 3, 6 or 12 months, Year to Date, or any month or year.

## Giving costs to a product

- A product pays only what would stop if it closed: its ads, its own bills, and what it used of Cloudflare or Anthropic on top of the plan. Nothing is divided by size.
- Company costs, the tab beside Products, lists every other bill. A product picked beside one takes it, for every row from that payee after.
- An ad network's charges: "Which app are these ads for?" on To Do, answered here with set_payee_product.

## A product's page

This month so far beside the month before, the year and its share of all proceeds, its purchases and downloads. Where the money went runs from the sales, over the sales tax and each fee of Apple's or Stripe's, to the proceeds, and over its ads and costs to its profit. What sells lists what customers bought in each app and Stripe account, at which price. Apps and accounts says why each one counts for the product, and Move sends it to another. Then its sales or proceeds over time, and its subscribers when it sells on Stripe. When its last full month brought less than half of its best month this year, the page says so first.

## Cloudflare by product

Payees › Cloudflare › Cloudflare by product shows what each product used: what the resources explain, the plan fees and usage no resource carries. Chips pick the resources. No Product Yet offers Pin to the likely product, or Keep Every Guess; Pinned has the rest. Unused lists each unused resource with why, and what removing it saves a month. A product rule gives a product every resource whose name or zone matches some words, so a new worker or bucket lands on its own. A pin beats a rule.

## In this chat

list_products gives every product's figures for a period and get_product one product's page; give each figure as Bigmission's, with its link. Pins, rules and who a cost is for are set on bigmission.com.
