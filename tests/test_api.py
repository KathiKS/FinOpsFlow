import unittest
from pathlib import Path
from unittest.mock import patch

import httpx

from src.api import app


class ReportingTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.client = httpx.AsyncClient(transport=httpx.ASGITransport(app=app),
                                        base_url="http://test")
        self.addAsyncCleanup(self.client.aclose)

    async def fetch(self, path, **params):
        response = await self.client.get("/api/" + path, params=params)
        self.assertEqual(response.status_code, 200, response.text)
        return response.json()

    async def test_week_two_reconciliation(self):
        total = await self.fetch("summary")
        self.assertEqual(total["records"], 10000)
        self.assertEqual(total["currency"], "USD")
        expected = dict(billed_cost=151.43009124, effective_cost=101.36188971,
                        list_cost=158.70702831)
        for key, value in expected.items():
            self.assertAlmostEqual(total[key], value, places=8)
        for group, size in dict(day=30, account=3, service=29, provider=3).items():
            rows = await self.fetch("costs", group_by=group)
            self.assertEqual(len(rows), size)
            self.assertEqual(sum(row["records"] for row in rows), 10000)
            for key in expected:
                # Match SQL SUM, which skips nulls and preserves all-null groups.
                subtotal = sum(row[key] for row in rows if row[key] is not None)
                self.assertAlmostEqual(subtotal, total[key], places=10)
            if group == "service":
                missing = [(r["provider"], r["service"]) for r in rows if r["list_cost"] is None]
                self.assertEqual(missing, [("Oracle", "Others")])

    async def test_provider_and_dates(self):
        rows = await self.fetch("providers")
        self.assertEqual({r["provider"]: r["records"] for r in rows},
                         {"AWS": 9441, "Microsoft": 491, "Oracle": 68})
        day = "2024-09-03"
        scope = dict(provider="Oracle", start=day, end=day)
        total = await self.fetch("summary", **scope)
        self.assertEqual(total["first_day"], day)
        self.assertEqual(total["last_day"], day)
        self.assertEqual(await self.fetch("providers", **scope), [{"provider": "Oracle", **total}])

    async def test_units(self):
        result = await self.fetch("unit-economics", provider="AWS", active_users=10,
                                  api_calls=200, transactions=5)
        billed = (await self.fetch("summary", provider="AWS"))["billed_cost"]
        self.assertAlmostEqual(result["cost_per_active_user"], billed / 10)
        self.assertAlmostEqual(result["cost_per_api_call"], billed / 200)
        self.assertAlmostEqual(result["cost_per_transaction"], billed / 5)
        result = await self.fetch("unit-economics", active_users=0)
        self.assertIsNone(result["cost_per_active_user"])
        self.assertIsNone(result["cost_per_api_call"])

    async def test_errors(self):
        for query in ["summary?start=2024-09-02&end=2024-09-01", "costs?group_by=other",
                      "unit-economics?transactions=-1", "unit-economics?api_calls=2.5"]:
            self.assertEqual((await self.client.get("/api/" + query)).status_code, 422)
        for params in [dict(currency="EUR"), dict(provider="AWS' OR 1=1 --")]:
            self.assertEqual((await self.client.get("/api/summary", params=params)).status_code, 404)
        with patch("src.analytics.cost_analysis.SOURCE", Path("absent.parquet")):
            self.assertEqual((await self.client.get("/api/summary")).status_code, 503)

    async def test_preview(self):
        self.assertIn("FinOpsFlow", (await self.client.get("/")).text)
