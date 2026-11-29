"""A common FIFO reserve must retain per-stove accounting and reject overselling."""

import asyncio
import importlib.util
import unittest
from pathlib import Path
from types import SimpleNamespace

from test_ledger import Ledger

ROOT = Path(__file__).parents[1] / "custom_components/pellet_tracker"
spec = importlib.util.spec_from_file_location("shared_model", ROOT / "model.py")
model = importlib.util.module_from_spec(spec)
spec.loader.exec_module(model)


def event(kind, quantity, owner, order, price=None):
    return {
        **model.validate(
            {
                "kind": kind,
                "quantity": quantity,
                "unit_price": price,
                "date": "2018-11-01",
            },
            "2018-11-07",
        ),
        "id": str(order),
        "order": order,
        "stove_id": owner,
    }


class SharedAccountingTests(unittest.TestCase):
    def test_common_lots_and_individual_consumption_costs_and_cleaning(self):
        events = [
            event("purchase", 10, "a", 0, "5"),
            event("use", 1, "a", 1),
            event("use", 1, "b", 2),
            event("clean", 0, "b", 3),
        ]
        for owner in ("a", "b"):
            result = model.calculate(events, "2018-11-07", stove_id=owner)
            self.assertEqual(result["stock"], 8)
            season = result["seasons"]["2018/2019"]
            self.assertEqual(season["used"], 1)
            self.assertEqual(season["cost"], 5)
            self.assertEqual(season["purchased"], 10)
            self.assertEqual(season["cleanings"], int(owner == "b"))
            self.assertEqual(result["bags_since_clean"], int(owner == "a"))

    def test_fifo_crosses_lots_and_preserves_unknown_costs(self):
        events = [
            event("purchase", 1, "a", 0, "4"),
            event("purchase", 3, "b", 1, "6"),
            event("use", 2, "b", 2),
            event("use", 1, "a", 3),
        ]
        self.assertEqual(
            model.calculate(events, "2018-11-07", stove_id="b")["seasons"]["2018/2019"][
                "cost"
            ],
            10,
        )
        self.assertEqual(
            model.calculate(events, "2018-11-07", stove_id="a")["seasons"]["2018/2019"][
                "cost"
            ],
            6,
        )
        events.append(event("use", 2, "b", 4))
        with self.assertRaises(ValueError):
            model.calculate(events, "2018-11-07", stove_id="a")


class SharedTransactionTests(unittest.IsolatedAsyncioTestCase):
    async def test_concurrent_last_bag_and_failed_purchase_removal(self):
        a = Ledger(None, SimpleNamespace(entry_id="a", title="A", data={}))
        b = Ledger(None, SimpleNamespace(entry_id="b", title="B", data={}))

        class Pool:
            identity = "a"
            lock = asyncio.Lock()
            journals = {"a": a.journal, "b": b.journal}
            ledgers = {"a": a, "b": b}

            def events(self, identity, candidate):
                return [
                    {
                        **e,
                        "id": owner + e["id"],
                        "stove_id": owner,
                        "order": index * 10000 + e["order"],
                    }
                    for index, (owner, journal) in enumerate(self.journals.items())
                    for e in (candidate if identity == owner else journal)["events"]
                ]

        pool = Pool()
        for ledger in (a, b):
            ledger.reserve = pool
            ledger.lock = pool.lock
        await a.transact(
            "add", {"kind": "purchase", "quantity": 1, "unit_price": 5}, None, "test"
        )
        results = await asyncio.gather(
            a.transact("add", {"kind": "use", "quantity": 1}, None, "test"),
            b.transact("add", {"kind": "use", "quantity": 1}, None, "test"),
            return_exceptions=True,
        )
        self.assertEqual(sum(isinstance(r, ValueError) for r in results), 1)
        self.assertEqual(a.data["stock"], 0)
        self.assertEqual(b.data["stock"], 0)
        with self.assertRaises(ValueError):
            await a.transact("void", {"id": a.journal["events"][0]["id"]}, None, "test")
        self.assertFalse(a.journal["events"][0].get("voided", False))
