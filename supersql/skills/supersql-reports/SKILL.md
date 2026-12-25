---
name: supersql-reports
description: "SQL for the numbers a business asks for: revenue by month with growth, running totals, top products and their share, new and returning customers, retention cohorts, funnels, and actual against target. Each written so it stays right, for Postgres and DuckDB. Use when the person wants a report, metric, dashboard query, cohort, funnel, retention, growth, target or top-N in SQL, or asks a business question about data they can query."
---

# Reports in SQL

Settle the meaning before the SQL: most wrong reports are right queries for another question. Ask, or state what you assumed:

- What counts? Paid orders, or all of them? Refunds taken off, in the month of the sale or of the refund?
- Whose day? Midnight in UTC is not midnight in New York.
- Is the last period over? A month half done looks like a fall. Leave it out, or say so.
- One row per what? Write it down, and check the result has that many rows.

Every query below runs as it is on the Sample Shop with run_query (connection "Sample Shop"), so show one there first and then change the names. draw_chart draws the result.

## Revenue by month, with growth

Money sits on the order's lines, so sum the lines and join each order once. The months come from a calendar, or a month with no sales vanishes and the growth after it lies.

```sql
WITH months AS (
  SELECT unnest(generate_series(DATE '2026-05-01', DATE '2026-10-01', INTERVAL 1 MONTH))::date AS month
), sales AS (
  SELECT date_trunc('month', o.ordered_at)::date AS month, round(sum(i.quantity * i.unit_price)::decimal, 2) AS revenue
  FROM orders o JOIN shop.order_items i ON i.order_id = o.id
  WHERE o.status = 'paid'
  GROUP BY 1
)
SELECT m.month, coalesce(s.revenue, 0) AS revenue,
       sum(coalesce(s.revenue, 0)) OVER (ORDER BY m.month) AS running_total,
       round(100.0 * (s.revenue - lag(s.revenue) OVER (ORDER BY m.month)) / nullif(lag(s.revenue) OVER (ORDER BY m.month), 0), 1) AS growth_percent
FROM months m LEFT JOIN sales s USING (month)
ORDER BY m.month;
```

In Postgres, write the first step as `SELECT generate_series(DATE '2026-05-01', DATE '2026-10-01', INTERVAL '1 month')::date AS month`.

## Top products, and how much of everything they are

```sql
WITH sold AS (
  SELECT p.category, p.name, round(sum(i.quantity * i.unit_price)::decimal, 2) AS revenue
  FROM shop.order_items i JOIN orders o ON o.id = i.order_id JOIN products p ON p.id = i.product_id
  WHERE o.status = 'paid'
  GROUP BY p.category, p.name
)
SELECT category, name, revenue,
       round(100.0 * revenue / sum(revenue) OVER (), 1) AS percent_of_all,
       rank() OVER (PARTITION BY category ORDER BY revenue DESC) AS place_in_category
FROM sold
ORDER BY revenue DESC LIMIT 10;
```

For the best three of each category, put this in one more `WITH` step and keep `place_in_category <= 3`; DuckDB also takes `QUALIFY`.

## New and returning customers

A customer's first order decides, so find it over all time and only then cut to the months shown.

```sql
WITH first_order AS (
  SELECT customer_id, min(date_trunc('month', ordered_at)) AS joined FROM orders WHERE status = 'paid' GROUP BY 1
)
SELECT date_trunc('month', o.ordered_at)::date AS month,
       count(DISTINCT o.customer_id) FILTER (WHERE date_trunc('month', o.ordered_at) = f.joined) AS new_customers,
       count(DISTINCT o.customer_id) FILTER (WHERE date_trunc('month', o.ordered_at) > f.joined) AS returning_customers
FROM orders o JOIN first_order f USING (customer_id)
WHERE o.status = 'paid'
GROUP BY 1 ORDER BY 1;
```

## Retention by cohort

People grouped by the month they first bought, and how many of them bought again after 1, 2, 3 months. The size stays the same along a row; that is the check.

```sql
WITH first_order AS (
  SELECT customer_id, min(date_trunc('month', ordered_at)) AS cohort FROM orders WHERE status = 'paid' GROUP BY 1
), active AS (
  SELECT DISTINCT f.cohort, o.customer_id,
         (extract(year FROM o.ordered_at) - extract(year FROM f.cohort)) * 12 + extract(month FROM o.ordered_at) - extract(month FROM f.cohort) AS months_later
  FROM orders o JOIN first_order f USING (customer_id) WHERE o.status = 'paid'
), sizes AS (SELECT cohort, count(*) AS customers FROM first_order GROUP BY 1)
SELECT a.cohort::date AS cohort, s.customers, a.months_later, count(*) AS came_back,
       round(100.0 * count(*) / s.customers, 1) AS percent
FROM active a JOIN sizes s USING (cohort)
GROUP BY a.cohort, s.customers, a.months_later
ORDER BY a.cohort, a.months_later;
```

A young cohort has no later months yet. Leave the cell empty; zero would say that nobody came.

## A funnel

Each step counts only those who did the step before, one row per person or order. Here: ordered, tried to pay, paid, and neither cancelled nor refunded since.

```sql
SELECT count(*) AS ordered,
       count(*) FILTER (WHERE p.tried) AS tried_to_pay,
       count(*) FILTER (WHERE p.paid) AS paid,
       count(*) FILTER (WHERE p.paid AND o.status = 'paid') AS kept,
       round(100.0 * count(*) FILTER (WHERE p.paid AND o.status = 'paid') / nullif(count(*), 0), 1) AS kept_percent
FROM orders o LEFT JOIN (
  SELECT order_id, true AS tried, bool_or(status = 'succeeded') AS paid FROM billing.payments GROUP BY order_id
) p ON p.order_id = o.id;
```

## Actual against target

Targets sit at their own level, here a country and a month. Bring the sales to that same level first, and start from the targets, so a country that sold nothing still shows.

```sql
WITH sales AS (
  SELECT c.country, strftime(o.ordered_at, '%Y-%m') AS month, sum(i.quantity * i.unit_price) AS revenue
  FROM orders o JOIN customers c ON c.id = o.customer_id JOIN shop.order_items i ON i.order_id = o.id
  WHERE o.status = 'paid'
  GROUP BY 1, 2
)
SELECT t.country, t.month, t.revenue_target AS target, round(coalesce(s.revenue, 0)::decimal, 2) AS revenue,
       round((100.0 * coalesce(s.revenue, 0) / nullif(t.revenue_target, 0))::decimal, 1) AS percent_of_target
FROM targets t LEFT JOIN sales s USING (country, month)
ORDER BY t.month, percent_of_target;
```

Then check the other way: a country that sold and has no target is missing from this list, so say how much its sales were.

## Before you hand it over

- The parts add up to the whole: the months to the total, the categories to all sales. Run that second query.
- An average of averages is not the average. Divide the sums.
- A median tells more than an average where a few orders are huge: `percentile_cont(0.5) WITHIN GROUP (ORDER BY total)`.
- Check it with check_sql. Moving it to MySQL or SQLite: convert_sql, which rewrites the months, the `FILTER` and the intervals.

When two reports disagree, supersql-check-numbers. To run a report every day, or keep it as a page with live charts, the Supersql app: supersql-schedules and supersql-evidence-pages.
