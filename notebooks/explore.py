import duckdb
import pandas as pd

pd.set_option("display.width", 200)
pd.set_option("display.max_colwidth", 60)

con = duckdb.connect("olist.duckdb", read_only=True)

def q(sql):
    return con.execute(sql).df()


print(q("""
    SELECT (SELECT SUM(price) FROM raw_order_items) AS raw_revenue,
           (SELECT SUM(revenue) FROM v_seller_performance) AS seller_view_revenue
"""))
print(q("SELECT * FROM v_seller_performance ORDER BY revenue_rank LIMIT 5"))