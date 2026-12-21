---
name: bigmission-close-month
description: "A month's close in Bigmission: filing what is left, attaching receipts, answering what waits, saying yes to Mercury updates, then locking the month. Use when the person asks to close a month, clear To Do, or get the books ready for their accountant."
---

# Close the month

1. list_todo. Each item names the tool that answers it (answer_with) and the ids it takes, with Bigmission's pick and why.
2. Rows to file: ask the person, one payee at a time, giving Bigmission's pick first. file_transaction with apply_to counterparty when they mean every row from that payee. "Mine, by Mistake" (cat_owner_mistake) is the owner's own purchase on the company card. A category the person chose themselves asks first: relay the question, and call again with the confirm code only after they say yes.
3. Ad networks: "Which app are these ads for?" is set_payee_product.
4. Receipts Bigmission matched: attach_document. A new receipt the person hands you: add_document.
5. Mercury updates waiting: say what each writes to the bank. approve_mercury_update answers a confirm code first; call again with it only after the person says yes. A no is refuse_mercury_update.
6. When the month's items are gone, get_statements for the month, then close_month. It asks first with the month's figures; after the person's yes, call again with the code. If something still stops it, the answer says what.

Report each figure as Bigmission's, with its link. list_changes shows what was done; undo_change takes one back. Nothing here is tax or legal advice.
