---
name: supersql-app
description: "SQL client and database client for Mac, iPhone and iPad, for Postgres, SQLite, DuckDB and data files, the Supersql app: a folder opens as a project with its data files as tables and its .sql files as saved queries; answers as rows, a chart or a query plan; formula columns and totals; and writes that wait for approval. Use when the person asks for a SQL client or database GUI for Mac or iPhone, how to query a CSV, Parquet, Excel or SQLite file, how to join a file to a Postgres table, or how to open a folder of data in Supersql."
---

# The Supersql app

Supersql opens databases and data files on the Mac, iPhone and iPad, and answers questions about them in SQL: any Postgres, and CSV, Parquet, JSON, Excel, SQLite and DuckDB files. DuckDB runs inside the app, so one query can join a CSV to a table in Postgres.

## Ways in

- The Sample Shop: there the first time, a small online shop in six data files to try it on. Choose a query under Queries and it runs as it opens.
- A folder: File › Open… on a Mac, or the Files app on an iPhone or iPad. It becomes a project, in a window of its own on a Mac: its data files are tables, its .sql files saved queries, and its README.md the page it opens on. On a Mac, `supersql` in Terminal opens the folder you are in.
- A Postgres: paste its connection string, wherever it runs. PlanetScale has its own sign-in (supersql-planetscale).
- The app does not connect to a MySQL database; Supersql's tools here check and convert MySQL's SQL.

## Asking and seeing

- Completion from the person's own tables and columns: the rest of the line in gray, Tab (or a tap) writes it in. Run is ⌘Return on a Mac; New Query ⌘T.
- The answer as rows, as a chart, or as the query plan: its steps, their rows and their time, and what is worth a look.
- Sort, group or leave out a value from a row, and the SQL changes with it.
- Ask in words (⌘K on a Mac): Apple Intelligence on the device writes the SQL in gray, to run or change. On iPhone and iPad, Claude on the person's own key can write it too.
- What each column holds, read from its values and its name: money, a count, an email, a key to another table.

## Rows like a spreadsheet (Mac)

- A column with a formula, = first, such as `=Round(revenue / orders, 2)`; Supersql writes it into the SQL.
- A total row: a sum, an average, a count or a formula under each column, over every row.
- Advanced opens a row's related rows under it, such as a customer's orders, and draws numbers as bars inside the grid.

## Safe by default

- A connection only reads until the person switches it to writes.
- A change runs first as a dry run that counts its rows and copies the ones it touches, then waits for Touch ID or Face ID. Put Back restores the copy.
- Passwords stay in the device's Keychain, or in iCloud Keychain when chosen for a connection.

Supersql's tools here work on SQL text, the Sample Shop and files added in the chat (supersql-databases); the person's own databases are reached through the app (supersql-agents).
