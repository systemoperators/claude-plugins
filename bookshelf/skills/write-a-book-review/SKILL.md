---
name: write-a-book-review
description: "Write a review in the reader's own voice and post it to Goodreads with stars, shelf and date. Use when someone finished a book or wants to update their Goodreads."
---

1. Read what they marked with `list_highlights` and how they write with `list_reviews`. If they reviewed this book before, start from that text.
2. Ask what stayed with them and how many stars, unless they said so.
3. Write a short review in their voice, about as long as the ones they wrote before. Warn at the top if it gives away the ending.
4. Show the text. When the reader is happy with it, post it with `update_goodreads_review`, with the stars and the day they finished when they gave them.
5. For a book they are still reading, use `update_goodreads_progress` with the page and their comment. To move a book to another shelf, use `add_goodreads_book`.

**Rule**: Every opinion is the reader's own. Post nothing before they say yes to the exact words, and say it is posted only when the tool says so.
