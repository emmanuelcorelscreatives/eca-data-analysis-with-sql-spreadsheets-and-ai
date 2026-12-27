-- Stage 6, Lesson 23: DuckDB 2.0.1 LTS Parity Check (Explicit Frames, Running Totals, LAG/LEAD)
CREATE OR REPLACE TABLE orders AS SELECT * FROM read_csv_auto('raw/harbormart_orders_l23.csv');

WITH oct_orders AS (
    SELECT
        order_id,
        ROUND(SUM(net_amount) OVER (ORDER BY order_date), 2) AS range_sum,
        ROUND(SUM(net_amount) OVER (ORDER BY order_date, order_id ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW), 2) AS rows_sum
    FROM orders
    WHERE order_month = '2026-10'
),
monthly AS (
    SELECT order_month, ROUND(SUM(net_amount), 2) AS month_rev
    FROM orders
    GROUP BY order_month
),
m_win AS (
    SELECT
        order_month,
        month_rev,
        ROUND(SUM(month_rev) OVER (ORDER BY order_month ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW), 2) AS running_total,
        ROUND(AVG(month_rev) OVER (ORDER BY order_month ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2) AS rolling_3m_avg,
        ROUND(100.0 * (month_rev - LAG(month_rev) OVER (ORDER BY order_month)) / NULLIF(LAG(month_rev) OVER (ORDER BY order_month), 0), 2) AS mom_growth_pct
    FROM monthly
)
SELECT
    (SELECT range_sum FROM oct_orders WHERE order_id = 'HM-7057') AS hm7057_range,
    (SELECT rows_sum  FROM oct_orders WHERE order_id = 'HM-7057') AS hm7057_rows,
    (SELECT MAX(running_total) FROM m_win) AS final_running_total,
    (SELECT mom_growth_pct FROM m_win WHERE order_month = '2026-12') AS dec_mom_pct,
    (SELECT rolling_3m_avg FROM m_win WHERE order_month = '2026-12') AS dec_rolling_3m,
    ROUND((SELECT MAX(running_total) FROM m_win) - 45095.24, 2) AS rev_variance;
