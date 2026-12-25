---
name: supersql-databases
description: "SQL client and database client tools for Postgres, MySQL and SQLite SQL: checking it, converting it between databases, explaining a query or its plan, querying the Sample Shop or the person's data files, and drawing rows as a chart. Use when the person gives SQL, a query plan or a data file and wants it checked, moved to another database, explained, queried or drawn as a chart."
---

# SQL with Supersql

Supersql reads SQL with the parser the Supersql app uses, for Postgres, MySQL, SQLite, DuckDB, SQL Server, BigQuery, Snowflake, Redshift, ClickHouse, Oracle and more. General talk about databases does not need Supersql, and neither does code in another language: a Python script that reads a CSV is written as it is, with no Supersql call. Supersql's file tools are for a data file the person gives you and wants answered.

check_sql finds each mistake with its line and column, and lists the statements and the tables they touch. It reads the text only, so it cannot say whether a table or a column exists.

format_sql lays a query out one clause to a line.

convert_sql moves one query or a whole schema dump to another database. Tell the person its notes, which say what changed beyond the words: an unsigned number widened, an ENUM kept as a check, an ON UPDATE that is gone and needs a trigger. Statements left out, such as MySQL's SET and LOCK TABLES lines, are in skipped with why. An INSERT that updates on a duplicate needs the table's CREATE TABLE in the same script when it moves to Postgres, which names the unique column.

trace_sql_lineage says where each result column comes from: its tables' columns and the CTEs and subqueries on the way.

compare_sql says what changed between two versions of a query, clause by clause; layout and capitals are no change.

explain_query_plan reads a pasted EXPLAIN from Postgres, MySQL or DuckDB: the steps, the slowest and what is worth a look. EXPLAIN ANALYZE gives times; a plain EXPLAIN gives estimates.

list_tables, describe_table and run_query work on the Sample Shop with connection "Sample Shop": a small shop database anyone can try (customers, orders, products, targets, shop.order_items, shop.reviews, billing.payments). The queries run read only; anything that would change data is refused.

draw_chart draws rows given as CSV as a chart, a picture in SVG: a line over dates and months, else bars with the largest first, as the Supersql app picks one. Name kind, x, y or series to draw it another way. Show the person the picture and say what it shows.

## The person's files

add_files and convert_file need the person connected, with an account or Try Without an Account; Supersql asks them the first time. add_files takes CSV, TSV, Excel, Parquet, JSON, SQLite or DuckDB. If you can pass the attached file, pass it as file; otherwise ask for its https address and pass file_url. It answers the file's tables and the links it finds between the person's files. run_query with connection "Files" queries them. convert_file turns a file or a query's result into another format and answers a download link kept for 24 hours. A file added without an account is deleted after 24 hours.

## Their own databases

Their own databases need the Supersql app on their Mac. These tools never reach the person's own databases, and Supersql never takes a database password in the chat. The Supersql app on their Mac connects to their databases and lets an assistant query them there, with every change waiting for their approval.

## Available tools

| Read tool | Returns |
|---|---|
| format_sql | the SQL laid out one clause to a line, keywords in capitals, one statement after another, in the dialect it was read in, by the parser the Supersql app uses |
| check_sql | whether the SQL reads in its dialect, each mistake with its line, column and a sentence, the statements it holds and the tables each one names |
| convert_sql | the SQL rewritten in the other dialect, statement by statement. A query gets that database's functions, types, quoting, limits and dates; a schema dump gets its tables, types, indexes and keys. Notes say each change beyond the words, and skipped each statement left out with why |
| trace_sql_lineage | for each column of the query's result, or the one named, the source tables and columns it is made from and the CTEs and subqueries it passes through, each with its SQL |
| compare_sql | whether the two queries mean the same, and each change by clause. A column added, removed or changed; a table or join added; a condition of WHERE or HAVING added or removed; GROUP BY, ORDER BY, LIMIT and the CTEs. Layout, capitals and the order of AND conditions count as no change |
| explain_query_plan | the plan's steps in order, each with its depth, rows expected and read, loops, time and share of the run. It names the slowest step and what is worth fixing, each in a sentence. It finds a table read whole to filter it, estimates far off, a filter that throws most rows away, a loop run many times, a sort that spilled to disk, and reads from disk; in MySQL also a function that keeps an index from being used, a join with no index, a subquery run for each row and a large sort |
| draw_chart | the chart as an SVG picture (also as text in svg), its title, its kind, the columns drawn, the rows read, how many labels it drew, and a note when it drew only the first ones |
| convert_file | a download link to the new file, kept for 24 hours, with its name, format, size and rows |
| list_tables | a page of that connection's tables and views with their schema, kind and estimated rows, and the cursor for the next page |
| describe_table | the table's columns with their types, nullability and defaults, its primary key, foreign keys and indexes |
| run_query | the rows, at most max_rows, with the columns and their types, whether there were more, and how long it took; the statement runs read only whatever that connection's setting |

| Write tool | What it does | Asks first |
|---|---|---|
| add_files | Add a file | No |
