# The checkup's queries

For Postgres 14 and newer. Each only reads. The numbers are the ones supersql-database-health names.

1. What is read here, and since when

```sql
SELECT current_setting('server_version') AS version, pg_is_in_recovery() AS replica,
       pg_size_pretty(pg_database_size(current_database())) AS size,
       (SELECT stats_reset FROM pg_stat_database WHERE datname = current_database()) AS counting_since,
       pg_has_role(current_user, 'pg_read_all_stats', 'USAGE') AS sees_all_sessions;
```

2. Transaction ids: the age of the oldest, by table. Postgres stops taking writes a little before 2.1 billion.

```sql
SELECT c.oid::regclass AS table_name, age(c.relfrozenxid) AS xid_age,
       round(100 * age(c.relfrozenxid) / 2147483647.0, 1) AS percent_used
FROM pg_class c
WHERE c.relkind IN ('r', 'm', 't')
ORDER BY age(c.relfrozenxid) DESC LIMIT 10;
```

3. Replication slots, and how much log each keeps on disk. One that is not active and grows belongs to a replica or a connector that is gone.

```sql
SELECT slot_name, slot_type, active, wal_status,
       pg_size_pretty(pg_wal_lsn_diff(CASE WHEN pg_is_in_recovery() THEN pg_last_wal_receive_lsn() ELSE pg_current_wal_lsn() END, restart_lsn)) AS keeps
FROM pg_replication_slots
ORDER BY restart_lsn;
```

4. Ids about to run out: each sequence against the type of the column it fills. An `integer` column ends at 2,147,483,647 even when its sequence is a bigint.

```sql
SELECT d.refobjid::regclass AS table_name, a.attname AS column_name, format_type(a.atttypid, NULL) AS type, s.last_value,
       round(100.0 * s.last_value / CASE a.atttypid WHEN 'int2'::regtype THEN 32767 WHEN 'int4'::regtype THEN 2147483647 ELSE 9223372036854775807 END, 1) AS percent_used
FROM pg_sequences s
JOIN pg_class c ON c.relname = s.sequencename AND c.relnamespace = s.schemaname::regnamespace
JOIN pg_depend d ON d.objid = c.oid AND d.classid = 'pg_class'::regclass AND d.deptype IN ('a', 'i') AND d.refobjsubid > 0
JOIN pg_attribute a ON a.attrelid = d.refobjid AND a.attnum = d.refobjsubid
WHERE s.last_value IS NOT NULL
ORDER BY percent_used DESC LIMIT 10;
```

5. Connections against the limit, by what they do. Many `idle in transaction` is a bug in the app: a transaction opened and not ended.

```sql
SELECT coalesce(state, 'other') AS state, count(*) AS sessions,
       max(now() - state_change) AS longest_in_this_state,
       current_setting('max_connections')::int AS allowed
FROM pg_stat_activity
WHERE backend_type = 'client backend'
GROUP BY 1 ORDER BY 2 DESC;
```

6. The longest open transactions. While one is open, no table can drop the rows deleted since it began.

```sql
SELECT pid, usename, application_name, state, now() - xact_start AS open_for,
       pg_blocking_pids(pid) AS waits_for, left(query, 80) AS query
FROM pg_stat_activity
WHERE xact_start IS NOT NULL AND pid <> pg_backend_pid() AND backend_type = 'client backend'
ORDER BY xact_start LIMIT 10;
```

7. Dead rows, and when each table was last vacuumed and analyzed

```sql
SELECT relid::regclass AS table_name, n_live_tup AS live, n_dead_tup AS dead,
       round(100.0 * n_dead_tup / nullif(n_live_tup + n_dead_tup, 0), 1) AS dead_percent,
       greatest(last_vacuum, last_autovacuum) AS vacuumed, greatest(last_analyze, last_autoanalyze) AS analyzed
FROM pg_stat_user_tables
WHERE n_dead_tup > 1000
ORDER BY n_dead_tup DESC LIMIT 15;
```

8. What costs the most time. It needs the `pg_stat_statements` extension, which most providers have ready: `CREATE EXTENSION pg_stat_statements;`

```sql
SELECT round((100 * total_exec_time / sum(total_exec_time) OVER ())::numeric, 1) AS percent_of_time,
       calls, round(mean_exec_time::numeric, 2) AS mean_ms, round(total_exec_time::numeric / 1000) AS total_s,
       rows / greatest(calls, 1) AS rows_a_call, left(regexp_replace(query, '\s+', ' ', 'g'), 120) AS query
FROM pg_stat_statements
WHERE dbid = (SELECT oid FROM pg_database WHERE datname = current_database())
ORDER BY total_exec_time DESC LIMIT 15;
```

9. Tables with no primary key, and constraints added but never checked against the old rows

```sql
SELECT c.oid::regclass::text AS what, 'no primary key' AS problem
FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE c.relkind IN ('r', 'p') AND NOT c.relispartition AND n.nspname NOT LIKE 'pg\_%' AND n.nspname <> 'information_schema'
  AND NOT EXISTS (SELECT 1 FROM pg_index i WHERE i.indrelid = c.oid AND i.indisprimary)
UNION ALL
SELECT conrelid::regclass || '.' || conname, 'constraint not validated'
FROM pg_constraint WHERE NOT convalidated AND conrelid <> 0
ORDER BY 2, 1;
```

10. The largest tables, and how much of each is indexes

```sql
SELECT relid::regclass AS table_name, pg_size_pretty(pg_total_relation_size(relid)) AS total,
       pg_size_pretty(pg_indexes_size(relid)) AS indexes, n_live_tup AS rows,
       n_tup_ins AS inserted, n_tup_upd AS updated, n_tup_del AS deleted
FROM pg_stat_user_tables
ORDER BY pg_total_relation_size(relid) DESC LIMIT 15;
```
