---
name: supersql-onboarding
description: "Start with Supersql: what works with no account, the Sample Shop to try, and when the person connects for their own files. Use when the person first connects Supersql or asks what it can do."
---

# Start with Supersql

The SQL tools need no account: check_sql, format_sql, convert_sql, trace_sql_lineage, compare_sql, explain_query_plan and draw_chart work as soon as Supersql is added, and keep nothing.

When the person wants to try it on data, call list_tables with connection "Sample Shop": a small shop database anyone can query, read only, with run_query.

For their own data file, add_files asks them the first time to sign in or to Try Without an Account. A guest's files are deleted after 24 hours. If you can pass the attached file, pass it as file; otherwise ask for its https address and pass file_url.

Their own databases are not reached from here. The Supersql app on their Mac (supersql.app) connects to them and lets an assistant query them there, with every change waiting for their approval. Never ask for a database password in the chat.

No tool here asks first. Follow supersql-databases for the work itself.
