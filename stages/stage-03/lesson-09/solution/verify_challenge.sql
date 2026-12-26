SELECT
    COALESCE(warehouse, 'GRAND TOTAL') AS warehouse,
    COUNT(*) AS shipments,
    ROUND(SUM(revenue), 2) AS revenue,
    ROUND(SUM(fulfillment_cost), 2) AS cost,
    ROUND(SUM(revenue - fulfillment_cost), 2) AS net_contribution,
    ROUND(100.0 * SUM(revenue - fulfillment_cost) / SUM(revenue), 1) AS margin_pct
FROM read_csv_auto('../challenge/fulfillment_orders.csv')
GROUP BY ROLLUP(warehouse)
ORDER BY warehouse IS NULL, warehouse;

PIVOT read_csv_auto('../challenge/fulfillment_orders.csv')
ON tier
USING ROUND(SUM(revenue), 2)
GROUP BY warehouse
ORDER BY warehouse;
