from pathlib import Path
import duckdb

OUT = Path("app_data")
OUT.mkdir(exist_ok=True)

con = duckdb.connect("olist.duckdb", read_only=True)

EXPORTS = {
    "order_summary": """
        SELECT order_id, purchased_at, is_delivered, delivery_days,
               days_vs_estimate, customer_state, item_revenue, avg_review_score
        FROM v_order_summary
    """,
    "seller_performance": "SELECT * FROM v_seller_performance",
    "data_quality_checks": "SELECT * FROM v_data_quality_checks",
}

for name, sql in EXPORTS.items():
    path = (OUT / f"{name}.parquet").as_posix()
    con.execute(f"COPY ({sql}) TO '{path}' (FORMAT PARQUET)")
    n = con.execute(f"SELECT COUNT(*) FROM read_parquet('{path}')").fetchone()[0]
    print(f"{name}: {n:,} rows")

con.close()