-- Lesson 36: the SQL answers behind the dashboard filters.
-- All / All must equal the control totals.
-- East / All and East / Store are the filtered views a stakeholder can select.
SELECT
    'All' AS region_filter,
    'All' AS channel_filter,
    count(*) AS orders,
    sum(net_revenue) AS net_revenue
FROM harbormart_orders
UNION ALL
SELECT
    'East',
    'All',
    count(*) FILTER (WHERE region = 'East'),
    sum(net_revenue) FILTER (WHERE region = 'East')
FROM harbormart_orders
UNION ALL
SELECT
    'East',
    'Store',
    count(*) FILTER (WHERE region = 'East' AND channel = 'Store'),
    sum(net_revenue) FILTER (WHERE region = 'East' AND channel = 'Store')
FROM harbormart_orders
ORDER BY 1, 2;
