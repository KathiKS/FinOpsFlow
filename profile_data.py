
import pandas as pd
from pathlib import Path

folder = Path("FinOpsFlow/data/raw")

files = [
    "focusdata.csv",
    "cloud_cost_usage.csv",
    "access_logs.csv",
    "servers.csv"
]

for file in files:
    path = folder / file

    print("\n==============================")
    print("FILE:", file)
    print("==============================")

    df = pd.read_csv(path)

    print("\n1. Total Rows and Columns")
    print("Rows:", df.shape[0])
    print("Columns:", df.shape[1])

    print("\n2. Column Names")
    print(df.columns.tolist())

    print("\n3. Data Types")
    print(df.dtypes)

    print("\n4. Missing Values")
    print(df.isnull().sum())

    print("\n5. Duplicate Rows")
    print(df.duplicated().sum())

    print("\n6. Date Columns")
    for col in df.columns:
        if "date" in col.lower() or "time" in col.lower():
            dates = pd.to_datetime(df[col], errors="coerce").dropna()
            if not dates.empty:
                print(col, "Start:", dates.min(), "End:", dates.max())

    print("\n7. Cost Related Columns")
    for col in df.columns:
        if any(word in col.lower() for word in ["cost", "amount", "charge", "price"]):
            print("\nColumn:", col)
            print(df[col].describe())
