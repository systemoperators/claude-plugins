---
name: supersql-mysql
description: "MySQL's SQL, for people coming to it or leaving it: what differs from Postgres and SQLite, reading its EXPLAIN, indexes and upserts in InnoDB, schema changes without locking, and checking or converting a MySQL query or dump. Use when the person writes, fixes or converts MySQL or MariaDB SQL, asks why a query works in one database and not in MySQL, or uses PlanetScale's MySQL (Vitess)."
---

# MySQL

What Supersql does for MySQL: check_sql finds the mistakes in MySQL's SQL, format_sql lays it out, and convert_sql moves a query or a whole dump to and from Postgres, SQLite and others. What it does not do: neither its tools here nor its app connects to a MySQL database. Say so when the person asks for a MySQL client, and work on their SQL.

## What surprises people from Postgres

- Text compares without regard to capitals or accents under the default collation: `'Ann' = 'ann'` is true, and a unique index refuses the second one.
- `||` means OR. Join text with `CONCAT(a, b)`, which is NULL when any part is.
- `"text"` in double quotes is a string; names go in backticks.
- `/` always gives a decimal: `1 / 2` is 0.5000. `DIV` drops the fraction.
- No `FILTER`, `DISTINCT ON`, `RETURNING`, `ILIKE`, partial indexes or `FULL JOIN`. Write `SUM(CASE WHEN ... THEN 1 ELSE 0 END)`, `ROW_NUMBER()`, a second query, plain `LIKE`, or two joins with `UNION`.
- NULLs sort first, not last.
- A number compared with a text column converts every row: `WHERE phone = 5551234` reads the whole table, and `'12abc' = 12` is true. Quote the value.
- `CREATE` and `ALTER TABLE` commit the transaction they are in. A migration cannot be rolled back as one.
- `utf8` is the old three-byte set with no emoji. Use `utf8mb4`.
- `TIMESTAMP` ends in January 2038 and changes with the session's time zone; `DATETIME` does neither, so keep UTC in it.

## Upserts

`INSERT ... ON DUPLICATE KEY UPDATE n = VALUES(n)` updates on a clash with any unique key, not only the one you had in mind. `REPLACE` deletes the old row and inserts a new one: columns you did not name go back to their defaults, and children with `ON DELETE CASCADE` go with it. `INSERT IGNORE` also hides errors that have nothing to do with duplicates.

## Reading EXPLAIN

Give the plan to explain_query_plan: the table that `EXPLAIN` prints, `FORMAT=TREE`, `FORMAT=JSON` or `EXPLAIN ANALYZE`. It names the slowest step and what to fix. `EXPLAIN ANALYZE` is the one to ask for, since the others only estimate. To check its answer yourself, in the table:

- `type`, from good to bad: `const`, `eq_ref`, `ref`, `range`, `index`, `ALL`. `ALL` reads the whole table; `index` reads a whole index, which is little better.
- `key` is the index used, `key_len` how many bytes of it: a short one on a long index means only its first columns helped.
- `rows` times `filtered` percent is what goes on to the next table.
- `Extra`: `Using index` is good, the answer came from the index alone. `Using filesort` and `Using temporary` are fine on a few rows and costly on many.

`EXPLAIN ANALYZE` (8.0.18 and newer) runs the query and shows a tree with real times, read from the inside out.

## InnoDB indexes

The table is stored in the order of its primary key, and every other index carries that key. So: a short key that grows (`BIGINT AUTO_INCREMENT`, or a time-ordered id in `BINARY(16)`), never a random `CHAR(36)`. `UUID()` makes version 1; `UUID_TO_BIN(UUID(), 1)` puts its time first so new rows stay together. Column order is as everywhere: supersql-indexes.

Where MySQL keeps a checkup's answers: `sys.schema_unused_indexes`, `sys.schema_redundant_indexes`, `sys.statement_analysis` for the costliest queries, `sys.innodb_lock_waits` for who blocks whom, and `information_schema.innodb_trx` for long transactions.

## Changing a table people use

Ask for the way you expect and let MySQL refuse: `ALTER TABLE orders ADD COLUMN note TEXT, ALGORITHM=INSTANT;` fails at once if it cannot be instant. `ALGORITHM=INPLACE, LOCK=NONE` builds an index while writes go on. Changing a column's type copies the table; on a large one use gh-ost or pt-online-schema-change. On PlanetScale a deploy request does it without a lock and can be undone.

## Read more

- PlanetScale's MySQL skill, longer and good: https://github.com/planetscale/database-skills
- Deploy requests: https://planetscale.com/docs/vitess/schema-changes/deploy-requests
- Indexes, for every database: https://use-the-index-luke.com
