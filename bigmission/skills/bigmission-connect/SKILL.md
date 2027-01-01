---
name: bigmission-connect
description: "A company's accounts connected to Bigmission on bigmission.com: Mercury with a Read Only token, Stripe, App Store Connect, and the bills that say what each product used, such as Cloudflare and Anthropic. Use when the person asks how to connect their bank, Mercury, Stripe or App Store Connect to Bigmission, why a token is refused, or which accounts Bigmission reads."
---

# Connect accounts to Bigmission

Every account is connected on bigmission.com, never in the chat. A new company starts on Four Steps to Your Books: the name and state, the bank, the sales, what happens next. Later every account is on Accounts, in the sidebar. Each asks for a key the person makes in that provider's own settings. Bigmission reads; it does not move money. Never take a key or a password in the chat.

## Mercury, the bank

1. In Mercury's settings, make an API token with Read Only access and no IP list. Bigmission reads from servers whose addresses change, so a token tied to an IP list is refused.
2. Paste it in the bank step, or on Accounts, Connect beside Mercury.

The first sync brings every row Mercury has, and the receipts Mercury already holds follow, each on its row. Mercury's monthly statements arrive in Files by themselves, and each month is checked against its statement.

## Sales

- Stripe: sign in to Stripe, or a restricted key with read access. Sales, subscriptions and payouts, each product's MRR, and each payout matched to its Mercury deposit. Several Stripe accounts connect one by one.
- App Store Connect: the Issuer ID and Key ID (Users and Access, Integrations), the vendor number (Payments and Financial Reports), and the .p8 file's contents, which Apple shows once. What customers paid in each app, and what Apple leaves.

## Bills, by product

- Cloudflare: the account ID and a token that reads analytics, billing, tags and resources; each resource's cost lands on Cloudflare by product.
- Anthropic: an admin key from the Claude Console; the AI cost per product, by workspace.

## In this chat

list_connections says what is connected, whether it syncs, and the page to connect each account.
