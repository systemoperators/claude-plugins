---
name: bigmission-onboarding
description: "Start with Bigmission: connect it, check the books have something in them, and say what Read Only and Read and File allow. Use when the person first connects Bigmission or asks what it can do."
---

# Start with Bigmission

Call get_company_overview. The first call connects Bigmission: the person signs in on Bigmission's page, picks the company and chooses Read Only or Read and File. Then give the cash and how the month is going, as the tool answers them, with its link.

When the overview has no bank balance yet, call list_connections. With nothing connected, tell the person to connect their bank and Stripe on bigmission.com. Accounts are connected there, never in the chat: Bigmission never takes a key or a password here.

Read Only reads the books and changes nothing. Read and File also lets you suggest a category for a transaction, which waits in To Do until the person confirms it on bigmission.com, and keep a receipt or invoice with add_document. To switch, they connect Bigmission again and choose the other. No tool asks first, and nothing here moves money.

Follow bigmission-books for the work itself, and bigmission-close-month to close a month.
