import duckdb
import pandas as pd

pd.set_option("display.width", 200)

con = duckdb.connect("olist.duckdb", read_only=True)

def q(sql):
    return con.execute(sql).df()

print("--- 1. Review score: late vs on-time ---")
print(q("""
    SELECT CASE WHEN days_vs_estimate > 0 THEN 'Late' ELSE 'On time' END AS delivery,
           COUNT(*) AS orders,
           ROUND(AVG(avg_review_score), 2) AS avg_score
    FROM v_order_summary
    WHERE is_delivered
    GROUP BY 1
"""))

print("--- 2. Top 5 states by % late (100+ delivered orders) ---")
print(q("""
    SELECT customer_state,
           COUNT(*) AS delivered_orders,
           ROUND(100.0 * AVG(CASE WHEN days_vs_estimate > 0 THEN 1 ELSE 0 END), 1) AS pct_late
    FROM v_order_summary
    WHERE is_delivered
    GROUP BY 1
    HAVING COUNT(*) >= 100
    ORDER BY pct_late DESC
    LIMIT 5
"""))

print("--- 3. 10 slowest sellers (50+ delivered orders) ---")
print(q("""
    SELECT seller_id, seller_state, delivered_orders, pct_late, avg_review_score
    FROM v_seller_performance
    WHERE delivered_orders >= 50
    ORDER BY pct_late DESC
    LIMIT 10
"""))