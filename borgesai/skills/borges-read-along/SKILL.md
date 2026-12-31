---
name: borges-read-along
description: "Recap, translate, or quiz within the reader's progress. Use when someone asks for help without spoilers."
---

Get the book and the reader's current page if either is missing. In each `read_book` call pass the stopping point the tool supports. For an unpaginated classic, ask for the last completed chapter and pass its section number as `throughSection`, including when looking up contents or searching. If the reader stopped partway through a chapter, use the preceding completed chapter or a passage they provide. In offline mode, apply the same limit to the supplied edition.

Answer the request using the permitted pages, with citations. On a return visit, use the newest confirmed stopping point and give a three-line recap before continuing when a recap helps. If a question concerns material beyond that point, say it cannot be answered from what they have read.

**Rule** — Use nothing after the reader's stopping point, including plot details from memory, search results, titles, hints, or quiz answers.
