"""FinOpsFlow local reporting API."""
from datetime import date
from pathlib import Path
from typing import Annotated

import duckdb
from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.responses import FileResponse

from src.analytics.cost_analysis import Grouping, costs
from src.analytics.unit_economics import unit_costs

app = FastAPI(title="FinOpsFlow", version="0.3.0")


@app.get("/", include_in_schema=False)
def dashboard():
    return FileResponse(Path(__file__).resolve().parents[1] / "Dashboard/index.html")


def filters(start: date | None = None, end: date | None = None,
            provider: Annotated[str | None, Query(min_length=1)] = None,
            currency: Annotated[str, Query(pattern="^[A-Z]{3}$")] = "USD"):
    if start and end and start > end:
        raise HTTPException(422, "Start date must be on or before end date")
    return dict(start=start, end=end, provider=provider, currency=currency)


Scope = Annotated[dict, Depends(filters)]
Count = Annotated[int | None, Query(ge=0, le=9007199254740991)]


def report(scope, group=None):
    try:
        rows = costs(group, **scope)
    except duckdb.Error as exc:
        raise HTTPException(503, "Cannot read normalized billing data") from exc
    if not rows:
        raise HTTPException(404, "No billing records match these filters")
    return rows


@app.get("/api/summary")
def summary(scope: Scope):
    return report(scope)[0]


@app.get("/api/costs")
def breakdown(scope: Scope, group_by: Grouping = "day"):
    return report(scope, group_by)


@app.get("/api/providers")
def providers(scope: Scope):
    return report(scope, "provider")


@app.get("/api/unit-economics")
def economics(scope: Scope, active_users: Count = None, api_calls: Count = None,
              transactions: Count = None):
    """Supply usage totals for the same dates and provider as the selected spend."""
    totals = summary(scope)
    usage = dict(active_users=active_users, api_calls=api_calls, transactions=transactions)
    return {**totals, "usage": usage, **unit_costs(totals["billed_cost"], **usage)}
