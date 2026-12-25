---
name: supersql-schema-design
description: "Database schema design for Postgres, MySQL and SQLite: tables, keys, column types, constraints and relationships that stay right as the data grows, and a review of a schema somebody already has. Use when the person asks how to model something in a database, wants tables designed or a CREATE TABLE written, asks which type, key or id to use, or wants their schema reviewed."
---

# Designing a schema

A schema is the part of an app that is hardest to change later, so spend the questions here. Before writing a table, ask what one row stands for, which questions the app asks most often, and which database it is. Ask too what must never happen: two orders with one number, a payment with no customer.

## The rules that pay

- One table holds one kind of thing, and one row is one of them. If you cannot say what a row is in a sentence, it is two tables.
- Each fact is kept once. A copied name or total goes wrong the day one copy changes. Copy on purpose only where the past must stand still: the price on an order line is the price on that day.
- Many to many is a table of its own with both ids as its primary key, and an index on the second id for the way back. A list in one column (`'red,blue'`) cannot be joined, checked or indexed well.
- Let the database refuse bad data: `NOT NULL` unless an unknown value means something, `UNIQUE` for what must be single, `CHECK` for ranges and statuses, `REFERENCES` for every link. The app has bugs; constraints do not forget.
- A status that lives in one column with a `CHECK` beats five booleans that can contradict each other.
- Deleted rows kept with `deleted_at` need every query and every unique rule to know about it: `CREATE UNIQUE INDEX ... WHERE deleted_at IS NULL`. Ask whether an archive table would do.

## Types

| For | Postgres | MySQL | SQLite |
|---|---|---|---|
| Id | `bigint GENERATED ALWAYS AS IDENTITY` | `BIGINT AUTO_INCREMENT` | `INTEGER PRIMARY KEY` |
| Id made outside the database | `uuid`, version 7 | `BINARY(16)`, version 7 | `TEXT` or `BLOB` |
| Money | `numeric(12, 2)`, or whole cents in `bigint` | `DECIMAL(12, 2)` | whole cents in `INTEGER` |
| A moment | `timestamptz` | `DATETIME` kept in UTC | `TEXT`, ISO 8601 in UTC |
| Text | `text`, with a `CHECK` on its length if one matters | `VARCHAR(n)`, `utf8mb4` | `TEXT` |
| Yes or no | `boolean` | `BOOLEAN`, which is `TINYINT(1)` | `INTEGER`, 0 or 1 |
| Free-form | `jsonb` | `JSON` | `TEXT` read with the JSON functions |

- Money never goes in `float` or `double`: 0.1 + 0.2 is not 0.3 there.
- Random ids (UUID version 4) land all over the index, so inserts get slower as the table outgrows memory. Version 7 begins with the time and stays in order.
- JSON is for what the app stores and hands back whole. A field you filter, join or sum on is a column.
- An `integer` id ends at 2.1 billion. `bigint` costs four bytes more and saves a hard migration.

## Indexes from the first day

The primary key and each `UNIQUE` bring their own. Postgres and SQLite do not index the child side of a foreign key; add it (InnoDB does). Leave the rest until there are queries to serve: supersql-indexes.

Partition a table when old rows are thrown away by the month or it grows past hundreds of millions of rows, not before.

## Reviewing a schema

Give the dump to check_sql for mistakes, then look for:

- tables with no primary key, links with no foreign key, foreign keys with no index
- money in floats, `timestamp` without a zone, `integer` ids on growing tables
- statuses with no check, the same fact in two places, columns that only hold NULL

Say the three that matter most, each with what goes wrong and the change that fixes it, and leave matters of taste alone.

For a file the person added, describe_table shows its columns and types. convert_sql moves a finished schema to another database, with a note for each change.

Hand over the `CREATE TABLE` statements laid out (format_sql), one line on why each table exists, and what you assumed. Changing a schema that has data in it: supersql-safe-changes.

## Read more

- Mistakes the Postgres project itself lists: https://wiki.postgresql.org/wiki/Don%27t_Do_This
- Constraints: https://www.postgresql.org/docs/current/ddl-constraints.html and types: https://www.postgresql.org/docs/current/datatype.html
- A free course on growing past one server: https://planetscale.com/learn/courses/database-scaling
- Tiger Data's Postgres guides for assistants: https://github.com/timescale/pg-aiguide
