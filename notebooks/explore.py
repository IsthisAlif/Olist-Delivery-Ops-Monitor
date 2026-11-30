import duckdb
con = duckdb.connect("olist.duckdb", read_only=True)

def q(sql):
    return con.execute(sql).df()

# 1. What columns does the orders table have, and what types?
print(q("DESCRIBE raw_orders"))

# 2. Peek at the data
print(q("SELECT * FROM raw_orders LIMIT 5"))

# 3. How many orders in each status?
print(q("""
    SELECT order_status, COUNT(*) AS orders
    FROM raw_orders
    GROUP BY order_status
    ORDER BY orders DESC
"""))

# 4. Date range of the data
print(q("""
    SELECT MIN(order_purchase_timestamp) AS first_order,
           MAX(order_purchase_timestamp) AS last_order
    FROM raw_orders
"""))