-- Stage 6, Lesson 23: Running Totals, Explicit Frames, LAG/LEAD & Period-over-Period Growth

-- 1. FAILURE-FIRST: Default RANGE frame lumps same-day peers vs explicit ROWS frame
SELECT
    order_date,
    order_id,
    net_amount,
    ROUND(SUM(net_amount) OVER (ORDER BY order_date), 2) AS default_range_sum,
    ROUND(SUM(net_amount) OVER (
        ORDER BY order_date, order_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ), 2) AS explicit_rows_sum
FROM lesson23.orders
WHERE order_month = '2026-10'
ORDER BY order_date, order_id
LIMIT 6;

-- 2. MONTHLY RUNNING TOTAL, 3-MONTH ROLLING AVERAGE, LAG/LEAD & NULLIF-SAFE MoM GROWTH
WITH monthly AS (
    SELECT
        order_month,
        COUNT(*) AS orders,
        ROUND(SUM(net_amount), 2) AS month_rev
    FROM lesson23.orders
    GROUP BY order_month
)
SELECT
    order_month,
    orders,
    month_rev,
    ROUND(SUM(month_rev) OVER (
        ORDER BY order_month
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ), 2) AS running_total,
    ROUND(AVG(month_rev) OVER (
        ORDER BY order_month
        ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
    ), 2) AS rolling_3m_avg,
    LAG(month_rev) OVER (ORDER BY order_month) AS prev_month_rev,
    ROUND(
        100.0 * (month_rev - LAG(month_rev) OVER (ORDER BY order_month))
        / NULLIF(LAG(month_rev) OVER (ORDER BY order_month), 0),
        2
    ) AS mom_growth_pct,
    LEAD(month_rev) OVER (ORDER BY order_month) AS next_month_rev
FROM monthly
ORDER BY order_month;
