-- Lesson 35: monthly decision metrics for the executive question.
-- Question: May net revenue is lower than April. Is each order smaller, or are there fewer orders?
SELECT
    to_char(order_date, 'YYYY-MM')                         AS month,
    count(*)                                               AS orders,
    sum(net_revenue)                                       AS net_revenue,
    round(sum(net_revenue) / count(*), 2)                  AS avg_order_value
FROM harbormart_orders
GROUP BY 1
ORDER BY 1;
