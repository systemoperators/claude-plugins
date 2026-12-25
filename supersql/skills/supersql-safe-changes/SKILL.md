---
name: supersql-safe-changes
description: "Safe changes to a live Postgres or MySQL database, its rows or its schema, without losing data or blocking the app: try it, count it, lock little. Use when the person wants to update or delete rows, or change a table, on a database people use."
---

# Making changes safely

These tools read SQL and run nothing, so the person runs what you write. Hand it over in an order that can stop at any step, and check each statement with check_sql.

Changing rows:

- First a `SELECT count(*)` with the same `WHERE` the change will use, so the person sees how many rows it touches before it touches them.
- Then the change inside a transaction, ending in `ROLLBACK` while they look: `BEGIN; UPDATE … RETURNING *; ROLLBACK;`. When the rows are right, the same with `COMMIT`.
- Every UPDATE and DELETE has a `WHERE`. A large change goes in batches (`WHERE id IN (SELECT id … LIMIT 10000)`), so each holds its locks briefly.
- Keep the old values when they cannot be rebuilt: `CREATE TABLE orders_before_fix AS SELECT * FROM orders WHERE …`.

Changing a Postgres table (postgresql.org/docs/current/sql-altertable.html, sql-createindex.html, explicit-locking.html):

- Most forms of ALTER TABLE take an ACCESS EXCLUSIVE lock, which blocks even a plain SELECT while it waits and while it runs. Keep each one short, and run it when the table is quiet.
- `ADD COLUMN` with no default, or a default that is not volatile (not `random()` or `clock_timestamp()`), does not rewrite the table. `ALTER COLUMN … TYPE` normally rewrites the table and its indexes: on a large table, add a new column, fill it in batches and switch over.
- A constraint on a large table: `ADD CONSTRAINT … NOT VALID` skips checking the existing rows, then `VALIDATE CONSTRAINT` checks them under a SHARE UPDATE EXCLUSIVE lock, which lets reads and writes go on. `SET NOT NULL` skips its scan when a valid CHECK already proves there are no NULLs.
- A plain `CREATE INDEX` blocks writes until it finishes. `CREATE INDEX CONCURRENTLY` lets inserts, updates and deletes go on; it scans the table twice and cannot run inside a transaction. If it fails it leaves an invalid index (psql's `\d` shows INVALID) that still slows writes: drop it and build it again.
- A unique constraint without a long lock: `CREATE UNIQUE INDEX CONCURRENTLY`, then `ALTER TABLE … ADD CONSTRAINT … UNIQUE USING INDEX`.
- `DROP INDEX CONCURRENTLY` waits for other transactions instead of locking the table, and cannot run in a transaction either.
- Before each ALTER TABLE, `SET lock_timeout = '5s';`: a change that waits for its lock makes every query after it wait too, so let it give up and try again.
- Rename or drop a column in three releases: add the new one and write both, move the readers, then drop the old one. An app still running the last version reads the old name.

MySQL changes tables another way (ALGORITHM=INSTANT, gh-ost, deploy requests on PlanetScale): supersql-mysql.

When a rewrite of a migration is offered, compare_sql shows what changed between the two versions. For another database, convert_sql moves the statements and says what it changed.

In the Supersql app on the Mac, a connection is read-only until the person switches it, and every change an assistant proposes waits for their approval with the rows it touches shown first.
