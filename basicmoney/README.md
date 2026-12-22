# Basic Money

Turn bank, credit card and brokerage statement PDFs into Excel or CSV with Claude, each one checked to add up. Signed in, ask about the statements in your Basic Money library too.

Try asking:
• Turn this statement into a spreadsheet.
• Does my bank statement add up?
• How do I download my statements from Chase?

Claude never asks for a bank password and cannot move money. A converted statement is deleted after 24 hours, unless you are signed in and keep it in your library.

Converting statements is free and needs no account. Ask Claude to convert one, then drop the PDF on the page it gives you. To keep statements, sign in on basicmoney.app.

## What the plugin holds

- one MCP server, Basic Money, at https://mcp.basicmoney.app/mcp over streamable HTTP. Public tools work without an account. Tools that access your account open Basic Money's sign-in page (OAuth 2.1) when needed. The plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - basicmoney-adds-up: Basic Money's check that a statement adds up (opening balance plus every transaction equals the closing balance), what it means when one is off and by how much, and which statements it reads: PDFs with text and locked PDFs, not scans. Use when the person asks whether their bank statement is correct, why a statement does not add up or does not balance, or whether a scanned or locked statement can be read.
  - basicmoney-bank-downloads: Downloading statement PDFs from a bank, card issuer or broker: the bank's own steps on its website and in its app, how far back statements go, and how to get older ones. Use when the person asks how to download bank statements, get statements from Chase, Bank of America, Wells Fargo or another bank, find old statements, or export statements from a broker.
  - basicmoney-excel: Bank and credit card transactions in Excel or CSV with Basic Money: the columns in every file, how money in and out is signed, several statements on one sheet, and where to download it on the site, in the chat and in the iPhone app. Use when the person wants a bank statement in Excel, a PDF bank statement to CSV, a spreadsheet of their transactions for their accountant, taxes or a budget sheet, or asks what columns the export has.
  - basicmoney-investments: Basic Money's investment tools on basicmoney.app: the money-weighted return a person earned from broker statements (like XIRR), an investment return calculator, and their own portfolio against Warren Buffett, the S&P 500 or Congress on the same days. Use when the person asks what return their investments earned, did I beat the S&P 500, compare my portfolio, investment return calculator, or XIRR from broker statements.
  - basicmoney-iphone: The Basic Money iPhone app: every account from statement PDFs on one page with the balance over the year, card payments with a reminder before they are due, subscriptions and the ones that went up, and Excel and CSV export, with no account and no bank password. Use when the person asks about the Basic Money app, tracking subscriptions or credit card due dates from statements, seeing net worth or all accounts in one place, or an app that does not connect to their bank.
  - basicmoney-onboarding: Basic Money for someone new: what the iPhone app and basicmoney.app do with bank, credit card and brokerage statement PDFs, where to get them, what costs nothing, and the first things to ask. Use when the person first asks about Basic Money, a bank statement converter, bank statement to Excel, or a way to see all their accounts from their statements.
  - basicmoney-privacy: Where a statement goes with Basic Money: read in the browser on basicmoney.app, kept 24 hours when sent through an assistant, stored encrypted only when a signed-in person keeps it, on the iPhone with no account, and deleting an account. Use when the person asks whether Basic Money is safe, whether their bank statement is uploaded or stored, who sees it, or how to delete their data.
  - basicmoney-statements: Bank, credit card and brokerage statement PDFs with Basic Money: their transactions as Excel or CSV, checked to add up, a bank's steps to download statements, and, signed in, the accounts, statements and transactions the person kept. Use when the person has a statement to convert or check, asks how to get statements from their bank, or asks about the balances, statements or spending they kept in Basic Money.

## Install

In Claude, add Basic Money from the directory. In Claude Code:

```
/plugin install basicmoney --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.basicmoney.app/mcp only when you ask for something Basic Money does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://basicmoney.app
- Privacy policy: https://basicmoney.app/privacy
- Terms: https://basicmoney.app/terms
- Support: https://basicmoney.app/contact

By system operator (System Operator LLC). MIT license.
