import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import forecast, hygiene, live, order, sales


class CoreTest(unittest.TestCase):
    def test_forecast_parts_sum(self):
        for x in forecast.forecast():
            self.assertEqual(sum(x["parts"]), x["guests"])

    def test_expired_stock_is_not_used(self):
        lots = [[5, date(2026, 12, 26)], [3, date(2026, 12, 30)]]
        self.assertEqual(order.use(lots, date(2026, 12, 28), 4), 1)
        self.assertEqual(lots[0][0], 5)

    def test_friday_delivery_covers_to_monday(self):
        days = order.coverage(date(2027, 1, 1), date(2027, 1, 10))
        self.assertEqual(days, [date(2027, 1, 2), date(2027, 1, 3), date(2027, 1, 4)])

    def test_no_shortage_after_first_delivery(self):
        _, urgent = order.plan()
        self.assertTrue(all(u["day"] == date(2026, 12, 28) for u in urgent))

    def test_expired_item_flagged(self):
        bad = [r["item"] for r in hygiene.check(date(2026, 12, 27)) if r["state"] == "폐기"]
        self.assertEqual(bad, ["훈제연어"])

    def test_no_cooking_after_close(self):
        self.assertTrue(all(r[-1] == "추가 불필요" for r in live.check("09:30")["rows"]))

    def test_breakeven(self):
        self.assertGreaterEqual(sales.profit(sales.breakeven()), 0)
        self.assertLess(sales.profit(sales.breakeven() - 1), 0)


if __name__ == "__main__":
    unittest.main()
