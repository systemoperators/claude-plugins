---
name: basicdocs-signing
description: "Signing a PDF on Basic Docs' signing page: the person draws their signature once and it is placed on every line the PDF asks for it. Use when the person wants to sign a PDF: one Basic Docs just filled, or one they have."
---

# Signing with Basic Docs

A signature is only ever drawn by the person on the signing page: never describe, type or invent one, and never ask for one in the chat.

## Sign it

Call sign_pdf with the link fill_pdf answered, or with the PDF itself where the assistant can pass a file to a tool. It answers a link to the signing page with the PDF open, and how many places the PDF asks for a signature. With no PDF (Claude does not pass a file from the chat to a tool), it answers the signing page, where the person drops theirs.

On that page the person draws their signature once and it is placed on each line. The signed PDF is made in their browser and downloaded; the signature is never sent to Basic Docs. A link to a PDF from the chat opens for 24 hours.

For a government form Basic Docs knows, the form's own page has signing too: the forms skill gives its link.
