from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "data/processed/focusdata.parquet"
OUTPUT = ROOT / "data/processed/focusdata_normalized.parquet"
DATE_COLUMNS = ["BillingPeriodStart", "BillingPeriodEnd", "ChargePeriodStart", "ChargePeriodEnd"]
COST_COLUMNS = ["BilledCost", "EffectiveCost", "ListCost"]
REQUIRED = ["Id", "BillingAccountId", "BillingCurrency", "ProviderName", "ServiceCategory", "ChargeCategory", *DATE_COLUMNS, "BilledCost", "EffectiveCost"]


def normalize(source):
    required = set(REQUIRED + COST_COLUMNS)
    missing = sorted(required - set(source.columns))
    if missing:
        raise ValueError(f"Required columns missing: {missing}")

    normalized = source.copy()
    for column in DATE_COLUMNS:
        normalized[column] = pd.to_datetime(normalized[column], errors="raise").astype("datetime64[us]")
    for column in COST_COLUMNS:
        normalized[column] = pd.to_numeric(normalized[column], errors="raise")
    nonnullable = [column for column in REQUIRED if column != "ServiceCategory"]
    invalid_nulls = normalized[nonnullable].isna().sum()
    if (invalid_nulls > 0).any():
        raise ValueError(f"Unexpected nulls: {invalid_nulls[invalid_nulls > 0].to_dict()}")
    print(f"Source ServiceCategory nulls (preserved): {normalized['ServiceCategory'].isna().sum()}")
    if not normalized["Id"].is_unique:
        raise ValueError("Duplicate record IDs")
    for start, end in [(DATE_COLUMNS[0], DATE_COLUMNS[1]), (DATE_COLUMNS[2], DATE_COLUMNS[3])]:
        if (normalized[start] > normalized[end]).any():
            raise ValueError(f"Invalid date range: {start}, {end}")

    # All source values other than the standardized date representation must survive.
    pd.testing.assert_frame_equal(
        source.drop(columns=DATE_COLUMNS), normalized.drop(columns=DATE_COLUMNS),
        check_dtype=False, check_exact=True
    )
    for column in DATE_COLUMNS:
        pd.testing.assert_series_equal(
            pd.to_datetime(source[column], errors="raise").astype("datetime64[us]"),
            normalized[column]
        )
    return normalized


def main():
    source = pd.read_parquet(SOURCE)
    normalized = normalize(source)
    if OUTPUT.exists():
        existing = pd.read_parquet(OUTPUT)
        pd.testing.assert_frame_equal(existing, normalized, check_dtype=False, check_exact=True)
        print("Existing normalized Parquet matches reconstructed output; preserved unchanged.")
    else:
        temporary = OUTPUT.with_suffix(".tmp.parquet")
        normalized.to_parquet(temporary, index=False)
        pd.testing.assert_frame_equal(normalized, pd.read_parquet(temporary), check_exact=True)
        temporary.replace(OUTPUT)
    print(f"Rows: {len(normalized)} | Columns: {len(normalized.columns)} | Unique IDs: {normalized['Id'].nunique()}")
    for column in COST_COLUMNS:
        print(f"{column}: total={normalized[column].sum():.8f}, nulls={normalized[column].isna().sum()}")
    print("Source values, dates, row counts, IDs and cost totals validated.")


if __name__ == "__main__":
    main()
