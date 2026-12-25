---
name: supersql-database-health
description: "Postgres health check: is this database in good shape? A read-only checkup in order of what hurts first (transaction ids, stuck transactions, connections, replication slots, dead rows, indexes, slow queries, ids about to run out), with the SQL, what each number means and a short report. Use when the person asks whether their database is healthy, wants a database audit, review or checkup, asks why Postgres is slow, full or using CPU, or wants to know what to fix first."
---

# Is this database in good shape?

A checkup is a short list of questions asked in order of how badly each can hurt, and it ends in a few things to do, not in a page of numbers. Every query is in references/checkup.md. Each one only reads the catalog and the statistics views, is cheap, and runs on any Postgres from 14.

Supersql's tools here do not reach the person's database. They run the queries themselves and paste the rows back, or connect the database in the Supersql app on their Mac, where an assistant can run them read only (supersql-agents). The app's own overview of a Postgres also shows much of this: connections, the longest transaction, sizes by schema, query time, unused indexes, dead rows and what waits on a lock.

## Before the numbers

Ask for the first query's row, and read the rest in its light:

- The statistics' age. Counters add up from `stats_reset`. Two days of them cannot say that an index is unused; a month that includes a month's end can. Empty means never reset by hand; a crash or a failover also starts them again, so ask when the server last did.
- The role. Without `pg_read_all_stats` or `pg_monitor` it sees other sessions' queries as "insufficient privilege".
- Which server. A replica keeps its own index and table counters, so ask each one.

## The order

1. Can it stop? Transaction ids near the limit (query 2), a replication slot keeping write-ahead log until the disk is full (3), an integer id running out of numbers (4). Rare, and the ones that take a whole product down.
2. Is it stuck now? Transactions open for a long time, sessions idle inside one, who blocks whom, connections against the limit (5, 6). If something is stuck this minute, go to supersql-stuck-database first.
3. Is it keeping up with itself? Dead rows and the last vacuum and analyze (7). A table far behind is slower to read and gives the planner wrong estimates.
4. What costs the most? Total time by query (8). Total, not the slowest: a 5 ms query run a million times a day matters more than a report that takes 20 seconds at night. Take the top one to supersql-slow-queries.
5. Are the indexes right? Unused, duplicate, invalid and missing ones (supersql-indexes).
6. Will it stay right? Tables with no primary key, constraints never validated (9), the largest tables and how fast they grow (10).
7. Two questions no query answers: when was a backup last restored to check it, and who hears about it when the disk is 80% full?

## What the numbers mean

| Look at | Fine | Look closer | Act |
|---|---|---|---|
| Age of the oldest transaction id | under 200 million | over 500 million: vacuum is held up | over 1 billion: today |
| Longest open transaction | seconds | minutes, on a web app | an hour: it stops cleanup in every table |
| Connections in use | under 60% of the limit | 80% | near it: put a pooler in front, do not just raise the limit |
| Dead rows in a large table | under 10% | 10 to 20% | over 20% with an old last vacuum |
| Integer id used | under 50% | over 50% | over 80%: change the column to bigint before it fills |

These are starting points, not laws. A nightly job may hold a transaction for an hour on purpose; ask before calling something wrong. Say little about the cache hit ratio: it can be 99% on a database that reads the same rows far too often.

## The report

- One line first: good shape, needs work, or at risk, and why.
- Then at most five findings, the worst first. For each: what was seen with its number, what it causes, the one change to make, and how to see that it worked.
- Then what is fine, in one line, so the person knows it was checked.
- Then what could not be checked, and what would be needed.

Never hand over an index drop, a setting change or a `VACUUM FULL` as if it were free. `VACUUM FULL` locks the table against reads for as long as it runs; an ordinary `VACUUM` does not, and is nearly always the one to suggest. Changes go through supersql-safe-changes.

For a MySQL database the questions are the same and these queries do not run; supersql-mysql says where MySQL keeps the answers.

## Read more

- The statistics views: https://www.postgresql.org/docs/current/monitoring-stats.html
- Vacuum and transaction ids: https://www.postgresql.org/docs/current/routine-vacuuming.html
- On PlanetScale, schema recommendations and Query Insights do part of this by themselves: https://planetscale.com/docs/postgres/monitoring/schema-recommendations
- Keeping a table with constant deletes healthy: https://planetscale.com/blog/keeping-a-postgres-queue-healthy
- PlanetScale's own database skills: https://github.com/planetscale/database-skills
