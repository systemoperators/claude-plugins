---
name: supersql-evidence-pages
description: "Explains Supersql's live Markdown pages: a project's README.md and every Markdown page in it, in Evidence's format, open with their numbers and charts run from their SQL blocks. Use when the person asks for a SQL dashboard or report in Markdown, Evidence.dev pages on a Mac or iPhone, or a page whose numbers update from a query."
---

# Pages with live numbers

In the Supersql app, a project's README.md and every Markdown page in it, written in Evidence's format, open with their numbers and charts run live from their SQL. The Sample Shop opens on such a page; Edit, at the top, shows how it is written.

How a page is written:

- A named SQL block holds a query: a fenced block that starts with `sql revenue_by_month`.
- One query can read another by its name: `from ${paid_items}`.
- A component shows a result: `<BigValue data={revenue} value=revenue title="Revenue" />` for one number, `<LineChart data={revenue_by_month} x=month y=revenue />` for a line.
- The rest is plain Markdown.

The queries run on the project's files and connections each time the page opens, on the Mac, iPhone and iPad.

When the person asks you to write such a page, write its SQL for DuckDB (the files) or their Postgres, and check each block with check_sql before you hand it over.
