-- Lesson 36 challenge: West / Web slice.
SELECT
    count(*) AS orders,
    sum(net_revenue) AS net_revenue
FROM harbormart_orders
WHERE region = 'West' AND channel = 'Web';
