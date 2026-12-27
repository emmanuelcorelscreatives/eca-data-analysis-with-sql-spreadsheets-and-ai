SET search_path TO lesson23, public;

WITH ch_monthly AS (
    SELECT channel, order_month, COUNT(*) AS orders, ROUND(SUM(net_amount), 2) AS month_rev
    FROM orders
    GROUP BY channel, order_month
),
win AS (
    SELECT
        channel,
        order_month,
        orders,
        month_rev,
        ROUND(SUM(month_rev) OVER (
            PARTITION BY channel
            ORDER BY order_month
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ), 2) AS channel_running_total,
        LAG(month_rev) OVER (PARTITION BY channel ORDER BY order_month) AS prev_month_rev,
        ROUND(month_rev - LAG(month_rev) OVER (PARTITION BY channel ORDER BY order_month), 2) AS mom_delta
    FROM ch_monthly
)
SELECT * FROM win
WHERE channel = 'Online'
ORDER BY order_month;
