---
name: basicdocs-your-pdf
description: "A PDF of the person's own (a lease, an application, a school or club form) filled from what they say in the chat. Use when the person wants a PDF they have filled in: a file they have on their computer or gave in the chat."
---

# A PDF of your own with Basic Docs

For a government form Basic Docs knows by its name or number, the forms skill and fill_form explain every box too.

## When the assistant can pass the file

Call fill_pdf with the file alone first. It answers every box to fill with its id, its words and its choices, and the form it is when Basic Docs knows it. Ask for what the boxes need that the person has not said, then call it again with the file and the values by box id. It answers a link to the filled PDF, kept 24 hours and then deleted. Give the boxes it left empty back to the person.

## When it cannot

Claude does not pass a file from the chat to a tool, so in Claude this is the way for a PDF given in the chat too. Call get_upload_link, with the values by the boxes' words when the person has said them: "Name", "Date of birth", "Email". The person drops the PDF on that page; it is read and filled on their device and never sent to Basic Docs. They check every box, fill the rest and download.

Numbers that identify a person, such as a Social Security or passport number, and signatures never go through the chat: the person types and signs those on the page. Never invent a value.
