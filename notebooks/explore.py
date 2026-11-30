import duckdb

con = duckdb.connect("olist.duckdb", read_only=True)

def q(sql):
    return con.execute(sql).df()

# Check 1: view should have exactly one row per order (99,441)
print(q("SELECT COUNT(*) AS rows, COUNT(DISTINCT order_id) AS unique_orders FROM v_order_summary"))

# Check 2: revenue in the view should equal revenue in the raw table
print(q("""
    SELECT
        (SELECT SUM(price) FROM raw_order_items) AS raw_revenue,
        (SELECT SUM(item_revenue) FROM v_order_summary) AS view_revenue
"""))

# Check 3: how late are deliveries?
print(q("""
    SELECT
        COUNT(*) AS delivered_orders,
        ROUND(AVG(delivery_days), 1) AS avg_delivery_days,
        ROUND(100.0 * AVG(CASE WHEN days_vs_estimate > 0 THEN 1 ELSE 0 END), 1) AS pct_late
    FROM v_order_summary
    WHERE is_delivered
"""))