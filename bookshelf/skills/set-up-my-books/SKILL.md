---
name: set-up-my-books
description: "Connect Kindle, Goodreads and Apple Books. Use when someone is new, asks how to add their books, or a source is missing."
---

Call `list_books` first. It says which of Kindle, Goodreads and Apple Books are not connected. Skip what already works and offer what is missing, one at a time, starting with what the reader asked about.

- Goodreads: connect it at https://borges.ai/account, signed in with the account used here. It needs no Mac and takes a minute. It brings shelves, ratings and reviews.
- Kindle: this needs a Mac. The Borges app for Mac adds them: https://borges.ai/download.
- Apple Books: open the Borges app on the Mac, choose Apple Books and allow it. It brings the book list and highlights, and not the text.
- Nothing to connect: three free classics work without an account. `list_books` with source classic shows them. A file attached to the chat works too, though it is not saved to the library.

When something is connected, call `list_books` again to check it arrived. Then answer one real question from it. What to read next is a good first one.

**Rule**: Ask once about each source. If the reader says no, go on with what they have.
