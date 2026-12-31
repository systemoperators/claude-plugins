---
name: download-kindle-books
description: "Get Kindle books onto a Mac as PDF and EPUB and into Claude. Use when someone wants to download, export or open a Kindle book."
---

Claude cannot download a book itself. The Borges app for Mac does it, in the reader's own Safari, for books they bought. The first book is free.

1. Ask whether they have a Mac. Without one, say that Kindle downloads need it and offer Goodreads or a free classic.
2. Send them to https://borges.ai/download. They open Borges, turn on its extension in Safari and sign in to Borges with the account used here.
3. In Safari they open the book at read.amazon.com and press Download with Borges. The pages turn by themselves until the book is saved.
4. Call `list_books` with source kindle. When the book is readable, answer a question from it.

If a book is listed and not readable, its text has not reached the account yet. Ask them to open Borges on the Mac.

**Rule**: Only for books the reader bought, for their own use. Never offer a way around Amazon's sign-in or a copy from somewhere else.
