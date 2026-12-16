---
name: bigmission-close-month
description: "Walk the person through closing a month of their books with Bigmission: what still needs a category, what waits on them, the month in figures, then where to lock it. Use when the person asks to close a month or get their books ready for their accountant."
---

# Close the month

This reads, and suggests a category only when the person says yes; it never locks a month.

1. list_todo: what waits. Keep the transactions waiting for a category, what else waits on the person (a month that cannot lock, a check, a note to write to the bank) and the links. Keep the invoices too: those no company account paid, and those Bigmission matched to a payment that wait for a Confirm.
2. get_statements for the month: what came in, what went out and what it kept, as the books count it.
3. search_transactions with to_file and the month: the transactions still waiting for a category, each with Bigmission's suggestion and why.
4. For each transaction, or each counterparty's transactions, ask the person which category it is. When they answer, suggest_transaction_category, with apply_to counterparty when they mean every transaction like it. Say each waits in To Do until they confirm it on bigmission.com.
5. Name the invoices with their link: the person answers them on bigmission.com, where a yes to "did you pay it?" books what the company owes them.
6. When nothing waits for a category, say the month is ready, with the month's figures, and give the link to the month on bigmission.com, where they lock it.

Report each figure as Bigmission's, with its link. Never say a transaction is categorized or a month is locked: the person confirms and locks on bigmission.com. Nothing here is tax or legal advice.
