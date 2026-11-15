WITH returns_by_item AS (
    SELECT order_item_id, SUM(refund_amount) AS refund_amount
    FROM returns
    GROUP BY order_item_id
)
SELECT 'raw_event_join' AS method, COUNT(*) AS joined_rows,
       COUNT(DISTINCT items.order_item_id) AS distinct_items,
       SUM(items.line_revenue) AS apparent_gross,
       SUM(COALESCE(events.refund_amount, 0)) AS refund_amount,
       SUM(items.line_revenue - COALESCE(events.refund_amount, 0)) AS net_after_recorded_events
FROM order_items AS items
LEFT JOIN returns AS events ON events.order_item_id = items.order_item_id
UNION ALL
SELECT 'preaggregated_join', COUNT(*), COUNT(DISTINCT items.order_item_id),
       SUM(items.line_revenue), SUM(COALESCE(refunds.refund_amount, 0)),
       SUM(items.line_revenue - COALESCE(refunds.refund_amount, 0))
FROM order_items AS items
LEFT JOIN returns_by_item AS refunds ON refunds.order_item_id = items.order_item_id
ORDER BY method;
