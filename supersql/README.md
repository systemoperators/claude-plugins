# Supersql

Supersql reads SQL with the parser its Mac app uses, for Postgres, MySQL, SQLite, DuckDB, SQL Server, BigQuery, Snowflake and more. It finds the mistakes in a query with their line and column, and lays a query out one clause to a line. It moves a query or a whole schema dump to another database, and says what changed beyond the words, such as an unsigned number widened or an ENUM kept as a check. It traces where each column of a result comes from, compares two versions of a query clause by clause, and reads a pasted EXPLAIN to name the slowest step and what to fix. Add a CSV, Excel, Parquet, JSON, SQLite or DuckDB file and ask about it: Supersql queries it with DuckDB, joins it with your other files and finds the links between them. It turns a file or a result into another format, with a download link. It draws rows as a chart, picked as the Supersql app picks one. A sample shop database is there to try. No account is needed, and a file added without one is deleted after 24 hours. Supersql never asks for a database password in the chat: your own databases are reached through the Supersql app on your Mac.

## What the plugin holds

- one MCP server, Supersql, at https://mcp.supersql.app/mcp over streamable HTTP. Connecting opens Supersql's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - supersql-cleaning-files: Clean a CSV, Excel or Parquet file with DuckDB SQL: read it as text, find the bad values, cast, trim, remove duplicates, save it. Use when the person has a messy CSV, Excel sheet or Parquet file: wrong types, stray spaces, duplicates, or several files to put together.
  - supersql-databases: Check, lay out and convert SQL between databases, trace where a column comes from, compare two versions of a query, read a query plan, query the Sample Shop or the person's data files, and draw rows as a chart. Use when the person gives SQL, a query plan or a data file and wants it checked, moved to another database, explained, queried or drawn as a chart.
  - supersql-duckdb-2: Write SQL for DuckDB 2.0: what changed from 1.x, and the DuckDB syntax that makes a query shorter. Use when the person uses DuckDB, or SQL written for DuckDB 1.x stopped working or behaves differently.
  - supersql-onboarding: Start with Supersql: what works with no account, the Sample Shop to try, and when the person connects for their own files. Use when the person first connects Supersql or asks what it can do.
  - supersql-query-plans: Read an EXPLAIN or EXPLAIN ANALYZE plan from Postgres or DuckDB: the steps, the slowest one, and what it says to fix. Use when the person pastes a query plan or asks what a plan means.
  - supersql-safe-changes: Change data or a schema on a live database without losing rows or blocking the app: try it, count it, lock little. Use when the person wants to update or delete rows, or change a table, on a database people use.
  - supersql-slow-queries: Find why a SQL query is slow and what to change: from its plan, then from the query itself. Use when the person says a query is slow, times out, or got slower.
  - supersql-writing-sql: Write SQL that reads clearly and does what it says: check it, lay it out, and move it between databases. Use when you write SQL for the person, or they ask you to review, fix or tidy a query.

## Install

In Claude, add Supersql from the directory. In Claude Code:

```
/plugin install supersql --marketplace systemoperators/claude-plugins
```

## What it runs and sends

Nothing runs on your computer: no command, hook or script. Claude sends a tool call to https://mcp.supersql.app/mcp only when you ask for something Supersql does, and the call carries only what that tool needs. Data handling is in the privacy policy below.

## Links

- Documentation: https://supersql.app
- Privacy policy: https://supersql.app/privacy
- Terms: https://supersql.app/terms
- Support: https://supersql.app/contact

By system operator (System Operator LLC). MIT license.
