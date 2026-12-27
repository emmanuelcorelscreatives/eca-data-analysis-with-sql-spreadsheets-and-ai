-- Lesson 35 challenge: April versus May net revenue by channel.
SELECT
    channel,
    count(*) FILTER (WHERE order_date >= DATE '2027-04-01' AND order_date < DATE '2027-05-01') AS april_orders,
    coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-04-01' AND order_date < DATE '2027-05-01'), 0) AS april_revenue,
    count(*) FILTER (WHERE order_date >= DATE '2027-05-01' AND order_date < DATE '2027-06-01') AS may_orders,
    coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-05-01' AND order_date < DATE '2027-06-01'), 0) AS may_revenue,
    coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-05-01' AND order_date < DATE '2027-06-01'), 0)
      - coalesce(sum(net_revenue) FILTER (WHERE order_date >= DATE '2027-04-01' AND order_date < DATE '2027-05-01'), 0) AS revenue_change
FROM harbormart_orders
GROUP BY channel
ORDER BY revenue_change;
