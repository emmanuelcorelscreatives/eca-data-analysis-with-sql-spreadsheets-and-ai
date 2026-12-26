WITH o AS (SELECT * FROM read_csv_auto('../challenge/flash_sale_orders.csv', header=true)),
     s AS (SELECT * FROM read_csv_auto('../challenge/flash_sku_master.csv', header=true))
SELECT
    COUNT(*) AS orders,
    ROUND(SUM(o.net_amount), 2) AS total_rev,
    ROUND(SUM(o.units * COALESCE(s.unit_cost, 0)), 2) AS total_cogs,
    ROUND(SUM(o.net_amount - o.units * COALESCE(s.unit_cost, 0)), 2) AS total_gm,
    COUNT(*) FILTER (WHERE s.sku_id IS NULL) AS unmapped_rows
FROM o LEFT JOIN s ON o.sku_id = s.sku_id;
