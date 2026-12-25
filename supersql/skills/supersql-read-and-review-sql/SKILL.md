---
name: supersql-read-and-review-sql
description: "SQL review: understand a long query somebody else wrote, say what it does in plain words, trace a column to its table, and review a change to a query or a migration for mistakes, risk and speed. Use when the person asks what a query does, inherits SQL they did not write, asks where a number comes from, or wants a pull request, a query change or a migration reviewed."
---

# Reading and reviewing SQL

## What does this query do?

1. format_sql first, if it arrives on one line. check_sql lists its tables.
2. Read it in the order the database does, not from the top: `FROM` and the joins, `WHERE`, `GROUP BY`, `HAVING`, then the columns, then `ORDER BY` and `LIMIT`. A `WITH` query reads from its first step down.
3. For each step, say one thing: one row per what? Most of a query's meaning, and most of its mistakes, are in where that changes.
4. trace_sql_lineage for the columns that matter: which table columns they come from, through which steps.

Then answer in this shape. First one sentence on what it returns: "one row per customer who paid in the last 30 days, with what they spent". Then the steps, a line each. Then what is surprising: a filter that drops rows, a constant nobody explained, a join that can repeat rows. Do not walk through the syntax unless they ask to learn it.

## Reviewing a change to a query

compare_sql with the two versions names what changed by clause and leaves out layout. Then ask of each change:

- Does the row count change? A new `JOIN` can add rows, and an inner one can drop them. A `LEFT JOIN` with a condition on its table in `WHERE` is an inner join.
- Does a total change? Trace it in both versions.
- NULLs: `NOT IN` over a list that can hold one, `<>` on a column that can be empty.
- Is it still quick? A function around a filtered column, a new `OR`, a missing `LIMIT`, a `SELECT *`. Ask for the plan before and after: supersql-query-plans.
- Is any value put together from text (`'... WHERE id = ' + id`)? That is SQL injection. It goes in as a parameter.
- Does it show more than it should: another customer's rows, a column with personal data?

## Reviewing a migration

- Does it lock a table people use, and for how long? supersql-safe-changes has what each `ALTER TABLE` does.
- Does the app that runs now still work after it, and the new app before it? A renamed or dropped column breaks one of them. Add first, move the app, remove later.
- Can it be undone? A dropped column cannot.
- What happens to the rows already there: a `NOT NULL` with no default, a `UNIQUE` over duplicates?
- An index on a large Postgres table without `CONCURRENTLY`, or with it inside a transaction.

## Say what matters

Sort by what goes wrong: wrong results, lost data or a locked table first; slow next; style last, or not at all. For each, the line, an example that shows the mistake (two rows are enough), and the corrected SQL. If nothing is wrong, say that in one line and stop. Say what you could not check: these tools read the text and cannot see the person's tables, row counts or indexes.
