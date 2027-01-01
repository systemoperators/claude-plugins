# Bigmission

Ask Claude about your one-person company's books: cash, profit and loss, money by product, taxes and dates. Bigmission keeps them from Mercury, Stripe and App Store Connect.

Try asking:
• How is the month going, and how much cash is there?
• Which of my products made money last month?
• Do I owe estimated tax?

With Read and File, Claude can also file rows, keep receipts and take a change back. It asks you before it writes to Mercury or locks a month, and it never moves money.

Sign in at bigmission.com and connect your accounts in Four Steps to Your Books. Then connect Bigmission in Claude and choose Read Only or Read and File.

## What the plugin holds

- one MCP server, Bigmission, at https://mcp.bigmission.com/mcp over streamable HTTP. Connecting opens Bigmission's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - bigmission-close-month: A month's close in Bigmission: filing what is left, attaching receipts, answering what waits, saying yes to Mercury updates, then locking the month. Use when the person asks to close a month, clear To Do, or get the books ready for their accountant.
  - bigmission-compare: Bigmission compared with QuickBooks, Bench and Pilot for a one-person LLC: who keeps the books, how fresh they are, the month checked against the statement and closed, Schedule C as the year goes, and when each of the others is the better pick. Use when the person asks Bigmission vs QuickBooks, Bench or Pilot, or which bookkeeping software or service fits a one-person company.
  - bigmission-connect: A company's accounts connected to Bigmission on bigmission.com: Mercury with a Read Only token, Stripe, App Store Connect, and the bills that say what each product used, such as Cloudflare and Anthropic. Use when the person asks how to connect their bank, Mercury, Stripe or App Store Connect to Bigmission, why a token is refused, or which accounts Bigmission reads.
  - bigmission-onboarding: Bigmission for someone new: what it does for a one-person US company (books from the bank, Stripe and the App Store, checked against each statement, taxes and dates), where it lives, connecting it, and a first look at the books. Use when the person first connects Bigmission, asks what it can do, or has several companies.
  - bigmission-products: Money by product in Bigmission: the sales, proceeds, costs and profit of each app or SaaS, what sells inside it, what Apple and Stripe take, the company costs, and Cloudflare by product, which product each Cloudflare resource is for and what looks unused. Use when the person asks which product makes money, profit per app, unit economics, which product a cost belongs to, or what cloud resources they could turn off.
  - bigmission-receipts: Receipts and invoices kept in Bigmission, each matched to its bank row with what it was for. Use when the person drops receipts in the chat, asks you to find missing ones in their mail or files, asks which charges still have no receipt, or when you just bought something for them.
  - bigmission-sales-tax-and-vat: Sales tax and VAT for a small US software company, as Bigmission tracks them: US economic nexus thresholds by state counted from Stripe sales, when to register and Stripe Tax, EU OSS and UK VAT from the first sale, and who pays VAT on Stripe and App Store sales. Use when the person asks about sales tax nexus, whether they must collect sales tax in a state, VAT on SaaS or app sales to Europe, OSS, reverse charge, or whether Apple handles VAT.
  - bigmission-year-end: The year made ready for taxes in Bigmission: the tax owed so far, the dates coming up, the year's statements and what the accountant gets. Use when the person asks about taxes, estimated payments, the year's profit, or what to send their accountant.

## Install

In Claude, add Bigmission from the directory. In Claude Code:

```
/plugin install bigmission --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.bigmission.com/mcp only when you ask for something Bigmission does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://bigmission.com/docs/chatgpt-and-claude
- Privacy policy: https://bigmission.com/privacy
- Terms: https://bigmission.com/terms
- Support: https://bigmission.com/about

By system operator (System Operator LLC). MIT license.
