---
name: borges-onboarding
description: "Get a reader to their first answer from a book. Use when someone is new to Borges or setup is incomplete."
---

Call `list_books` first. If their own books are there, skip setup. Otherwise ask where their books are, and offer Kindle, a file they attach here, or a free classic. Reuse an answer already given in the conversation.

- For Kindle, ask whether they have a Mac. With a Mac, send them to https://borges.ai/download: they open a book in Kindle in Safari, press Download with Borges, and sign in to Borges with the account they connected here. Check with `list_books` that the book is readable. Without a Mac, explain that Kindle downloads require one and offer the file and classics paths.
- For a file, work directly from the attachment. Borges cannot add files to the library from a chat, so say it is not saved there.
- For a free classic, offer three public-domain choices suited to the reader where available. `list_books` with source classic shows the ones Borges has.

Once a book is readable, answer a concrete question from it and cite where you found the answer. If a book is listed but not readable, say its text is not in their account yet.

**Rule** — Mention Kindle only if the reader chose it. On a files or classics path, skip it even when reassuring the reader.
