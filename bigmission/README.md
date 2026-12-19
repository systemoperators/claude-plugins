# Bigmission

The books, taxes and dates of a one-person company, kept for you. Bigmission reads your bank, Stripe and the App Store, files every row, checks the books against each statement to the cent, and puts what needs you on one list.

Connect it here and ask: how the month is going and how much cash there is, what you paid someone and how each row is filed, the profit and loss of a month or a year, what each product brought in after fees and costs, which dates are coming up, whether you owe estimated tax, and whether your connections are syncing. Every answer is the number bigmission.com shows, with a link to the page.

Allow Read and File, and it also does what To Do asks: files rows, keeps the receipts you hand it and matches each to its row, answers the questions about your company, syncs your accounts, and takes a change back. Each shows in Activity as yours, with Undo. A Mercury update and locking a month ask you first. One connection can read several of your companies. It never moves money or connects an account.

## What the plugin holds

- one MCP server, Bigmission, at https://mcp.bigmission.com/mcp over streamable HTTP. Connecting opens Bigmission's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - bigmission-close-month: Close a month of the books with Bigmission: file what is left, attach receipts, answer what waits, say yes to Mercury updates, then lock the month. Use when the person asks to close a month, clear To Do, or get the books ready for their accountant.
  - bigmission-onboarding: Start with Bigmission: connect it, check the books have something in them, and say what it can do. Use when the person first connects Bigmission, asks what it can do, or has several companies.
  - bigmission-receipts: Keep a pile of receipts and invoices with Bigmission, each matched to its bank row. Use when the person drops receipts or invoices in the chat, forwards a batch, or asks which charges still have no receipt.
  - bigmission-year-end: Get the year ready for taxes with Bigmission: the tax owed so far, the dates coming up, the year's statements and what the accountant gets. Use when the person asks about taxes, estimated payments, the year's profit, or what to send their accountant.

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
