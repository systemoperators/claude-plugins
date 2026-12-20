# Basic Money

Basic Money converts bank, credit card and brokerage statement PDFs to Excel or CSV. It checks whether the transactions and opening balance come to the closing balance and shows any difference. The upload page also accepts PDFs locked with a password. You can convert statements and look up bank guides without an account. Conversion results expire after 24 hours. Sign in to open your Basic Money library. Statements you convert from a PDF attached in chat while signed in are saved to your library.

## What the plugin holds

- one MCP server, Basic Money, at https://mcp.basicmoney.app/mcp over streamable HTTP. Public tools work without an account. Tools that access your account open Basic Money's sign-in page (OAuth 2.1) when needed. The plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - basicmoney-adds-up: Explains Basic Money's check that a statement adds up (opening balance plus every transaction equals the closing balance), what it means when a statement is off and by how much, and which statements it can read: PDFs with text, password protected PDFs, not scans. Use when the person asks whether their bank statement is correct, why a statement does not add up or does not balance, or whether a scanned or locked statement can be read.
  - basicmoney-bank-downloads: Explains how to download statement PDFs from a bank, card issuer or broker, step by step from the bank's own help pages: on its website and in its app, how far back statements go and how to get older ones. Use when the person asks how to download bank statements, get statements from Chase, Bank of America, Wells Fargo or another bank, find old statements, or export statements from a broker.
  - basicmoney-excel: Explains getting bank and credit card transactions into Excel or CSV with Basic Money: the columns in every file, how money in and out is signed, several statements on one sheet, and where the download comes from on the site, in the chat and in the iPhone app. Use when the person wants a bank statement in Excel, a PDF bank statement to CSV, a spreadsheet of their transactions for their accountant, taxes or a budget sheet, or asks what columns the export has.
  - basicmoney-investments: Explains Basic Money's investment tools on basicmoney.app: the money-weighted return a person actually earned from broker statements (like XIRR), an investment return calculator, and comparing their own portfolio with Warren Buffett, the S&P 500, the Nasdaq 100, Congress, Cathie Wood or world stocks on the same days. Use when the person asks what return their investments earned, did I beat the S&P 500, compare my portfolio, investment return calculator, or XIRR from broker statements.
  - basicmoney-iphone: Explains the Basic Money iPhone app: add statement PDFs, every account on one page with the balance over the year, card payments with due date and minimum and a reminder before, subscriptions it finds and the ones that went up, Excel and CSV export, sample money, no account and no bank password. Use when the person asks about the Basic Money app, tracking subscriptions or credit card due dates from statements, seeing net worth or all accounts in one place, or an app that does not connect to their bank.
  - basicmoney-onboarding: Starts a person on Basic Money: what the iPhone app and basicmoney.app do with bank, credit card and brokerage statement PDFs, where to get them, what costs nothing, and the first things to ask. Use when the person first asks about Basic Money, a bank statement converter, bank statement to Excel, or a way to see all their accounts from their statements.
  - basicmoney-privacy: Explains where a statement goes with Basic Money: read in the browser on basicmoney.app, kept 24 hours when sent through an assistant, stored encrypted only when a signed-in person keeps it, on the iPhone with no account, and how to delete an account. Use when the person asks whether Basic Money is safe, whether their bank statement is uploaded or stored, who sees it, or how to delete their data.
  - basicmoney-statements: Turns bank, credit card and brokerage statement PDFs into transactions as Excel or CSV, checked to add up, says how to download statements from a bank, and, signed in, reads the accounts, statements and transactions the person kept in Basic Money. Use when the person has a statement to convert or check, asks how to get statements from their bank, or asks about the balances, statements or spending they kept in Basic Money.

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
