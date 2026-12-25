---
name: supersql-sqlite
description: "SQLite databases: open a .sqlite or .db file and ask about it, write SQL that SQLite takes, dates, types and ALTER TABLE in SQLite, settings for an app that uses it, and moving it to Postgres. Use when the person has a SQLite file, looks for a SQLite client or viewer for Mac or iPhone, writes SQL for an app on SQLite, or gets \"database is locked\"."
---

# SQLite

## Ask about a SQLite file

add_files takes a `.sqlite` or `.db` file the person gives, with an account or Try Without an Account, and answers its tables. describe_table shows a table's columns; run_query with connection "Files" asks it questions, read only. Those queries run in DuckDB, which reads the SQLite file, so write DuckDB's SQL there: `date_trunc('month', at)`, not `strftime('%Y-%m', at)`. The file's own data is not changed. convert_file gives a table back as CSV, Excel, Parquet or JSON.

The Supersql app on a Mac, iPhone or iPad opens the same files from a folder, next to CSV and Parquet, and joins them with a Postgres. It is the way to look at a file that is large or should not leave the device.

A phone app's or a browser's database is often in use: copy it first, with its `-wal` file beside it, or the newest rows are missing.

## What SQLite does its own way

- Types are a suggestion. A column declared `INTEGER` takes `'abc'`. `CREATE TABLE ... STRICT` makes them count; use it for new tables. To find bad values: `SELECT typeof(amount), count(*) FROM orders GROUP BY 1`.
- Foreign keys are off until each connection says `PRAGMA foreign_keys = ON;`.
- There is no date type. Keep ISO 8601 text in UTC (`2026-12-25 09:30:00`), which sorts and compares as it should, or whole seconds. Never mix the two in one column.
- Dates are moved with words: `datetime('now', '-7 days')`, `date(at, 'start of month')`, `strftime('%Y-%m', at)`. There is no `INTERVAL`, no `date_trunc`, no `now()`.
- `INTEGER PRIMARY KEY` counts by itself. `AUTOINCREMENT` only promises never to use a deleted id again, and costs a little on every insert.
- `"name"` that is no column is quietly taken as text, so a typing mistake in double quotes gives wrong rows and no error. Text goes in single quotes.
- `1 / 2` is 0. Write `1.0 * a / b`.
- It has upserts (`ON CONFLICT ... DO UPDATE`), `RETURNING`, window functions, `WITH RECURSIVE`, partial and expression indexes, and JSON.

check_sql with the sqlite dialect finds mistakes, and convert_sql moves SQL to and from Postgres and MySQL, turning intervals and date formats into SQLite's words.

## Changing a table

`ALTER TABLE` can rename, and add or drop a column. For anything else there is SQLite's own recipe, with foreign keys off and inside one transaction. Make the new table, copy the rows, drop the old one and rename the new one. Then make its indexes and triggers again. Then `PRAGMA foreign_key_check;`.

## For an app that runs on it

```sql
PRAGMA journal_mode = WAL;
PRAGMA busy_timeout = 5000;
PRAGMA synchronous = NORMAL;
PRAGMA foreign_keys = ON;
```

- WAL lets readers go on while one writer writes. There is only ever one writer, so keep write transactions short.
- "database is locked": another connection is writing. The timeout makes it wait instead of failing. A transaction that will write should start with `BEGIN IMMEDIATE`; one that starts by reading and then writes can fail at once, whatever the timeout.
- Many inserts belong in one transaction: thousands of times quicker than one each.
- Back up with `VACUUM INTO 'copy.db'` or `.backup`, never by copying a file in use.
- `EXPLAIN QUERY PLAN` says `SCAN` when it reads a whole table and `SEARCH ... USING INDEX` when it does not.

Leave SQLite when several servers must write to one database: supersql-move-database.

## Read more

- Its quirks, by its authors: https://www.sqlite.org/quirks.html
- What ALTER TABLE can do, with the recipe: https://www.sqlite.org/lang_altertable.html
