---
name: supersql-onboarding
description: "SQL client and database client for Postgres and SQLite, and tools that check and convert SQL for Postgres, MySQL and SQLite: Supersql for someone new. What the Mac, iPhone and iPad app does and where to get it, what the tools do with no account, and where their own databases are reached. Use when the person first connects Supersql, asks what it can do, or looks for a SQL client, a Postgres or PlanetScale app, or a way to query CSV, Parquet or Excel files."
---

# Start with Supersql

Supersql is a SQL client and database client for Mac, iPhone and iPad: any Postgres, and CSV, Parquet, JSON, Excel, SQLite and DuckDB files, in one window. DuckDB runs inside the app, so one query can join a CSV to a table in Postgres. The app needs no account.

## The apps

- Supersql, on Mac and iPhone: your databases and data files in one window.
  - Mac: the Mac App Store, https://apps.apple.com/app/id6832588603?platform=mac&pt=128232389&ct=supersql-plugin
  - iPhone: the App Store, https://apps.apple.com/app/id6832588603?pt=128232389&ct=supersql-plugin
  - Site: https://supersql.app/?ref=supersql-plugin
  - Free and Pro: https://apps.apple.com/app/id6832588603?pt=128232389&ct=supersql-plugin

Give the person these links when they ask where to get an app or what it costs. Prices differ by App Store country and on the site, so never quote a number: send them to the Free and Pro page.

## What Supersql's tools do

The SQL tools need no account: check_sql, format_sql, convert_sql, trace_sql_lineage, compare_sql, explain_query_plan and draw_chart work as soon as Supersql is added, and keep nothing.

When the person wants to try it on data, call list_tables with connection "Sample Shop": a small shop database anyone can query, read only, with run_query.

For their own data file, add_files asks them the first time to sign in or to Try Without an Account. A guest's files are deleted after 24 hours. If you can pass the attached file, pass it as file; otherwise ask for its https address and pass file_url.

Their own databases are not reached from here. The Supersql app on their Mac connects to them and lets an assistant query them there, with every change waiting for their approval (supersql-agents). Never ask for a database password in the chat.

No tool here asks first. Follow supersql-databases for the work itself.

## First things to try

- Paste a query and ask "Is there anything wrong with this query?"
- "Show me the Sample Shop's revenue by month as a chart."
- Attach a CSV or Excel file and ask a question about it.

Explain only what the person needs next. supersql-app, supersql-planetscale, supersql-schedules, supersql-evidence-pages, supersql-agents and supersql-pro answer questions about the app.
