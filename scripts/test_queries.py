import time
import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "finopsflow.duckdb"

con = duckdb.connect(str(DB_PATH))

print("\n1. Total cloud cost")

result = con.execute("""
SELECT SUM(cost)
FROM cloud_cost_usage
""").fetchone()

print("Total Cost:", result[0])
start = time.perf_counter()
print("\n2. Cost by service")

result = con.execute("""
SELECT service, SUM(cost) AS total_cost
FROM cloud_cost_usage
GROUP BY service
ORDER BY total_cost DESC
""").fetchdf()

print(result)
end =time.perf_counter()
print(f"Query executed in {end - start:.4f} seconds")


start = time.perf_counter()
print("\n3. Cost by team")

result = con.execute("""
SELECT team, SUM(cost) AS total_cost
FROM cloud_cost_usage
GROUP BY team
ORDER BY total_cost DESC
""").fetchdf()

print(result)
end =time.perf_counter()
print(f"Query executed in {end - start:.4f} seconds")

print("\n4. FOCUS effective cost")

result = con.execute("""
SELECT SUM(EffectiveCost)
FROM focusdata
""").fetchone()

print("Total Effective Cost:", result[0])

con.close()
