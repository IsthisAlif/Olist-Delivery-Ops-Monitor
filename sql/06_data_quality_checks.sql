CREATE OR REPLACE VIEW v_data_quality_checks AS

SELECT 'Order count: summary view = raw table' AS check_name,
       'Reconciliation' AS category,
       CASE WHEN (SELECT COUNT(*) FROM v_order_summary)
               = (SELECT COUNT(*) FROM raw_orders) THEN 0 ELSE 1 END AS issues_found,
       'The view should not gain or lose orders.' AS note

UNION ALL
SELECT 'Revenue: summary view = raw items',
       'Reconciliation',
       CASE WHEN ABS((SELECT SUM(price) FROM raw_order_items)
                   - (SELECT SUM(item_revenue) FROM v_order_summary)) < 0.01 THEN 0 ELSE 1 END,
       'Catches duplicated rows from bad joins.'

UNION ALL
SELECT 'Duplicate order_id in raw orders',
       'Integrity',
       (SELECT COUNT(*) - COUNT(DISTINCT order_id) FROM raw_orders),
       'Each order should appear exactly once.'

UNION ALL
SELECT 'Status = delivered but no delivery date',
       'Anomaly',
       (SELECT COUNT(*) FROM v_orders_clean WHERE flag_delivered_no_date),
       'Status and timestamps disagree. Excluded from delivery metrics.'

UNION ALL
SELECT 'Has delivery date but status is not delivered',
       'Anomaly',
       (SELECT COUNT(*) FROM v_orders_clean WHERE flag_date_but_not_delivered),
       'Mostly canceled orders that still carry a delivery date.'

UNION ALL
SELECT 'Delivered before purchase (negative days)',
       'Anomaly',
       (SELECT COUNT(*) FROM v_orders_clean WHERE delivery_days < 0),
       'Impossible timeline. Would indicate bad timestamps.'

UNION ALL
SELECT 'Orders with no items',
       'Completeness',
       (SELECT COUNT(*) FROM raw_orders o
        WHERE NOT EXISTS (SELECT 1 FROM raw_order_items i WHERE i.order_id = o.order_id)),
       'These orders have no revenue, so they are invisible in revenue totals.'

UNION ALL
SELECT 'Order items pointing to a missing seller',
       'Integrity',
       (SELECT COUNT(*) FROM raw_order_items i
        LEFT JOIN raw_sellers s ON i.seller_id = s.seller_id
        WHERE s.seller_id IS NULL),
       'Orphan records (foreign key check).'

UNION ALL
SELECT 'Orders with more than one review',
       'Info',
       (SELECT COUNT(*) FROM (
            SELECT order_id FROM raw_order_reviews
            GROUP BY order_id HAVING COUNT(*) > 1)),
       'Handled by averaging scores per order in v_order_reviews_agg.';