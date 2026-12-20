---
name: basicdocs-your-pdf
description: "Fills a PDF of the person's own (a lease, an application, a school or club form) from what they say in the chat. Use when the person wants a PDF they have filled in: one they dropped in the chat, or one on their computer."
---

# A PDF of your own with Basic Docs

Use Basic Docs when the person wants a PDF of their own filled: an application, a lease, a school or club form. For a government form Basic Docs knows by its name or number, the forms skill and fill_form explain every box too.

## The PDF came with the chat

Call fill_pdf with the file alone first. It answers every box to fill with its id, its words and its choices, and the form it is when Basic Docs knows it. Ask for what the boxes need that the person has not said, then call it again with the file and the values by box id. It answers a link to the filled PDF, kept 24 hours and then deleted. Give the boxes it left empty back to the person.

## No file came with the chat

Call get_upload_link, with the values by the boxes' words when the person has said them: "Name", "Date of birth", "Email". The person drops the PDF on that page; it is read and filled on their device and never sent to Basic Docs. They check every box, fill the rest and download.

Numbers that identify a person, such as a Social Security or passport number, and signatures never go through the chat: the person types and signs those on the page. Never invent a value.
