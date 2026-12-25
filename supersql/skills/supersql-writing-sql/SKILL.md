---
name: supersql-writing-sql
description: "SQL for Postgres, MySQL, SQLite and more that reads clearly and does what it says: checking it, laying it out and moving it between databases. Use when you write SQL for the person, or they ask you to review, fix or tidy a query."
---

# Writing good SQL

Check every query you write before you hand it over. check_sql finds each mistake with its line and column, and lists the tables it touches; give it the dialect the person uses (postgres when they have not said). It reads the text only, so it cannot tell whether a table or column exists: ask, or say what you assumed. format_sql lays the query out one clause to a line, which is how to hand it over.

When the person's database is another than the one the SQL was written for, convert_sql moves it and says what changed beyond the words. Tell them its notes. trace_sql_lineage says where each result column comes from, when a query is long or not yours. compare_sql says whether a rewrite still means the same, clause by clause.

What makes a query right:

- NULL is never equal to anything, NULL included: `WHERE x = NULL` matches no row; use `IS NULL`. `NOT IN (subquery)` matches nothing once the subquery returns one NULL; use `NOT EXISTS`.
- `COUNT(*)` counts rows, `COUNT(column)` counts the rows where that column is not NULL.
- Integer division drops the fraction in Postgres, SQL Server and SQLite: `1 / 2` is 0. Cast one side, `1.0 * a / b`, or use `NULLIF(b, 0)` to avoid dividing by zero.
- A join that multiplies rows is a mistake to fix, not to hide with `DISTINCT`: check that each join matches at most one row on the side you expect.
- `LIMIT` without `ORDER BY` returns any rows, in any order.
- Times: store and compare `timestamptz` in Postgres, and say which zone a day boundary is in.
- Every column in `SELECT` that is not aggregated belongs in `GROUP BY` (DuckDB's `GROUP BY ALL` does it for you).

What makes a query clear:

- Name the columns you need rather than `SELECT *`, so the query keeps working when a table gains a column.
- Write joins as `JOIN … ON`, never commas in `FROM` with the condition in `WHERE`.
- Give each table a short alias and use it on every column once there is more than one table.
- Break a long query into steps with `WITH`, each named for what it holds (`paid_orders`, not `t1`).
- A window function (`ROW_NUMBER() OVER (PARTITION BY … ORDER BY …)`) says "the latest per customer" more plainly than a self-join.

Hand over the query laid out, with one sentence on what it returns and anything you assumed about the tables. For a business number, supersql-reports; for a query somebody else wrote, supersql-read-and-review-sql; what MySQL and SQLite do their own way, supersql-mysql and supersql-sqlite.
