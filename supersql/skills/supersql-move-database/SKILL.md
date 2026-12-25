---
name: supersql-move-database
description: "Database migration from MySQL, SQLite or SQL Server to Postgres, or the other way: convert the schema and the queries, copy the rows, prove that nothing was lost, and switch with little downtime. Use when the person wants to move or migrate a database, convert a MySQL dump to Postgres, leave SQLite for Postgres, or make an app's SQL work on another database."
---

# Moving to another database

Four jobs, in this order: the tables, the rows, the proof, the app's own queries. Do the whole thing once on a copy before planning the day.

## 1. The tables

Ask for the schema alone: `mysqldump --no-data --routines mydb`, `sqlite3 app.db .schema`, or `pg_dump --schema-only`. Give it to convert_sql with the two databases named. It answers the new statements, notes and what it left out. Read every note to the person: that is where the decisions are.

What needs a decision, not only a new word:

- MySQL's `ON UPDATE CURRENT_TIMESTAMP` becomes a trigger or a line in the app.
- MySQL compares text without regard to capitals by default, and Postgres does not. Look at every unique email or name: add `lower(email)` as a unique index, or duplicates appear after the move.
- MySQL's `0000-00-00` dates are refused everywhere else. Decide whether they become NULL.
- SQLite takes any value in any column. Count the values that do not fit the new type before copying.
- Triggers, procedures, events and views with old functions are rewritten by hand.

Create the tables first, without the secondary indexes and foreign keys; add those after the rows are in. It is much quicker, and the order of the tables no longer matters.

## 2. The rows

- MySQL or SQLite to Postgres: pgloader copies straight across, converts types as it goes and lists what it refused.
- Any pair: export each table as CSV and load it, `\copy orders FROM 'orders.csv' WITH (FORMAT csv, HEADER)` in psql. Say how NULL is written, or empty text and NULL become one.
- Postgres to Postgres: `pg_dump -Fc`, then `pg_restore -j 4`; for a large live one, logical replication. PlanetScale has guides for coming from each provider.
- One table or a few files: add_files takes a SQLite, CSV or Excel file and convert_file gives it back as CSV, Parquet or Excel.

Afterwards move every counter past the highest id, or the first insert fails with a duplicate key: `SELECT setval(pg_get_serial_sequence('orders', 'id'), max(id)) FROM orders;`. Then `ANALYZE;`, because a freshly loaded database has no statistics and its first plans are bad.

## 3. The proof

Run the same questions on both sides and compare. For each table: the number of rows, the lowest and highest id, the sum of a number, the count of NULLs in a column that can hold them, and the newest date.

```sql
SELECT count(*) AS rows, min(id) AS first_id, max(id) AS last_id, sum(total) AS total,
       count(*) - count(shipped_at) AS not_shipped, max(created_at) AS newest
FROM orders;
```

A difference in the sum with the same count is a type that rounded. A difference in dates of whole hours is a time zone. Then compare ten rows by eye, some with accents, emoji and long text.

## 4. The app's queries

Collect the SQL the app really runs, from its code or the old database's query log, and give each to convert_sql. An upsert names its unique column in Postgres, so give the converter the `CREATE TABLE` with it. Read what a parser cannot know: integer division, sorting of NULLs (last in Postgres, first in MySQL and SQLite), `GROUP BY` that MySQL let through, and capitals in comparisons.

## The day

Practise it on a copy and time it. Then: stop writes, copy the rest, run the proof, switch the app, and keep the old database read only for a week. Write down beforehand what makes you go back. When minutes of downtime are too many, copy while the old one runs and let replication or a change stream catch up.

## Read more

- pgloader: https://pgloader.readthedocs.io
- Into PlanetScale Postgres: https://planetscale.com/docs/postgres/imports/postgres-imports and into its MySQL: https://planetscale.com/docs/vitess/imports/database-imports
