---
name: supersql-cleaning-files
description: "Messy CSV, Excel and Parquet files cleaned with DuckDB SQL: read the file as text, find the bad values, cast, trim, remove duplicates, save it. Use when the person has a messy CSV, Excel sheet or Parquet file: wrong types, stray spaces, duplicates, or several files to put together."
---

# Cleaning data files

DuckDB reads the files where they are, so the cleaning is one SQL script the person runs in DuckDB, or in the Supersql app on their Mac. Check the script with check_sql using the duckdb dialect before you hand it over.

The steps (duckdb.org/docs/2.0):

1. Look first. `DESCRIBE FROM 'orders.csv';` shows the columns and the types DuckDB guessed, and `SUMMARIZE FROM 'orders.csv';` shows each column's count, nulls, distinct values, smallest and largest.
2. When the types are guessed wrong, read every column as text and decide yourself: `FROM read_csv('orders.csv', all_varchar = true)`.
3. Find the values that do not convert: `SELECT amount FROM … WHERE amount IS NOT NULL AND TRY_CAST(amount AS DECIMAL(12, 2)) IS NULL`. TRY_CAST answers NULL where CAST would stop the query.
4. Clean in one SELECT, a line a column: `trim(name) AS name`, `TRY_CAST(replace(amount, ',', '') AS DECIMAL(12, 2)) AS amount`, `TRY_CAST(ordered AS DATE) AS ordered`, `nullif(trim(email), '') AS email`.
5. Remove duplicates, keeping the latest of each: `QUALIFY row_number() OVER (PARTITION BY order_id ORDER BY updated DESC) = 1`.
6. Put several files together: `FROM 'exports/*.csv'` reads every file the pattern matches; `UNION BY NAME` joins files whose columns are in another order.
7. Save the clean copy beside the original, never over it: `COPY (SELECT …) TO 'orders-clean.parquet' (FORMAT parquet);`. Parquet keeps the types; CSV and Excel (`FORMAT xlsx`) are for people who open it in a spreadsheet.

Tell the person how many rows went in and came out, and how many values each step changed or set to NULL, so nothing disappears unseen. draw_chart draws a clean result as a chart when they want to see it.
