# Reviewing the indexes of a Postgres

For Postgres 14 and newer. Each only reads. Read supersql-indexes before dropping anything these name.

Unused since the counters began: not unique, not a primary key, and backing no constraint

```sql
SELECT s.relid::regclass AS table_name, s.indexrelid::regclass AS index_name,
       pg_size_pretty(pg_relation_size(s.indexrelid)) AS size, s.idx_scan AS reads,
       (SELECT stats_reset FROM pg_stat_database WHERE datname = current_database()) AS counting_since,
       pg_get_indexdef(s.indexrelid) AS put_back
FROM pg_stat_user_indexes s JOIN pg_index i ON i.indexrelid = s.indexrelid
WHERE s.idx_scan = 0 AND NOT i.indisunique AND NOT i.indisprimary AND NOT i.indisexclusion
  AND NOT EXISTS (SELECT 1 FROM pg_constraint c WHERE c.conindid = s.indexrelid)
ORDER BY pg_relation_size(s.indexrelid) DESC LIMIT 20;
```

Spare: the same columns as another index, or only the first ones of it

```sql
WITH ix AS (
  SELECT i.indexrelid, i.indrelid, i.indisunique, c.relam, i.indnkeyatts,
         (i.indkey::int2[])[0:i.indnkeyatts - 1] AS keys, (i.indclass::oid[])[0:i.indnkeyatts - 1] AS classes,
         (i.indoption::int2[])[0:i.indnkeyatts - 1] AS options, i.indnatts
  FROM pg_index i JOIN pg_class c ON c.oid = i.indexrelid JOIN pg_am am ON am.oid = c.relam
  WHERE i.indpred IS NULL AND i.indexprs IS NULL AND i.indisvalid AND am.amname = 'btree'
)
SELECT a.indrelid::regclass AS table_name, a.indexrelid::regclass AS spare, b.indexrelid::regclass AS covered_by,
       pg_size_pretty(pg_relation_size(a.indexrelid)) AS size
FROM ix a JOIN ix b ON a.indrelid = b.indrelid AND a.indexrelid <> b.indexrelid
 AND a.keys = b.keys[1:a.indnkeyatts] AND a.classes = b.classes[1:a.indnkeyatts] AND a.options = b.options[1:a.indnkeyatts]
WHERE NOT a.indisunique AND a.indnatts = a.indnkeyatts
  AND (a.indnkeyatts < b.indnkeyatts OR b.indisunique OR a.indexrelid > b.indexrelid)
  AND a.indrelid NOT IN (SELECT oid FROM pg_class WHERE relnamespace = 'pg_catalog'::regnamespace)
ORDER BY pg_relation_size(a.indexrelid) DESC;
```

Invalid: a concurrent build that failed. It is kept up to date and never read.

```sql
SELECT i.indrelid::regclass AS table_name, i.indexrelid::regclass AS index_name, pg_get_indexdef(i.indexrelid) AS build_again
FROM pg_index i WHERE NOT i.indisvalid;
```

Foreign keys with no index on the child's side. Deleting or renumbering a parent row then reads the whole child table.

```sql
SELECT c.conrelid::regclass AS child, c.conname AS foreign_key, c.confrelid::regclass AS parent,
       (SELECT string_agg(a.attname, ', ' ORDER BY k.n) FROM unnest(c.conkey) WITH ORDINALITY k(attnum, n)
        JOIN pg_attribute a ON a.attrelid = c.conrelid AND a.attnum = k.attnum) AS columns,
       pg_size_pretty(pg_relation_size(c.conrelid)) AS child_size
FROM pg_constraint c
WHERE c.contype = 'f' AND NOT EXISTS (
  SELECT 1 FROM pg_index i WHERE i.indrelid = c.conrelid AND i.indisvalid AND i.indpred IS NULL
    AND (i.indkey::int2[])[0:cardinality(c.conkey) - 1] @> c.conkey)
ORDER BY pg_relation_size(c.conrelid) DESC;
```

Large tables read whole, again and again. Each is a question, not an answer: find the query behind it before adding an index.

```sql
SELECT relid::regclass AS table_name, seq_scan AS whole_reads, seq_tup_read / nullif(seq_scan, 0) AS rows_each_time,
       idx_scan AS index_reads, n_live_tup AS rows
FROM pg_stat_user_tables
WHERE n_live_tup > 10000 AND seq_scan > 50
ORDER BY seq_tup_read DESC LIMIT 15;
```
