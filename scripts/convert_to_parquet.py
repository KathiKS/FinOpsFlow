
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

files = [
    "focusdata.csv",
    "cloud_cost_usage.csv",
    "servers.csv",
    "access_logs.csv"
]

for filename in files:
    input_path = RAW_DIR / filename

    if not input_path.exists():
        print(f"File not found: {filename}")
        continue

    df = pd.read_csv(input_path)

    output_path = OUTPUT_DIR / filename.replace(".csv", ".parquet")

    df.to_parquet(output_path, engine="pyarrow", compression="snappy", index=True)

    check = pd.read_parquet(output_path)

    print(f"\nConverted: {filename}")
    print("Original rows:", len(df))
    print("Parquet rows:", len(check))
    print("Columns preserved:", list(df.columns) == list(check.columns))
    print("Output:", output_path)
  
