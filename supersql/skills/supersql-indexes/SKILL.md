---
name: supersql-indexes
description: "Database indexes for Postgres, MySQL and SQLite: which to add, which to drop, and how to write one the planner uses. Column order, partial, covering and expression indexes, and the SQL that finds missing, unused, duplicate and broken indexes in Postgres. Use when the person asks what index a query needs, why an index is not used, whether they have too many indexes, or wants their indexes reviewed."
---

# Indexes

An index is a second, sorted copy of some columns. It makes finding a few rows quick, and every insert and most updates pay for it. The right set is small: one for each way the app really looks things up.

## Which index a query needs

Start from the query and its plan (explain_query_plan reads a Postgres, MySQL or DuckDB plan), not from the table.

1. Columns compared with `=` come first, in any order among themselves.
2. Then the one column with a range (`>`, `BETWEEN`) or the one in `ORDER BY`. After a range column, later columns no longer narrow the search.
3. With `=` on some columns and `ORDER BY ... LIMIT` on another, putting the sort column after the `=` ones lets the database read the first rows and stop. This is the largest win there is for lists and feeds.

`WHERE account_id = 7 AND status = 'open' ORDER BY created_at DESC LIMIT 20` wants `(account_id, status, created_at)`. An ordinary index reads both ways, so `DESC` matters only when two sort columns go in opposite directions.

An index on `(a, b)` also serves `WHERE a = ...`, so a separate one on `(a)` is usually spare. It does not serve `WHERE b = ...` well; Postgres 18 and newer can sometimes skip through it when `a` has few values.

## Kinds worth knowing

- Partial, `CREATE INDEX ... ON jobs (run_at) WHERE done_at IS NULL`: only the rows asked for, small and cheap. The query must say the same condition. Postgres and SQLite have it; MySQL does not.
- Covering, `... (customer_id) INCLUDE (total)` in Postgres: the answer comes from the index alone, while vacuum keeps up. In MySQL and SQLite, add the column at the end of the key.
- Expression, `... (lower(email))`: for `WHERE lower(email) = ...`. The query must use the same expression.
- GIN for `jsonb` containment, arrays and full text; with `pg_trgm`, also for `LIKE '%word%'`. BRIN for huge tables written in time order. Both are Postgres.
- In MySQL's InnoDB the table itself is stored in primary key order and every other index holds the primary key too, so a long primary key makes every index larger.

## Why an index is not used

- The table is small, or the query wants a large part of it: reading it all is quicker, and right.
- The column is wrapped, `WHERE date(created_at) = ...`: compare the column itself with a range.
- The types differ. In MySQL, comparing a text column with a number converts every row.
- `LIKE '%word'` begins with a wildcard. In Postgres `LIKE 'word%'` too needs the C collation or `text_pattern_ops`.
- The statistics are old: `ANALYZE` the table, then look at the plan again.
- `OR` over different columns: two queries with `UNION`, each with its index.

## Reviewing the indexes a Postgres already has

The queries are in references/index-review.md, all read only: unused, duplicate and covered, invalid, foreign keys with none, and tables read whole again and again.

Before anyone drops an index, all of these hold:

- It is not unique, not a primary key, and backs no constraint. Those keep the data right even if no query reads them.
- The counters are old enough to include the monthly work, and since Postgres 16 `last_idx_scan` says when it was last read.
- Every replica was asked: each counts its own reads, and a report may run only there.
- It goes with `DROP INDEX CONCURRENTLY`, with its `CREATE INDEX` kept beside it to put back.

A new index on a busy Postgres table is built with `CREATE INDEX CONCURRENTLY`, outside a transaction. If it fails it leaves an invalid index that slows writes and helps nothing: drop it and build again.

Check what you write with check_sql, and move an index to another database with convert_sql, which says when the target has no such kind. Then ask for the plan again: an index nobody measured is a guess.

## Read more

- How a B-tree works, with moving pictures: https://planetscale.com/blog/btrees-and-database-indexes
- The best free book on it, for every database: https://use-the-index-luke.com
- Postgres on checking index use: https://www.postgresql.org/docs/current/indexes-examine.html
- PlanetScale suggests missing and spare indexes by itself: https://planetscale.com/docs/postgres/monitoring/schema-recommendations
