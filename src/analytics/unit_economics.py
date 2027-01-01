
from decimal import Decimal


def unit_costs(billed: Decimal, *, active_users: int | None, api_calls: int | None,
               transactions: int | None):
    """A missing or zero denominator has no defined unit cost."""
    return {
        "cost_per_active_user": billed / active_users if active_users else None,
        "cost_per_api_call": billed / api_calls if api_calls else None,
        "cost_per_transaction": billed / transactions if transactions else None,
    }
