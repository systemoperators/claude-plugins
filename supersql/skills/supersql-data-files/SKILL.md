---
name: supersql-data-files
description: "CSV, Excel, Parquet and JSON files asked in SQL: add a file, see its columns, answer a question from it, join two files, and get the result as another kind of file. Use when the person gives a spreadsheet or data file and wants numbers from it, wants to combine or compare files, asks to convert CSV to Parquet, Excel to CSV or the like, or has a file too big for a spreadsheet."
---

# Asking data files

## The way through

1. add_files with the attached file, or its https address in file_url. The first time it asks the person to sign in or Try Without an Account; a guest's files are deleted after 24 hours. It answers the tables, their rows, and the columns that link one file to another.
2. describe_table for the columns and types, before any query. Never guess a column's name.
3. Look before counting: `SELECT * FROM orders LIMIT 5`, and `SUMMARIZE orders` for each column's smallest and largest value, how many differ and how many are missing.
4. run_query with connection "Files" for the question. It is DuckDB, read only.
5. Say the answer in a sentence with its number, then the table. draw_chart when the shape matters more than the values: a line over time, bars for a comparison.
6. convert_file for a file to keep: the whole file, or a query's result, as CSV, Excel, Parquet or JSON.

## Check the file before you trust it

- A number read as text has something in it: `$`, a comma, `n/a`. Find them: `SELECT DISTINCT amount FROM t WHERE amount IS NOT NULL AND TRY_CAST(amount AS DOUBLE) IS NULL LIMIT 20`.
- Dates: 03/04/2026 is March or April. Look for a day above 12, and ask if there is none.
- A total row at the bottom of a spreadsheet doubles every sum.
- Rows counted twice: `SELECT id, count(*) FROM t GROUP BY id HAVING count(*) > 1`.
- Ids and postcodes with leading zeros must stay text.

Tell the person what you found and what you did about it. A file that needs real cleaning: supersql-cleaning-files.

## Joining files

Say which column joins them, and check it before using it: how many rows on each side find a partner, and whether either side repeats the key.

```sql
SELECT count(*) AS orders, count(c.id) AS with_a_customer, count(DISTINCT o.id) AS different_orders
FROM orders o LEFT JOIN customers c ON c.id = o.customer_id;
```

If `orders` is more than `different_orders`, the customers repeat, and every sum after this join is too high. Names and emails match better as `lower(trim(email))`.

The same query can read the Sample Shop beside the person's files, as `sample.orders`, which helps when they only want to try it.

## Which kind of file

- Parquet: small, quick, keeps the types. For anything a program reads next.
- CSV: everything opens it, nothing remembers its types.
- Excel: for people. A sheet holds 1,048,576 rows; past that, give CSV or Parquet.
- JSON: for a web app. One object a line for large ones.

Files that are large, or should not leave the computer, open in the Supersql app on a Mac, iPhone or iPad: a folder of files becomes tables, and joins with a Postgres. supersql-app has the rest.
