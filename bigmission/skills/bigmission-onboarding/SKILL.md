---
name: bigmission-onboarding
description: "Starts a person on Bigmission: what it does for a one-person US company (books from the bank, Stripe and the App Store, checked against each statement, taxes and dates), where it lives, then connects it, checks the books have something in them and says what it can do. Use when the person first connects Bigmission, asks what it can do, or has several companies."
---

# Start with Bigmission

Bigmission keeps the books, taxes and dates of a one-person US company: an LLC whose profit goes on the owner's Schedule C. It reads the bank (Mercury), Stripe and App Store Connect and files every row into a category. It checks each month against the bank's statement to the cent and puts what needs the owner on one list, To Do. It reads; it never moves money.

## The apps

- Bigmission, on the web: a small company's books, money by product and taxes.
  - Site: https://bigmission.com/?ref=bigmission-plugin

Give the person these links when they ask where to get an app or what it costs. Prices differ by App Store country and on the site, so never quote a number: send them to the Free and Pro page.

Bigmission is not sold yet: it has no price, so never quote one.

## First things to try

- "How is the month going, and how much cash is there?"
- "What did each product bring in last month after fees and costs?"
- "Which dates are coming up, and do I owe estimated tax?"

## Connecting

Call get_company_overview. The first call connects Bigmission: the person signs in on Bigmission's page, ticks the companies it may read and chooses Read Only or Read and File. Then give the cash and how the month is going, as the tool answers them, with its link.

With several companies, list_companies shows them side by side; name one as company in any other tool. A transaction, document or change id already belongs to one company and needs no company.

When the overview has no bank balance yet, call list_connections: it gives the page to connect each account. Accounts are connected on bigmission.com, never in the chat: never take a key or a password here.

Then get_company_profile: what kind of company it is and how it is taxed. Ask its open questions one at a time and answer each with answer_company_question; the answers decide which dates and taxes apply.

Read Only reads the books. Read and File also files rows, keeps receipts, answers To Do and syncs accounts; each change shows in Activity as the person's, through you, and undo_change takes it back. To switch, they connect Bigmission again. Nothing here moves money. Nothing here is tax or legal advice.

## Available tools

| Read tool | Returns |
|---|---|
| list_companies | each company this connection reads: its name and handle, its cash, this month so far and how much waits on To Do |
| get_company_profile | the company record as Company › Profile shows it: its type and how it is taxed, where and when it was formed, its owner, what else is known with why, and the questions still open with what each answer changes |
| get_company_overview | what Company, Home and To Do show: the cash in the bank and when it was read, the burn a month over the last full months and the runway it gives with the day the cash reaches zero, the year so far in and out, where most money went, MRR and paying customers, this month so far and the last three months as Months counts them, what needs the person and the next date |
| list_todo | To Do as the page lists it: the rows to file, what waits on the person and the questions about the company, each with its amount, its date, Bigmission's pick and why, the tool that answers it and its ids, and what is stopped or overdue |
| search_transactions | the ledger's rows that match, newest first, each dated the day it counts in the books, with its category and what filed it; the money in and out they make in the books, as the Ledger page adds it, and how many wait to be filed; more than the limit answers a next cursor |
| get_transaction | one row as its page shows it: its category, what put it there and what that changes, the suggested category when it waits, the receipts matched to it, the rows it is linked to, a payout's parts and the counterparty's year so far |
| get_statements | one statement for a month or a year: the profit and loss (income and expenses by category, then net), or the balance sheet or trial balance at the period's end; closed months as their close recorded them, open months as they stand, and which parts of it are closed |
| list_products | each product's revenue, its own costs with its processor's fees, its ads and the margin left for a month or a year, the company's line for the costs no product carries yet, and the total |
| get_product | one product for a month (the last full one when left out): its revenue, MRR, subscribers and free trials, purchases and downloads, its costs with why, the shared bills the company still carries for it, and its revenue each month from January |
| list_categories | every category a row can be filed under, each with its type, the tax form line it lands on in words and what it holds this year |
| list_documents | the company's documents, newest first: receipts and invoices, bank statements and company papers, each with its folder, when it was added, whether it is read and verified, and the row it is matched to |
| get_document | one document as its page shows it: what the reader found in it, each fact with its state (verified, to verify, retracted), what in the books reads those facts and the row it is matched to; an EIN, SSN or account number among them is cut to its last four |
| list_deadlines | what the company owes next and when, in date order: each open obligation with what it asks and where, the amount when known, overdue ones first; the dates that wait on a question about the company; what it does not owe and why |
| get_tax_summary | one tax year: the estimated tax, the profit and the pace, the quarters with what each owes and whether it is paid, Schedule C by line, and sales tax by place with each place's rule and what it means |
| list_connections | each connected source (Mercury, Stripe, App Store Connect, Cloudflare and the rest): its account by its last four or its name, what it feeds in the books, when it last synced and, when it stopped, what is wrong in words; never a key |
| list_changes | Activity's changes, newest first: what changed in the books and who did it (you, you through an assistant, a rule, Bigmission, Mercury), the month it counts in, a Mercury update's state, and which can be undone |

| Write tool | What it does | Asks first |
|---|---|---|
| file_transaction | File a row | No |
| set_payee_product | Set a payee's app | No |
| add_document | Add a receipt or invoice | No |
| attach_document | Attach a document to a row | No |
| answer_company_question | Answer a company question | No |
| approve_mercury_update | Approve Mercury updates | Yes |
| refuse_mercury_update | Refuse Mercury updates | No |
| close_month | Lock a month | Yes |
| sync_connection | Sync a connection | No |
| undo_change | Undo a change | No |

A tool that asks first never acts on its first call. That call answers what would happen and a confirm code: tell the person in plain words, and call again with the same arguments and confirm set to that code only after they say yes. Where the app asks the person in a form instead, their Yes there lets the call go on.
