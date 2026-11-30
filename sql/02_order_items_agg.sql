CREATE OR REPLACE VIEW v_order_items_agg AS
SELECT
    order_id,
    COUNT(*)                  AS item_count,
    COUNT(DISTINCT seller_id) AS seller_count,
    SUM(price)                AS item_revenue,
    SUM(freight_value)        AS freight_total
FROM raw_order_items
GROUP BY order_id;