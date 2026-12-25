---
name: basicdocs-documents
description: "An invoice, a receipt, an estimate, a timesheet, a résumé or a cover letter made from what the person says in the chat. A PDF made on basicdocs.app that they check and download, and change when they ask. Use when the person wants a document of their own made or changed: an invoice, receipt or quote for a client, a résumé, a cover letter."
---

# Documents with Basic Docs

Use Basic Docs when the person wants an invoice, a receipt, an estimate, a timesheet, a résumé or a cover letter made as a PDF. Writing the words alone, with no document asked for, does not need Basic Docs.

## Pick the template

list_templates gives each template with its fields: each field's key, its words, and whether it takes text, a number, one of a few choices, or a list of rows (an invoice's items).

## Make it

First ask for what the template needs that the person has not said: who it is to, the items and prices, the dates. Then call create_pdf with the template's id and the entries by their keys. An invoice's items are rows, one object per line. It answers a link to the template on basicdocs.app with the entries in place: the PDF is made there, in the person's browser, to check and download. Give the fields it left empty back to the person, and never invent an amount, a date or an address.

## Change it

When the person wants something changed, call update_pdf with the last link and only the changes; a list of rows is given whole. It answers a new link; the old one still opens the earlier version.

The entries travel in the link, and Basic Docs keeps none of them.
