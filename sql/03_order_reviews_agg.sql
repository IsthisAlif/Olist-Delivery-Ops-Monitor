CREATE OR REPLACE VIEW v_order_reviews_agg AS
SELECT
    order_id,
    AVG(review_score) AS avg_review_score
FROM raw_order_reviews
GROUP BY order_id;