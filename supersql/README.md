# Supersql

SQL client and database client for Postgres and SQLite files on your Mac. In Claude, check, fix, convert and explain SQL for Postgres, MySQL and SQLite, and ask a CSV, Excel or SQLite file questions.

Try asking:
• Is there anything wrong with this query?
• Move this MySQL schema to Postgres.
• Why is this query slow? Here is the EXPLAIN.

Claude can also turn a file into another format, with a download link. It never changes a database or asks for a password, and a file added without an account is deleted after 24 hours.

Everything here is free. Supersql Pro, a single payment, adds more databases in the Supersql app.

You need no account: paste a query and ask. Your own databases need the Supersql app on your Mac. Claude cannot reach them without it.

## What the plugin holds

- one MCP server, Supersql, at https://mcp.supersql.app/mcp over streamable HTTP. Connecting opens Supersql's own sign-in page (OAuth 2.1); the plugin carries no key, token or password
- skills, which tell Claude how to use its tools:
  - supersql-agents: Agents on the person's own Postgres and SQLite databases, through the Supersql app on a Mac: Claude Code, Claude Desktop and Cursor through the app's local MCP server, read only, with every change waiting for Touch ID; Claude on the web running saved queries through the Mac. Use when the person asks how to let Claude Code or Cursor query their Postgres or database, about an MCP server for Postgres or PlanetScale, or why Supersql's tools cannot see their database.
  - supersql-app: SQL client and database client for Mac, iPhone and iPad, for Postgres, SQLite, DuckDB and data files, the Supersql app: a folder opens as a project with its data files as tables and its .sql files as saved queries; answers as rows, a chart or a query plan; formula columns and totals; and writes that wait for approval. Use when the person asks for a SQL client or database GUI for Mac or iPhone, how to query a CSV, Parquet, Excel or SQLite file, how to join a file to a Postgres table, or how to open a folder of data in Supersql.
  - supersql-check-numbers: Wrong numbers in SQL: totals too high, rows missing, two reports that disagree, a dashboard that does not match Stripe or the spreadsheet. How to find the cause in a few queries: joins that repeat rows, NULLs, time zones, half-open dates, rounding, and different meanings. Use when the person says a number looks wrong, asks why two queries or reports do not match, or wants a query's result verified.
  - supersql-cleaning-files: Messy CSV, Excel and Parquet files cleaned with DuckDB SQL: read the file as text, find the bad values, cast, trim, remove duplicates, save it. Use when the person has a messy CSV, Excel sheet or Parquet file: wrong types, stray spaces, duplicates, or several files to put together.
  - supersql-connect-database: Database connection strings that work: Postgres on PlanetScale, Supabase, Neon, AWS RDS or your own server, the direct address or the pooler, TLS, a role that can only read, and each connection error with its fix. Use when the person wants to connect to a database, asks what their connection string or DATABASE_URL should be, looks for a SQL client or database client to connect with, or pastes an error such as "password authentication failed", "connection refused", "timeout" or "too many connections".
  - supersql-data-files: CSV, Excel, Parquet and JSON files asked in SQL: add a file, see its columns, answer a question from it, join two files, and get the result as another kind of file. Use when the person gives a spreadsheet or data file and wants numbers from it, wants to combine or compare files, asks to convert CSV to Parquet, Excel to CSV or the like, or has a file too big for a spreadsheet.
  - supersql-database-health: Postgres health check: is this database in good shape? A read-only checkup in order of what hurts first (transaction ids, stuck transactions, connections, replication slots, dead rows, indexes, slow queries, ids about to run out), with the SQL, what each number means and a short report. Use when the person asks whether their database is healthy, wants a database audit, review or checkup, asks why Postgres is slow, full or using CPU, or wants to know what to fix first.
  - supersql-databases: SQL client and database client tools for Postgres, MySQL and SQLite SQL: checking it, converting it between databases, explaining a query or its plan, querying the Sample Shop or the person's data files, and drawing rows as a chart. Use when the person gives SQL, a query plan or a data file and wants it checked, moved to another database, explained, queried or drawn as a chart.
  - supersql-duckdb-2: SQL for DuckDB 2.0: what changed from 1.x, and the DuckDB syntax that makes a query shorter. Use when the person uses DuckDB, or SQL written for DuckDB 1.x stopped working or behaves differently.
  - supersql-evidence-pages: Supersql's live Markdown pages: a project's README.md and every Markdown page in it, in Evidence's format, open with their numbers and charts run from their SQL blocks. Use when the person asks for a SQL dashboard or report in Markdown, Evidence.dev pages on a Mac or iPhone, or a page whose numbers update from a query.
  - supersql-indexes: Database indexes for Postgres, MySQL and SQLite: which to add, which to drop, and how to write one the planner uses. Column order, partial, covering and expression indexes, and the SQL that finds missing, unused, duplicate and broken indexes in Postgres. Use when the person asks what index a query needs, why an index is not used, whether they have too many indexes, or wants their indexes reviewed.
  - supersql-move-database: Database migration from MySQL, SQLite or SQL Server to Postgres, or the other way: convert the schema and the queries, copy the rows, prove that nothing was lost, and switch with little downtime. Use when the person wants to move or migrate a database, convert a MySQL dump to Postgres, leave SQLite for Postgres, or make an app's SQL work on another database.
  - supersql-mysql: MySQL's SQL, for people coming to it or leaving it: what differs from Postgres and SQLite, reading its EXPLAIN, indexes and upserts in InnoDB, schema changes without locking, and checking or converting a MySQL query or dump. Use when the person writes, fixes or converts MySQL or MariaDB SQL, asks why a query works in one database and not in MySQL, or uses PlanetScale's MySQL (Vitess).
  - supersql-onboarding: SQL client and database client for Postgres and SQLite, and tools that check and convert SQL for Postgres, MySQL and SQLite: Supersql for someone new. What the Mac, iPhone and iPad app does and where to get it, what the tools do with no account, and where their own databases are reached. Use when the person first connects Supersql, asks what it can do, or looks for a SQL client, a Postgres or PlanetScale app, or a way to query CSV, Parquet or Excel files.
  - supersql-planetscale: Postgres client and database client for PlanetScale, Supabase, Neon and any other Postgres, the Supersql app: a read-only role Supersql makes for itself, the database's cost month by month and where to save, Query Insights, and an overview of any Postgres. Use when the person asks about a PlanetScale client, PlanetScale costs or Query Insights, a Postgres GUI for Mac or iPhone, or why their Postgres is slow or full.
  - supersql-pro: Supersql free and Supersql Pro: the free app keeps one database connection with any number of files, schedules, alerts and agents; Pro, one purchase for Mac, iPhone and iPad, adds more connections, joins across databases and Materialize into a database. Supersql's tools in the chat need no Pro. Use when the person asks what Supersql costs, whether it is free, what Pro gives, or why a second connection or a join across databases asks for Pro.
  - supersql-query-plans: Query plans from Postgres, MySQL or DuckDB, EXPLAIN and EXPLAIN ANALYZE, read for you: the steps, the slowest one, and what it says to fix. Use when the person pastes a query plan or asks what a plan means.
  - supersql-read-and-review-sql: SQL review: understand a long query somebody else wrote, say what it does in plain words, trace a column to its table, and review a change to a query or a migration for mistakes, risk and speed. Use when the person asks what a query does, inherits SQL they did not write, asks where a number comes from, or wants a pull request, a query change or a migration reviewed.
  - supersql-reports: SQL for the numbers a business asks for: revenue by month with growth, running totals, top products and their share, new and returning customers, retention cohorts, funnels, and actual against target. Each written so it stays right, for Postgres and DuckDB. Use when the person wants a report, metric, dashboard query, cohort, funnel, retention, growth, target or top-N in SQL, or asks a business question about data they can query.
  - supersql-safe-changes: Safe changes to a live Postgres or MySQL database, its rows or its schema, without losing data or blocking the app: try it, count it, lock little. Use when the person wants to update or delete rows, or change a table, on a database people use.
  - supersql-schedules: Saved queries in Supersql: plain .sql files in the project's folder, run on a schedule on the Mac with every run kept, a notification when a number goes past a line, and results exported as Parquet, CSV or Excel. Use when the person asks how to run a SQL query on a schedule, get an alert when a number changes, track a metric over time, or export query results to Excel, CSV or Parquet.
  - supersql-schema-design: Database schema design for Postgres, MySQL and SQLite: tables, keys, column types, constraints and relationships that stay right as the data grows, and a review of a schema somebody already has. Use when the person asks how to model something in a database, wants tables designed or a CREATE TABLE written, asks which type, key or id to use, or wants their schema reviewed.
  - supersql-slow-queries: Slow SQL queries in Postgres, MySQL, SQLite and DuckDB: why one is slow and what to change, from its plan, then from the query itself. Use when the person says a query is slow, times out, or got slower.
  - supersql-sqlite: SQLite databases: open a .sqlite or .db file and ask about it, write SQL that SQLite takes, dates, types and ALTER TABLE in SQLite, settings for an app that uses it, and moving it to Postgres. Use when the person has a SQLite file, looks for a SQLite client or viewer for Mac or iPhone, writes SQL for an app on SQLite, or gets "database is locked".
  - supersql-stuck-database: Postgres that is stuck right now: queries that hang, a migration that will not finish, "too many clients already", deadlocks, a lock nobody can find. What to look at first, who blocks whom, and how to end it with the least damage. Use when the person says their database hangs, is locked or stopped answering, when a query or migration waits forever, or they paste a deadlock, lock timeout or connection limit error.
  - supersql-writing-sql: SQL for Postgres, MySQL, SQLite and more that reads clearly and does what it says: checking it, laying it out and moving it between databases. Use when you write SQL for the person, or they ask you to review, fix or tidy a query.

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
