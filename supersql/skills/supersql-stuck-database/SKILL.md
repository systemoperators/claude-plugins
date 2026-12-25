---
name: supersql-stuck-database
description: "Postgres that is stuck right now: queries that hang, a migration that will not finish, \"too many clients already\", deadlocks, a lock nobody can find. What to look at first, who blocks whom, and how to end it with the least damage. Use when the person says their database hangs, is locked or stopped answering, when a query or migration waits forever, or they paste a deadlock, lock timeout or connection limit error."
---

# A database that is stuck

Someone is waiting while you write, so give one query at a time, say what its answer means, and leave the causes for after. Supersql's tools here do not reach the person's database: they run each query and paste the rows, or an assistant runs them through the Supersql app on their Mac (supersql-agents). The app's Postgres overview also shows what waits on a lock and who holds it.

## 1. Who blocks whom

```sql
SELECT w.pid AS waiting, now() - w.query_start AS waiting_for, left(w.query, 60) AS waiting_query,
       b.pid AS blocked_by, b.state AS its_state, now() - b.xact_start AS its_transaction, left(b.query, 60) AS its_last_query
FROM pg_stat_activity w
CROSS JOIN LATERAL unnest(pg_blocking_pids(w.pid)) AS p(pid)
JOIN pg_stat_activity b ON b.pid = p.pid
ORDER BY b.xact_start;
```

Find the one session that blocks others and waits for nobody: ending the rest changes nothing.

- `idle in transaction`: an app opened a transaction and went away. Its last query is not running; the locks are still held.
- `active` and slow: a real query. Ask what it is before touching it; a long update that is ended rolls back all it did, which can take as long again.
- `ALTER TABLE`, `CREATE INDEX` or `VACUUM FULL` waiting: a schema change waits for one old reader, and every newer query queues behind the change. End the change, not the readers, and the queue clears.

## 2. End it, gently first

```sql
SELECT pg_cancel_backend(12345);
```

This stops the query and keeps the session. It does nothing to a session that is `idle in transaction`; that one needs `SELECT pg_terminate_backend(12345);`, which closes the session and rolls its transaction back. Never `kill -9` a Postgres process: the whole server restarts to protect the data.

Write either one for the person to run themselves, with the pid from their own rows, after saying what will be lost.

## 3. No rows above, and still slow

- No free connections ("too many clients already", "remaining connection slots are reserved"): count sessions by `application_name` and `state`. Mostly `idle` means the app opens more than it uses: lower its pool, or put a transaction pooler in front. Raising `max_connections` needs a restart, costs memory, and usually only moves the problem.
- Everything `active`: the machine is busy, not stuck. One new query, often after a deploy, or statistics gone stale after a large import. Take the plan of the commonest one to supersql-slow-queries.
- `wait_event_type` tells the rest: `Lock` is another session, `IO` the disk, `Client` the app not reading its rows.

```sql
SELECT application_name, state, wait_event_type, wait_event, count(*) AS sessions, max(now() - state_change) AS longest
FROM pg_stat_activity
WHERE backend_type = 'client backend' AND pid <> pg_backend_pid()
GROUP BY 1, 2, 3, 4 ORDER BY sessions DESC;
```

## A deadlock

"deadlock detected" is not a stuck database. Two transactions locked the same rows in opposite order, and Postgres ended one so the other could go on. The app should run that one again. The lasting fix is one order everywhere: update rows sorted by their id, and parents before children.

## So that it does not come back

- `idle_in_transaction_session_timeout = '1min'` ends forgotten transactions. Set it for the app's role: `ALTER ROLE app SET idle_in_transaction_session_timeout = '1min';`
- `statement_timeout` for the app's role, a little above its slowest honest query, and none for the role that runs migrations.
- Before each `ALTER TABLE`, `SET lock_timeout = '5s';` and try again when it gives up. A migration that cannot get its lock then fails by itself instead of stopping the app.
- No calls to other services inside a transaction: the locks last as long as the slowest of them.

Then the checkup, supersql-database-health, on a calm day.

## Read more

- Locks: https://www.postgresql.org/docs/current/view-pg-locks.html
- What a transaction is, drawn: https://planetscale.com/blog/database-transactions
- Why each connection costs: https://planetscale.com/blog/processes-and-threads
- PgBouncer on PlanetScale: https://planetscale.com/docs/postgres/connecting/pgbouncer
