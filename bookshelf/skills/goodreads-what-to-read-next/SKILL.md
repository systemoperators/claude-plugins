---
name: goodreads-what-to-read-next
description: "Pick the next book from their Goodreads shelves or look back on a year of reading. Use when someone asks what to read, or about their shelves and ratings."
---

If `list_reviews` says Goodreads is not connected, say what connecting it gives and send them to https://borges.ai/account. It takes a minute. Meanwhile, ask for three books they loved.

- What to read next: read their five star and lowest rated books with `list_reviews`, then `list_books` with shelf to-read. Pick three from that shelf and tie each one to a book they rated. Add one that is not on their shelves, checked with `find_book`, and say it is new.
- A year of reading: use the finished dates from `list_reviews`. Give the number of books, the best rated, and one thing the ratings show.
- How they rated a book: quote their stars and their review as written.

When they choose a book, offer to put it on their to-read shelf with `add_goodreads_book`.

**Rule**: Never suggest a book they already finished. Say when the shelves are too small to show a taste.
