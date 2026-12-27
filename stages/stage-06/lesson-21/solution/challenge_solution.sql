SET search_path TO lesson21, public;

SELECT
    'Multi-Parcel Orders' AS segment,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS net_revenue,
    ROUND(SUM(total_shipping_cost), 2) AS shipping_cost
FROM v_orders_reconciled
WHERE parcel_count > 1
UNION ALL
SELECT
    'Single-Parcel Orders' AS segment,
    COUNT(*) AS orders,
    ROUND(SUM(net_amount), 2) AS net_revenue,
    ROUND(SUM(total_shipping_cost), 2) AS shipping_cost
FROM v_orders_reconciled
WHERE parcel_count = 1;
