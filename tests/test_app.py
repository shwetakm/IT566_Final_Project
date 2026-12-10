import json
import unittest
from pathlib import Path

FILE = (Path(__file__).resolve().parent.parent
        / "src/expense_tracker/data/json_reports/January_2026.json")


class TestExpenseFile(unittest.TestCase):

    def test_first_entry(self):
        with open(FILE, encoding="utf-8") as file:
            expenses = json.load(file)

        self.assertEqual(expenses[0]["category"], "Food")
        self.assertEqual(expenses[0]["amount"], 45.50)
        self.assertEqual(expenses[0]["date"], "2026-01-05")


if __name__ == "__main__":
    unittest.main()