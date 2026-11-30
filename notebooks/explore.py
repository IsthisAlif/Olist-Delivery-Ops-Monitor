import duckdb
import pandas as pd

pd.set_option("display.width", 200)
pd.set_option("display.max_colwidth", 60)

con = duckdb.connect("olist.duckdb", read_only=True)

def q(sql):
    return con.execute(sql).df()

print(q("SELECT category, check_name, issues_found FROM v_data_quality_checks"))
print(q("SELECT * FROM v_monthly_delivery ORDER BY month"))