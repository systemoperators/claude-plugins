---
name: supersql-query-plans
description: "Query plans from Postgres, MySQL or DuckDB, EXPLAIN and EXPLAIN ANALYZE, read for you: the steps, the slowest one, and what it says to fix. Use when the person pastes a query plan or asks what a plan means."
---

# Reading a query plan

Give the plan to explain_query_plan as it is: Postgres's text or JSON, MySQL's table, tree or JSON, DuckDB's JSON. It answers the steps with their share of the time, the slowest step, and its findings. A finding names a sequential scan of a large table to filter it, a filter that throws most rows away, or estimates far from the actual rows. It also names a nested loop run many times, a sort or hash that spilled to disk, and many blocks read from disk. Lead with the slowest step and the findings; the steps are for when the person asks.

How a Postgres plan reads (postgresql.org/docs/current/using-explain.html):

- It is a tree. Each step's inputs are indented under it; the scans are the leaves, and rows flow up from them. The top line is the whole query.
- `cost=0.00..8334.00` is the planner's estimate, in its own units, of the work before the first row and for all rows. It is not time. A step's cost includes its inputs.
- `rows` is how many rows the planner expects the step to return, not how many it reads. `width` is the average row size in bytes.
- EXPLAIN ANALYZE runs the query and adds `actual time=first..last` in milliseconds and the rows returned, both per loop: multiply by `loops` for the total. A step inside a nested loop with `loops=4120` ran 4,120 times.
- `Rows Removed by Filter` is what a scan read and threw away. Many removed rows mean the scan read far more than the query needed.
- With BUFFERS, `shared hit` blocks came from Postgres's memory and `read` blocks from the disk or the system's cache; `temp read` and `written` blocks are a sort or hash that did not fit in memory.
- `Planning Time` is choosing the plan; `Execution Time` is running it.

The common steps:

- Seq Scan reads every row of the table. Fine for a small table or most of one; slow when a filter keeps a few rows of many.
- Index Scan finds rows through an index. Index Only Scan answers from the index alone; `Heap Fetches` counts rows it still checked in the table.
- Bitmap Index Scan with Bitmap Heap Scan collects matches from an index, then reads them in table order.
- Nested Loop runs its inner side once for each outer row: quick for a few outer rows, slow for many unless the inner side uses an index.
- Hash Join builds a hash table of one side and probes it with the other; `Batches` above 1 means the hash spilled to disk. Merge Join needs both sides sorted on the join key.
- Sort shows `Sort Method`: quicksort or top-N in memory, external merge on disk.

When estimates and actual rows differ by ten times or more, the planner chose its plan on wrong numbers. `ANALYZE table_name` refreshes the statistics; when columns depend on each other (city and postcode), `CREATE STATISTICS` followed by ANALYZE tells the planner so (planner-stats.html).

A plain EXPLAIN gives estimates only. For times, ask the person for `EXPLAIN (ANALYZE, BUFFERS)` and the query. EXPLAIN ANALYZE really runs the statement, so for an INSERT, UPDATE or DELETE tell them to wrap it in `BEGIN;` and `ROLLBACK;`.

Tell the person the slowest step and why, the one change to try first, and to run EXPLAIN ANALYZE again to see whether it helped. Which index to write: supersql-indexes. What MySQL's own words mean: supersql-mysql.

More: https://www.postgresql.org/docs/current/using-explain.html
