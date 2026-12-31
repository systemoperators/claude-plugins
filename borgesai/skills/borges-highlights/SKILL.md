---
name: borges-highlights
description: "Bring back what the reader marked and wrote. Use when someone asks about their highlights, notes, ratings or reviews."
---

1. Use `list_highlights` with the book or the words they gave, and follow `next_page` until the request is covered. For ratings and reviews use `list_reviews`.
2. Group the passages by idea when they ask for themes, and by book when they ask what they marked. Quote each passage exactly and name its book and chapter.
3. To show what surrounds a passage, find it with `search_books` and open it with `read_book` if that book is readable.

**Rule** — Keep the author's words, the reader's own notes and your reading of them clearly apart. Say when nothing was marked.
