from pathlib import Path
import duckdb

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data/processed/focusdata_normalized.parquet"
DATABASE = ROOT / "data/finopsflow.duckdb"

if not DATA.is_file():
    raise FileNotFoundError(DATA)

with duckdb.connect(str(DATABASE)) as con:
    con.execute("BEGIN TRANSACTION")
    try:
        con.execute("CREATE OR REPLACE TABLE focusdata_normalized AS SELECT * FROM read_parquet(?)", [str(DATA)])
        counts = con.execute("SELECT count(*), count(DISTINCT Id) FROM focusdata_normalized").fetchone()
        if counts[0] == 0 or counts[0] != counts[1]:
            raise ValueError(f"Invalid normalized table counts: {counts}")
        totals = con.execute("SELECT sum(BilledCost), sum(EffectiveCost), sum(ListCost) FROM focusdata_normalized").fetchone()
        expected = con.execute("SELECT count(*), sum(BilledCost), sum(EffectiveCost), sum(ListCost) FROM read_parquet(?)", [str(DATA)]).fetchone()
        if counts[0] != expected[0] or any(abs(a-b) > 1e-8 for a,b in zip(totals, expected[1:])):
            raise ValueError("DuckDB table does not match normalized Parquet")
        con.execute("COMMIT")
        print(f"Loaded focusdata_normalized: {counts[0]} records, {counts[1]} unique IDs")
        print(f"Totals (Billed, Effective, List): {totals}")
    except Exception:
        con.execute("ROLLBACK")
        raise
