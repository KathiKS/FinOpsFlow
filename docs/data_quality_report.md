# FinOpsFlow Week 2 - validation

## Scope
Source: data/processed/focusdata.parquet (converted from existing focusdata.csv).
Output: data/processed/focusdata_normalized.parquet.

Known source-to-normalized checks (10,000 records, 44 fields):
- Row count and unique record IDs preserved.
- All original non-date values retained; date values standardized to datetime64[us].
- BilledCost: 151.43009124; EffectiveCost: 101.36188971; ListCost: 158.70702831.
- Source ListCost has one null, and ServiceCategory has one null (Oracle usage record). Both are preserved in the normalized output. dbt staging labels the missing service category `Unclassified (source null)` for reporting only. Optional fields such as ChargeClass and commitment discounts can be missing.
- Credits, adjustments and legitimate negative/zero cost values are kept, not silently removed.
- The existing custom cloud cost data remains separate and cannot be claimed to be provider-standard FOCUS billing.

## Reproduction
Run from repository root:
1. python src/normalization/focus_normalizer.py
2. python scripts/load_normalized.py
3. Set-Location finopsflow_dbt
4. Copy profiles.example.yml into local_profile/profiles.yml (create local_profile if absent).
5. dbt debug --profiles-dir local_profile
6. dbt build --profiles-dir local_profile --select path:models/finopsflow week2_cost_reconciliation

The profile targets the untracked data/finopsflow.duckdb database. The dbt starter/example models are left untouched and excluded from Week 2 build. Do not commit personal profiles or generated DuckDB artifacts. The reconciliation test compares all three aggregate totals and record counts to staging by currency.

## Limitations
Separate raw AWS CUR and Azure source billing files are unavailable. The provided 10,000 records do not verify the 10-million-row performance target. Document any measured results separately from that target. Genuine source FOCUS conformance is not certified.


## Verified local run - December 31, 2026

- Original CSV vs normalized: 10,000 matching record IDs and matching three cost totals (absolute tolerance 1e-8).
- Existing normalized Parquet equals the reconstructed normalized output; no source data files changed.
- DuckDB normalization load: 10,000 rows, 10,000 unique IDs.
- dbt debug: all connection checks passed.
- dbt build: PASS=20, WARN=0, ERROR=0, SKIP=0; 4 models and 16 data tests. All three aggregate tables independently reconcile to 10,000 records and identical staged totals.
- Daily cost: 30 groups; account/provider cost: 3 groups; service-category/provider cost: 29 groups. Measured dbt model/test execution: 2.77 seconds on existing dataset (not a 10-million-row benchmark).
