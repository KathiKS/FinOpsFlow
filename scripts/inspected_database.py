import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "finopsflow.duckdb"

con = duckdb.connect(str(DB_PATH))

print("\nFOCUSDATA TABLE STRUCTURE")
print(con.execute("DESCRIBE focusdata").fetchdf())

print("\nSAMPLE RECORDS")
print(con.execute("SELECT * FROM focusdata LIMIT 5").fetchdf().to_string())

print("\nCLOUD COST TABLE STRUCTURE")
print(con.execute("DESCRIBE cloud_cost_usage").fetchdf())

print("\nDATE AND COST SUMMARY")
print(con.execute("""
SELECT
    MIN(ChargePeriodStart) AS first_period,
    MAX(ChargePeriodStart) AS last_period,
    SUM(EffectiveCost) AS total_effective_cost
FROM focusdata
""").fetchdf())

con.close()
