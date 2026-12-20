---
name: exporter-wallet
description: "Read the person's Apple Wallet as Markdown files from Exporter: card transactions month by month from Exporter for iPhone (with CSV), and passes and orders from Exporter for Mac. Use when asked what they spent in a month or on a category or shop, an Apple Card or Apple Cash transaction, a boarding pass or ticket, an order's tracking, or how to export or back up Wallet to Markdown or CSV."
---

# Wallet with Exporter

Two apps, two kinds of file:
- Exporter for iPhone: transactions, one Markdown and one CSV file per month. Apple gives apps Wallet's card data for Apple Card, Apple Cash and Savings in the US, and the bank accounts Wallet connects in the UK.
- Exporter for Mac: passes (boarding passes, tickets, cards) and orders from Wallet's Orders.

## In Claude or ChatGPT

Exporter's connector, the Exporter tools in Claude or ChatGPT, reads Linear and Notion only. It cannot read Wallet: the transactions stay in the iPhone's folder and the passes in a folder on the Mac. Say so, and read them on a Mac, in Claude Code, Codex or a terminal (below).

## In Claude Code, Codex or a terminal on a Mac

- The iPhone's files in iCloud Drive › Exporter are on the Mac at ~/Library/Mobile Documents/iCloud~dev~exporter~app/Documents/Wallet. There is no command for them: the iPhone writes them.
- For the Mac's passes: `exporter status --json`, `exporter list dests --json` for the folder, `exporter search "<airline, shop or event>" --app wallet`, and when the app is closed `exporter sync wallet --json --quiet` (an older command: `exporter sync --source wallet`).
- For sums, read the month's .csv rather than adding up the Markdown.
- If `exporter` is not found, see Get Exporter below.

## The files

- Transactions: Wallet/2026-11.md and Wallet/2026-11.csv. Front matter: month, transactions, accounts, currency, spent, received. ## By Category, ## By Merchant, then ## Transactions, a table of date, merchant, category, amount (money out negative), status, account. The CSV has the same columns. Declined payments and memos are listed but never added up.
- Passes: `wallet-export/<day> <name>.md` (Wallet in iCloud Drive › Exporter). Front matter: kind (flight, transit, event, card), date, organization, transit, expires, voided. The body has the pass's fields, ## Back, ## Where and ## Barcode.
- Orders: `wallet-export/orders/<day> <shop>.md` with merchant, status, total, currency, carrier, tracking, expected, delivered, return_by; ## Items, ## Payment, ## Shipping, ## Returns.

This is financial data: give only what was asked. Exporter only reads and cannot move money.

## Get Exporter

- Exporter for Mac comes from the Mac App Store, https://apps.apple.com/app/id6741618455, or as a download from https://exporter.dev/download, unlocked with a license key bought there. Both are the same app; a Mac has one of them at a time.
- The `exporter` command: in the App Store app, press Copy Install Command on the Command Line card and paste the line in Terminal (it may ask for the password). The downloaded app installs the command itself: press Install on the Command Line card, and it goes in /usr/local/bin.
- Exporter for iPhone comes from the App Store: https://apps.apple.com/app/id6821963230.
