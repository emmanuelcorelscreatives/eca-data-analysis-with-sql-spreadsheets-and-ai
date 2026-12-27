-- Project 2 Starter Template: Segment Profitability & Executive Validation
SET search_path TO lesson24, public;

-- TODO 1: Build a CTE joining orders, products (1-to-1 on sku_id), and order_customers (1-to-1 on order_id)
-- TODO 2: Aggregate by oc.segment (B2B vs Consumer): orders, distinct_customers, net_rev, gross_margin, margin_pct
-- TODO 3: Add a window column SUM(gross_margin) OVER () to verify total margin reconciles to $25,136.24
SELECT 'Complete the CTEs above and compare against solution/project2_solution.sql' AS status;
