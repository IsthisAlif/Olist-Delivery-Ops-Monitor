from pathlib import Path
import duckdb

DATA_DIR = Path("data")
DB_PATH = "olist.duckdb"

# table name -> CSV file name
TABLES = {
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "order_payments": "olist_order_payments_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "products": "olist_products_dataset.csv",
    "category_translation": "product_category_name_translation.csv",
    "geolocation": "olist_geolocation_dataset.csv",
}

con = duckdb.connect(DB_PATH)

for table, filename in TABLES.items():
    path = DATA_DIR / filename
    con.execute(f"""
        CREATE OR REPLACE TABLE raw_{table} AS
        SELECT * FROM read_csv_auto('{path.as_posix()}', header=true)
    """)
    n = con.execute(f"SELECT COUNT(*) FROM raw_{table}").fetchone()[0]
    print(f"raw_{table}: {n:,} rows")

con.close()