CREATE OR REPLACE VIEW v_seller_performance AS
WITH seller_orders AS (
    -- One row per seller per order, so multi-item orders aren't double counted
    SELECT seller_id, order_id, SUM(price) AS seller_revenue
    FROM raw_order_items
    GROUP BY seller_id, order_id
),
seller_stats AS (
    SELECT
        so.seller_id,
        COUNT(*)                                  AS orders,
        SUM(so.seller_revenue)                    AS revenue,
        SUM(CASE WHEN o.is_delivered THEN 1 ELSE 0 END)                           AS delivered_orders,
        SUM(CASE WHEN o.is_delivered AND o.days_vs_estimate > 0 THEN 1 ELSE 0 END) AS late_orders,
        AVG(r.avg_review_score)                   AS avg_review_score
    FROM seller_orders so
    JOIN v_orders_clean o            ON so.order_id = o.order_id
    LEFT JOIN v_order_reviews_agg r  ON so.order_id = r.order_id
    GROUP BY so.seller_id
)
SELECT
    st.seller_id,
    sl.seller_state,
    st.orders,
    ROUND(st.revenue, 2)                                              AS revenue,
    st.delivered_orders,
    st.late_orders,
    ROUND(100.0 * st.late_orders / NULLIF(st.delivered_orders, 0), 1) AS pct_late,
    ROUND(st.avg_review_score, 2)                                     AS avg_review_score,
    RANK() OVER (ORDER BY st.revenue DESC)                            AS revenue_rank,
    RANK() OVER (PARTITION BY sl.seller_state ORDER BY st.revenue DESC) AS rank_in_state
FROM seller_stats st
LEFT JOIN raw_sellers sl ON st.seller_id = sl.seller_id;