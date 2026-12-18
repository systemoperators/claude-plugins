---
name: supersql-duckdb-2
description: "Write SQL for DuckDB 2.0: what changed from 1.x, and the DuckDB syntax that makes a query shorter. Use when the person uses DuckDB, or SQL written for DuckDB 1.x stopped working or behaves differently."
---

# DuckDB 2.0

DuckDB 2.0.0 came out on October 21, 2026, a release supported until at least October 2027; 2.0.1 followed on November 20 (duckdb.org/2026/10/21/announcing-duckdb-200.html). Check DuckDB SQL with check_sql and the duckdb dialect, and move it to or from another database with convert_sql.

What behaves differently from 1.x (duckdb.org/docs/2.0/operations_manual/migration.html):

- `~` and `!~` match anywhere in the text, as in Postgres: `'abc' ~ 'b'` is now true. Anchor with `^` and `$` for a whole match.
- A lambda is written `lambda x: x + 1`; the old `x -> x + 1` is off by default and goes in 2.1.
- Any error inside an explicit transaction aborts it, a missing table included.
- Integer `//` and `%` by zero are errors; `TRY(1 // 0)` gives NULL. `1 / 0` is still `inf`.
- `CREATE TABLE t AS SELECT NULL AS x` makes a column of type NULL that refuses later values: cast it, `NULL::VARCHAR`.
- `X'…'` and `B'…'` literals are BLOB and BITSTRING, no longer text. Factorial `!` binds tighter: `2 * 3!` is 12.
- Files written by 2.0 cannot be opened by 1.x. To write a file 1.5 can read: `ATTACH 'f.duckdb' (STORAGE_VERSION 'v1.5.6')`.
- Time zones and collations moved to the icu extension; S3 keys go in secrets, never in the URL; `DESCRIBE` replaces `SHOW table`.

New in 2.0:

- Triggers: `CREATE TRIGGER`, before or after, per row or per statement.
- A change inside a CTE: `WITH moved AS MATERIALIZED (DELETE FROM staging RETURNING *) INSERT INTO archive SELECT * FROM moved;`
- `SELECT * EXCEPT (…)` as another word for EXCLUDE, `FETCH FIRST n ROWS ONLY`, `setval`, schemas inside schemas, JSON editing with `json_set`, `json_insert`, `json_replace` and `json_remove`.
- `COPY … TO` takes `ORDER_BY (…)` and `PARTITION_PATH`.

DuckDB's own syntax, which makes a query shorter (duckdb.org/docs/2.0/sql/dialect/friendly_sql.html):

- `FROM orders;` alone, or `FROM orders SELECT id, total;`
- `SELECT * EXCLUDE (notes) REPLACE (total / 100 AS total) FROM orders`, and `COLUMNS('^amount_')` for every column whose name matches.
- `GROUP BY ALL` and `ORDER BY ALL`; `UNION BY NAME` and `INSERT INTO t BY NAME`.
- An alias used again later in the same SELECT, WHERE or GROUP BY.
- `QUALIFY` filters on a window function, as WHERE does on a column.
- `ASOF JOIN prices p ON t.symbol = p.symbol AND t.at >= p.at` takes the latest price at or before each trade.
- Files as tables: `FROM 'sales/*.parquet'`, `read_csv('a.csv')`, `FROM 'book.xlsx'`; and `COPY t TO 'out' (FORMAT parquet, PARTITION_BY (year))`.
- `DESCRIBE` and `SUMMARIZE` on a table, a query or a file.

When the person's SQL was written for 1.x, look for the regular expression operators, arrow lambdas and untyped NULL columns first: those change results or fail without a clear message.
