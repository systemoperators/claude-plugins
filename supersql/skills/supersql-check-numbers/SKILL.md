---
name: supersql-check-numbers
description: "Wrong numbers in SQL: totals too high, rows missing, two reports that disagree, a dashboard that does not match Stripe or the spreadsheet. How to find the cause in a few queries: joins that repeat rows, NULLs, time zones, half-open dates, rounding, and different meanings. Use when the person says a number looks wrong, asks why two queries or reports do not match, or wants a query's result verified."
---

# When the numbers do not match

Do not reread the query until something looks odd. Narrow it down: find the smallest slice where the two disagree, then look at the rows in it.

## 1. How much, and which way

- Too high by a round multiple, or by more where customers have more orders: a join repeats rows.
- Too low: an inner join or a `WHERE` drops rows, or NULLs fall out.
- Off by a little, most at the start and the end of a period: days cut in different time zones, or the last day left out.
- Off by cents: floats, or rounding each line and then adding.
- Off by the same share everywhere: tax, currency, refunds, cents taken for dollars.

## 2. Halve it

Group both sides by month and find one month that differs, then by day, then by status, then list the ids of one day. Ten rows side by side end the argument. Once there are two lists, let the database compare them:

```sql
SELECT coalesce(a.order_id, b.id) AS order_id, a.paid, b.total
FROM (SELECT order_id, sum(amount) AS paid FROM billing.payments WHERE status = 'succeeded' GROUP BY 1) a
FULL JOIN (SELECT o.id, sum(i.quantity * i.unit_price) AS total FROM orders o JOIN shop.order_items i ON i.order_id = o.id WHERE o.status = 'paid' GROUP BY 1) b ON b.id = a.order_id
WHERE a.paid IS DISTINCT FROM b.total::decimal(10, 2)
ORDER BY 1 LIMIT 20;
```

An id on one side only is a filter or a join; an id on both with other amounts is arithmetic. This one runs on the Sample Shop with run_query, and finds payments taken for orders later cancelled or refunded.

## 3. The usual causes

A join that repeats rows. One order with three lines and two payments becomes six rows, and both sums are wrong. Compare `count(*)` with `count(DISTINCT o.id)` after every join. The fix is to add up each side by itself in a `WITH` step, one row per order, and then join. `SUM(DISTINCT total)` is not a fix: it drops two orders that happen to cost the same.

NULL.
- `WHERE status <> 'refunded'` leaves out rows whose status is NULL. Write `status IS DISTINCT FROM 'refunded'`.
- `NOT IN (SELECT ...)` returns nothing at all if one value in the list is NULL. Use `NOT EXISTS`.
- `count(column)` and `avg(column)` skip NULLs; `count(*)` does not.
- `a + b` is NULL when either is. `coalesce(b, 0)`, if a missing value really means zero.

A LEFT JOIN undone. `LEFT JOIN payments p ... WHERE p.status = 'ok'` throws away the orders with no payment. The condition belongs in `ON`.

Dates. `BETWEEN '2026-10-01' AND '2026-10-31'` stops at midnight as the 31st begins. Write `>= '2026-10-01' AND < '2026-11-01'`. In Postgres, `date_trunc('day', at)` cuts days in the session's zone: `date_trunc('day', at AT TIME ZONE 'America/New_York')` says which.

Two meanings. Revenue with tax and without, by order date and by payment date, before and after refunds. Often both numbers are right. Say which question each one answers, and let the person choose.

The data itself. The same event stored twice, test accounts, a late import. `GROUP BY` what should be unique, `HAVING count(*) > 1`.

## 4. Look at the query

trace_sql_lineage says which table columns a total really comes from, through each `WITH` step. compare_sql says what differs between two versions of a query, clause by clause. run_query tests the two on the Sample Shop or on files the person adds; their own database is reached through the Supersql app on their Mac.

## 5. Say it

One sentence with the cause and its size: "The dashboard is $4,210 too high: 31 orders with two payments were counted twice." Then the corrected query, and the check that shows both numbers now agree. If part of the gap is still open, say how much.
