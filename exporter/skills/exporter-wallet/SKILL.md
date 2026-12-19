---
name: exporter-wallet
description: "Read the person's Apple Wallet as Markdown files from Exporter: card transactions month by month from Exporter for iPhone (with CSV), and passes and orders from Exporter for Mac. Use when asked what they spent in a month or on a category or shop, an Apple Card or Apple Cash transaction, a boarding pass or ticket, an order's tracking, or how to export Wallet to Markdown or CSV."
---

# Wallet with Exporter

Two apps, two kinds of file:
- Exporter for iPhone: transactions, one Markdown and one CSV file per month, where Apple gives Wallet's card data to apps (FinanceKit).
- Exporter for Mac: passes (boarding passes, tickets, cards) and orders from Wallet's Orders.

## Through Exporter's tools

Call list_sources. If it names wallet from a Mac, that Mac backs its passes and orders up to Exporter Cloud (Cloud Backup, All cloud). Then search_files with source wallet and a shop, an airline or an event, and read_file. The iPhone's transaction files are not in Exporter Cloud, so this connection cannot read them. Say so when asked about spending.

## In Claude Code on a Mac

- iPhone files in iCloud Drive › Exporter are on the Mac at ~/Library/Mobile Documents/iCloud~dev~exporter~app/Documents/Wallet. There is no command for them: the iPhone writes them.
- For the Mac's passes: `exporter status --json`, `exporter list dests --json` for the folder, `exporter search "<airline, shop or event>" --app wallet`, and when the app is closed `exporter sync wallet --json --quiet` (an older command: `--source wallet`). If `exporter` is not found, follow exporter-onboarding.
- For sums, read the month's .csv rather than adding up the Markdown.

## The files

- Transactions: Wallet/2026-11.md and Wallet/2026-11.csv. Front matter: month, transactions, accounts, currency, spent, received. ## By Category, ## By Merchant, then ## Transactions, a table of date, merchant, category, amount (money out negative), status, account. The CSV has the same columns. Declined payments and memos are listed but never added up.
- Passes: wallet-export/<day> <name>.md (Wallet in iCloud Drive › Exporter). Front matter: kind (flight, transit, event, card), date, organization, transit, expires, voided. The body has the pass's fields, ## Back, ## Where and ## Barcode.
- Orders: wallet-export/orders/<day> <shop>.md with merchant, status, total, currency, carrier, tracking, expected, delivered, return_by; ## Items, ## Payment, ## Shipping, ## Returns.

This is financial data: give only what was asked. Exporter only reads and cannot move money.
