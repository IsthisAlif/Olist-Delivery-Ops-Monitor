CREATE OR REPLACE VIEW v_order_summary AS
SELECT
    o.*,
    c.customer_state,
    c.customer_city,
    i.item_count,
    i.seller_count,
    i.item_revenue,
    i.freight_total,
    r.avg_review_score
FROM v_orders_clean o
LEFT JOIN raw_customers        c ON o.customer_id = c.customer_id
LEFT JOIN v_order_items_agg    i ON o.order_id    = i.order_id
LEFT JOIN v_order_reviews_agg  r ON o.order_id    = r.order_id;