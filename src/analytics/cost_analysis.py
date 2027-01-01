"""Read the Week 2 normalized file without modifying the dbt database."""
from datetime import date
from pathlib import Path
from typing import Literal

import duckdb

SOURCE = Path(__file__).resolve().parents[2] / "data/processed/focusdata_normalized.parquet"
Grouping = Literal["day", "provider", "service", "account"]
DIMENSIONS = {
    "day": "CAST(ChargePeriodStart AS DATE)",
    "provider": "ProviderName",
    "service": "COALESCE(ServiceCategory, 'Unclassified (source null)')",
    "account": "BillingAccountId",
}


def costs(group: Grouping | None = None, *, start: date | None = None,
          end: date | None = None, provider: str | None = None, currency: str = "USD"):
    filters = ["BillingCurrency = ?"]
    params = [str(SOURCE), currency]
    for clause, value in [
        ("CAST(ChargePeriodStart AS DATE) >= ?", start),
        ("CAST(ChargePeriodStart AS DATE) <= ?", end),
        ("ProviderName = ?", provider),
    ]:
        if value is not None:
            filters.append(clause)
            params.append(value)

    # Only fixed SQL expressions from DIMENSIONS can enter the projection.
    dimension = f'{DIMENSIONS[group]} AS "{group}",' if group else ""
    if group in ("service", "account"):
        dimension += " ProviderName AS provider,"
    order = "1" if group == "day" else "billed_cost DESC, 1"
    sql = f"""
        SELECT {dimension}
            min(CAST(ChargePeriodStart AS DATE)) AS first_day,
            max(CAST(ChargePeriodStart AS DATE)) AS last_day,
            min(BillingCurrency) AS currency,
            count(*) AS records,
            sum(BilledCost::DECIMAL(38,12)) AS billed_cost,
            sum(EffectiveCost::DECIMAL(38,12)) AS effective_cost,
            sum(ListCost::DECIMAL(38,12)) AS list_cost
        FROM read_parquet(?)
        WHERE {' AND '.join(filters)}
        GROUP BY ALL
        HAVING count(*) > 0
        ORDER BY {order}
    """
    with duckdb.connect() as db:
        result = db.execute(sql, params)
        names = [column[0] for column in result.description]
        return [dict(zip(names, row)) for row in result.fetchall()]
