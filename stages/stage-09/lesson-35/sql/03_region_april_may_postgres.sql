-- Lesson 35: April versus May net revenue by region.
-- The change column shows which region explains the drop.
SELECT
    region,
    count(*) FILTER (WHERE order_date >= DATE '2027-04-01' AND order_date < DATE '2027-05-01') AS april_orders,
    coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-04-01' AND order_date < DATE '2027-05-01'), 0) AS april_revenue,
    count(*) FILTER (WHERE order_date >= DATE '2027-05-01' AND order_date < DATE '2027-06-01') AS may_orders,
    coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-05-01' AND order_date < DATE '2027-06-01'), 0) AS may_revenue,
    coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-05-01' AND order_date < DATE '2027-06-01'), 0)
      - coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-04-01' AND order_date < DATE '2027-05-01'), 0) AS revenue_change
FROM harbormart_orders
GROUP BY region
ORDER BY revenue_change;
