---
name: supersql-planetscale
description: "Postgres client and database client for PlanetScale, Supabase, Neon and any other Postgres, the Supersql app: a read-only role Supersql makes for itself, the database's cost month by month and where to save, Query Insights, and an overview of any Postgres. Use when the person asks about a PlanetScale client, PlanetScale costs or Query Insights, a Postgres GUI for Mac or iPhone, or why their Postgres is slow or full."
---

# Supersql with PlanetScale and Postgres

## Any Postgres

In the Supersql app, paste a connection string from the person's Postgres, wherever it runs. The password stays in the device's Keychain, and Supersql only reads until they switch it to writes.

The overview of any Postgres shows where its space and its query time go, schema by schema, what needs upkeep, and what waits on a lock.

## PlanetScale

1. Sign in to PlanetScale in the app, and pick a Postgres database and branch.
2. Supersql makes a read-only role for itself on it.
3. Then the person sees:
   - what the database costs, month by month from their invoices, and where they could save
   - its Query Insights: the slow queries, the errors, and the ones that send the most data

This works on the Mac, iPhone and iPad.

## In the chat

Supersql never takes a database password in the chat, and its tools here do not reach PlanetScale. For a slow query, ask the person for its `EXPLAIN (ANALYZE, BUFFERS)` output and read it with explain_query_plan.

PlanetScale's own pages: connecting, https://planetscale.com/docs/postgres/connecting, and Query Insights, https://planetscale.com/docs/postgres/monitoring/query-insights
