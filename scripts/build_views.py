from pathlib import Path
import duckdb

con = duckdb.connect("olist.duckdb")

for f in sorted(Path("sql").glob("*.sql")):
    con.execute(f.read_text())
    print("Ran", f.name)

con.close()