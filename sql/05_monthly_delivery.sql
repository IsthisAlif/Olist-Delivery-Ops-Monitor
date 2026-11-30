CREATE OR REPLACE VIEW v_monthly_delivery AS
WITH monthly AS (
    SELECT
        date_trunc('month', purchased_at) AS month,
        COUNT(*)                          AS delivered_orders,
        ROUND(AVG(delivery_days), 2)      AS avg_delivery_days,
        ROUND(100.0 * AVG(CASE WHEN days_vs_estimate > 0 THEN 1 ELSE 0 END), 1) AS pct_late
    FROM v_orders_clean
    WHERE is_delivered
    GROUP BY 1
)
SELECT
    *,
    -- LAG looks at the previous row (previous month) in date order
    ROUND(pct_late - LAG(pct_late) OVER (ORDER BY month), 1) AS pct_late_change_vs_prev_month
FROM monthly;