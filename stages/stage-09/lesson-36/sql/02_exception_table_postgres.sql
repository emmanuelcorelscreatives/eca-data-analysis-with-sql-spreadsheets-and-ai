-- Lesson 36: exception table. A review-ready publish has zero exceptions.
-- Each branch names one failure a reviewer would reject.
SELECT order_id, 'duplicate key' AS exception_reason
FROM harbormart_orders
GROUP BY order_id
HAVING count(*) > 1
UNION ALL
SELECT order_id, 'missing net revenue'
FROM harbormart_orders
WHERE net_revenue IS NULL
UNION ALL
SELECT order_id, 'negative net revenue'
FROM harbormart_orders
WHERE net_revenue < 0
UNION ALL
SELECT order_id, 'date outside 2027-01-01 through 2027-05-31'
FROM harbormart_orders
WHERE order_date < DATE '2027-01-01' OR order_date > DATE '2027-05-31'
UNION ALL
SELECT order_id, 'blank region or channel'
FROM harbormart_orders
WHERE btrim(region) = '' OR btrim(channel) = ''
ORDER BY 1, 2;
