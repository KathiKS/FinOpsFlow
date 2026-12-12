
import duckdb
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"
DB_PATH = BASE_DIR / "data" / "finopsflow.duckdb"

con = duckdb.connect(str(DB_PATH))

datasets = {
    "focusdata": DATA_DIR / "focusdata.parquet",
    "cloud_cost_usage": DATA_DIR / "cloud_cost_usage.parquet"
}

for table_name, file_path in datasets.items():
    if not file_path.exists():
        print(f"Missing file: {file_path}")
        continue

    con.execute(
        f"CREATE OR REPLACE TABLE {table_name} AS SELECT * FROM read_parquet(?)",
        [str(file_path)]
    )

    count = con.execute(
        f"SELECT COUNT(*) FROM {table_name}"
    ).fetchone()[0]

    print(f"{table_name}: {count} records loaded")

print("\n DuckDB setup completed!")

con.close()
