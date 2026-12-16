
import duckdb
import os
import sys
from datetime import datetime

DB_PATH = "data/finopsflow.duckdb"

REQUIRED_COLUMNS = {
    "focusdata": [
        "EffectiveCost",
        "BillingAccountId",
        "ServiceCategory",
        "ProviderName",
        "ChargePeriodStart"
    ]
}

def heading(title):
    print("\n" + "=" * 65)
    print(title)
    print("=" * 65)

def quote(name):
    return '"' + name.replace('"', '""') + '"'

def get_tables(conn):
    return conn.execute("""
        SELECT table_name
        FROM information_schema.tables
        WHERE table_schema = 'main'
        ORDER BY table_name
    """).fetchall()

def inspect_schema(conn, table):
    heading(f"SCHEMA: {table}")

    columns = conn.execute(
        f"DESCRIBE SELECT * FROM {quote(table)}"
    ).fetchall()

    for col in columns:
        print(f"{col[0]:30} {col[1]}")

    return columns

def test_row_count(conn, table):
    count = conn.execute(
        f"SELECT COUNT(*) FROM {quote(table)}"
    ).fetchone()[0]

    print(f"Total records: {count:,}")
    return count

def test_nulls(conn, table, columns, row_count):
    heading(f"NULL VALUE ANALYSIS: {table}")

    results = []
    for col in columns:
        name = col[0]
        nulls = conn.execute(
            f"SELECT COUNT(*) FROM {quote(table)} "
            f"WHERE {quote(name)} IS NULL"
        ).fetchone()[0]

        percentage = (nulls / row_count * 100) if row_count else 0

        print(f"{name:30} NULL: {nulls:8,} ({percentage:.2f}%)")
        results.append(nulls == 0)

    return results

def test_duplicates(conn, table, row_count):
    heading(f"DUPLICATE ANALYSIS: {table}")

    distinct_count = conn.execute(
        f"SELECT COUNT(*) FROM (SELECT DISTINCT * FROM {quote(table)})"
    ).fetchone()[0]

    duplicates = row_count - distinct_count

    print(f"Unique records: {distinct_count:,}")
    print(f"Duplicate records: {duplicates:,}")

    return duplicates == 0

def test_numeric_columns(conn, table, columns, row_count):
    heading(f"NUMERIC DATA ANALYSIS: {table}")

    results = []

    for col in columns:
        name, data_type = col[0], col[1].upper()

        if not any(t in data_type for t in
                   ["INT", "DOUBLE", "FLOAT", "DECIMAL", "NUMERIC"]):
            continue

        stats = conn.execute(
            f"""
            SELECT
                MIN({quote(name)}),
                MAX({quote(name)}),
                AVG({quote(name)}),
                COUNT(*) FILTER (WHERE {quote(name)} < 0)
            FROM {quote(table)}
            """
        ).fetchone()

        print(f"\nColumn: {name}")
        print(f"Minimum: {stats[0]}")
        print(f"Maximum: {stats[1]}")
        print(f"Average: {stats[2]}")
        print(f"Negative values: {stats[3]}")

        if name.lower() == "effectivecost":
            results.append(stats[3] == 0)

    return results

def test_dates(conn, table, columns):
    heading(f"DATE VALIDATION: {table}")

    results = []

    for col in columns:
        name = col[0]

        if "date" not in name.lower() and "period" not in name.lower():
            continue

        invalid = conn.execute(
            f"""
            SELECT COUNT(*)
            FROM {quote(table)}
            WHERE {quote(name)} IS NOT NULL
              AND TRY_CAST({quote(name)} AS TIMESTAMP) IS NULL
            """
        ).fetchone()[0]

        print(f"{name}: Invalid dates = {invalid:,}")
        results.append(invalid == 0)

    return results

def test_required_columns(table, columns):
    heading(f"REQUIRED COLUMN VALIDATION: {table}")

    existing = {col[0] for col in columns}
    required = REQUIRED_COLUMNS.get(table, [])

    missing = [col for col in required if col not in existing]

    if missing:
        print("Missing required columns:", missing)
        return False

    print("All required columns are present.")
    return True

def preview_data(conn, table):
    heading(f"DATA PREVIEW: {table}")

    print(conn.execute(
        f"SELECT * FROM {quote(table)} LIMIT 5"
    ).df().to_string(index=False))

def run_tests():
    heading("FINOPSFLOW DATABASE TESTING")

    if not os.path.exists(DB_PATH):
        print(f"ERROR: Database not found: {DB_PATH}")
        sys.exit(1)

    print(f"Database: {DB_PATH}")
    conn = None
    checks = []

    try:
        conn = duckdb.connect(DB_PATH, read_only=True)

        print("Database connection: SUCCESS")
        print("Database version:",
              conn.execute("SELECT version()").fetchone()[0])

        tables = get_tables(conn)

        if not tables:
            print("ERROR: No tables found.")
            sys.exit(1)

        print("\nTables discovered:")
        for table in tables:
            print("-", table[0])

        for (table,) in tables:
            heading(f"TESTING TABLE: {table}")

            columns = inspect_schema(conn, table)
            row_count = test_row_count(conn, table)

            if row_count == 0:
                print("WARNING: Table is empty.")
                checks.append(False)
                continue

            checks.append(test_required_columns(table, columns))
            checks.extend(test_nulls(conn, table, columns, row_count))
            checks.append(test_duplicates(conn, table, row_count))
            checks.extend(test_numeric_columns(
                conn, table, columns, row_count
            ))
            checks.extend(test_dates(conn, table, columns))

            preview_data(conn, table)

        heading("FINAL DATABASE QUALITY REPORT")

        passed = sum(checks)
        total = len(checks)
        score = (passed / total * 100) if total else 0

        print(f"Total checks: {total}")
        print(f"Passed: {passed}")
        print(f"Failed: {total - passed}")
        print(f"Data quality score: {score:.2f}%")

        if score == 100:
            print("\nSTATUS: ALL CHECKS PASSED")
        elif score >= 80:
            print("\nSTATUS: GOOD - SOME ISSUES FOUND")
        else:
            print("\nSTATUS: NEEDS IMPROVEMENT")

    except Exception as e:
        print(f"\nDATABASE TEST ERROR: {e}")
        sys.exit(1)

    finally:
        if conn:
            conn.close()

if __name__ == "__main__":
    run_tests()
