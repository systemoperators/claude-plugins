# Supersql

Supersql reads SQL with the parser its Mac app uses, for Postgres, MySQL, SQLite, DuckDB, SQL Server, BigQuery, Snowflake and more. It finds the mistakes in a query with their line and column, and lays a query out one clause to a line. It moves a query or a whole schema dump to another database, and says what changed beyond the words, such as an unsigned number widened or an ENUM kept as a check. It traces where each column of a result comes from, compares two versions of a query clause by clause, and reads a pasted EXPLAIN to name the slowest step and what to fix. Add a CSV, Excel, Parquet, JSON, SQLite or DuckDB file and ask about it: Supersql queries it with DuckDB, joins it with your other files and finds the links between them. It turns a file or a result into another format, with a download link. It draws rows as a chart, picked as the Supersql app picks one. A sample shop database is there to try. No account is needed, and a file added without one is deleted after 24 hours. Supersql never asks for a database password in the chat: your own databases are reached through the Supersql app on your Mac.

## What the plugin holds

- one MCP server, Supersql, at https://mcp.supersql.app/mcp over streamable HTTP. Connecting opens Supersql's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - supersql-agents: Explains how agents reach the person's own databases through the Supersql app on a Mac: Claude Code, Claude Desktop and Cursor through the app's local MCP server with read-only sessions and every change waiting for Touch ID, and Claude on the web running saved queries through the Mac. Use when the person asks how to let Claude Code or Cursor query their Postgres or database, about an MCP server for Postgres or PlanetScale, or why this connection cannot see their database.
  - supersql-app: Explains the Supersql app on Mac, iPhone and iPad: a folder opens as a project with its data files as tables and its .sql files as saved queries, completion from the person's own tables, results as rows, a chart or a query plan, formula columns and totals like a spreadsheet, ask in words, and safe writes. Use when the person asks for a SQL client or database GUI for Mac or iPhone, how to query a CSV, Parquet, Excel or SQLite file, how to join a file to a Postgres table, or how to open a folder of data in Supersql.
  - supersql-cleaning-files: Clean a CSV, Excel or Parquet file with DuckDB SQL: read it as text, find the bad values, cast, trim, remove duplicates, save it. Use when the person has a messy CSV, Excel sheet or Parquet file: wrong types, stray spaces, duplicates, or several files to put together.
  - supersql-databases: Check, lay out and convert SQL between databases, trace where a column comes from, compare two versions of a query, read a query plan, query the Sample Shop or the person's data files, and draw rows as a chart. Use when the person gives SQL, a query plan or a data file and wants it checked, moved to another database, explained, queried or drawn as a chart.
  - supersql-duckdb-2: Write SQL for DuckDB 2.0: what changed from 1.x, and the DuckDB syntax that makes a query shorter. Use when the person uses DuckDB, or SQL written for DuckDB 1.x stopped working or behaves differently.
  - supersql-evidence-pages: Explains Supersql's live Markdown pages: a project's README.md and every Markdown page in it, in Evidence's format, open with their numbers and charts run from their SQL blocks. Use when the person asks for a SQL dashboard or report in Markdown, Evidence.dev pages on a Mac or iPhone, or a page whose numbers update from a query.
  - supersql-onboarding: Starts a person on Supersql: what the Mac, iPhone and iPad app does and where to get it, what this connection does with no account, the Sample Shop to try, and where their own databases are reached. Use when the person first connects Supersql, asks what it can do, or looks for a SQL client, a Postgres or PlanetScale app, or a way to query CSV, Parquet or Excel files.
  - supersql-planetscale: Explains Supersql with PlanetScale Postgres and any Postgres: sign in to PlanetScale and Supersql makes a read-only role for itself, the database's cost month by month from the invoices, where to save, Query Insights (slow queries, errors, the queries that send the most data), and the overview of any Postgres. Use when the person asks about a PlanetScale client, PlanetScale costs or Query Insights, a Postgres GUI for Mac or iPhone, or why their Postgres is slow or full.
  - supersql-pro: Explains what in Supersql is free and what Pro adds: the free app keeps one database connection with any number of files and their joins, schedules, alerts and agents; Pro, one purchase with no subscription for Mac, iPhone and iPad, adds more connections, joins across databases and Materialize into a database; and this connection needs no Pro. Use when the person asks what Supersql costs, whether it is free, what Pro gives, or why a second connection or a join across databases asks for Pro.
  - supersql-query-plans: Read an EXPLAIN or EXPLAIN ANALYZE plan from Postgres or DuckDB: the steps, the slowest one, and what it says to fix. Use when the person pastes a query plan or asks what a plan means.
  - supersql-safe-changes: Change data or a schema on a live database without losing rows or blocking the app: try it, count it, lock little. Use when the person wants to update or delete rows, or change a table, on a database people use.
  - supersql-schedules: Explains saved queries in Supersql: plain .sql files in the project's folder, run on a schedule on the Mac, every run kept, a notification when a number goes past a line, the number over time, and results exported as Parquet, CSV or Excel. Use when the person asks how to run a SQL query on a schedule, get an alert when a number changes, track a metric over time, or export query results to Excel, CSV or Parquet.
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
