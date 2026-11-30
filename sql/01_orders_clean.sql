CREATE OR REPLACE VIEW v_orders_clean AS
SELECT
    order_id,
    customer_id,
    order_status,
    order_purchase_timestamp       AS purchased_at,
    order_delivered_customer_date  AS delivered_at,
    order_estimated_delivery_date  AS estimated_delivery_at,

    -- Only count an order as delivered if it has status AND a date
    (order_status = 'delivered'
        AND order_delivered_customer_date IS NOT NULL) AS is_delivered,

    -- Days from purchase to delivery (NULL if not delivered)
    ROUND(date_diff('second', order_purchase_timestamp,
                    order_delivered_customer_date) / 86400.0, 1) AS delivery_days,

    -- Positive = late, negative = early (compared by calendar date)
    CASE WHEN order_delivered_customer_date IS NOT NULL THEN
        date_diff('day', CAST(order_estimated_delivery_date AS DATE),
                         CAST(order_delivered_customer_date AS DATE))
    END AS days_vs_estimate,

    -- Data quality flags (used in Step 4)
    (order_status = 'delivered'
        AND order_delivered_customer_date IS NULL) AS flag_delivered_no_date,
    (order_status <> 'delivered'
        AND order_delivered_customer_date IS NOT NULL) AS flag_date_but_not_delivered
FROM raw_orders;