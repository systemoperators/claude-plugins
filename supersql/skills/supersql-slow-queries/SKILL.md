---
name: supersql-slow-queries
description: "Slow SQL queries in Postgres, MySQL, SQLite and DuckDB: why one is slow and what to change, from its plan, then from the query itself. Use when the person says a query is slow, times out, or got slower."
---

# Finding why a query is slow

Start from the plan, not from guesses. Ask for the output of `EXPLAIN (ANALYZE, BUFFERS)` and the query in Postgres, or `EXPLAIN ANALYZE` in DuckDB; EXPLAIN ANALYZE runs the query, so a data-changing statement goes between `BEGIN;` and `ROLLBACK;`. Give the plan to explain_query_plan; each finding it makes points at a cause:

- A sequential scan of a large table that a filter cuts down, or a filter that throws away most rows: the filtered columns need an index. Write the `CREATE INDEX` with the columns compared by `=` first and the range or sort column after them (supersql-indexes), and check it with check_sql. On a busy Postgres table, `CREATE INDEX CONCURRENTLY` builds it without blocking writes.
- Estimates far from the actual rows: the statistics are stale or the planner treats related columns as unrelated. `ANALYZE` the tables first, then look again; for related columns, `CREATE STATISTICS`.
- A nested loop run many times: the inner side lacks an index on the join column, or a wrong estimate made the planner expect few outer rows.
- A sort or hash that spilled to disk: it needed more memory than `work_mem` allows. Raising it for the one session (`SET work_mem = '64MB'`) or sorting fewer rows helps.
- Many blocks read from disk: the data was not in memory. A second run shows whether it is the cache; reading fewer columns or rows is the lasting fix.

When there is no plan, read the query for the shapes that keep a database from using its indexes. Lay it out with format_sql first if it is on one line:

- A function or cast on a filtered column, such as `WHERE lower(email) = …` or `WHERE created_at::date = …`: compare the column itself (`created_at >= '2026-11-01' AND created_at < '2026-11-02'`), or index the expression.
- `LIKE '%word'` with the wildcard first cannot use an ordinary index.
- `OR` across different columns often becomes a full scan; two queries joined with `UNION ALL` can each use an index.
- `OFFSET 100000` reads and throws away a hundred thousand rows; paging by the last key seen (`WHERE id > :last ORDER BY id LIMIT 50`) does not.
- A subquery in the SELECT list runs once per row; a join or a window function runs once.
- `SELECT *` reads every column, which keeps an index-only scan from happening and moves more data.

When you suggest a rewrite, show it beside the original and check with compare_sql that it still means the same; say where it changes the result on purpose. These tools read text and run nothing, so the person runs the new plan and tells you what changed.

When everything is slow and not one query, supersql-database-health; when it hangs, supersql-stuck-database. On PlanetScale, Query Insights lists the queries that cost the most: https://planetscale.com/docs/postgres/monitoring/query-insights
