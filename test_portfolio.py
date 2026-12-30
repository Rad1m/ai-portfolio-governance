import unittest
from dataclasses import replace
from decimal import Decimal
from tempfile import TemporaryDirectory
from pathlib import Path

from portfolio import DEFAULT_DATA, compare, read_proposals


class PortfolioTests(unittest.TestCase):
    def setUp(self):
        self.items = read_proposals()

    def test_example(self):
        self.assertEqual(compare(self.items), [
            ("A+B", 8, 70000, 40000), ("C", 6, 60000, 29250),
            ("A", 5, 50000, 25000), ("B", 3, 20000, 15000), ("None", 0, 0, 0)
        ])

    def test_capacity_changes_choice(self):
        self.assertEqual(compare(self.items, weeks=9)[0], ("B+C", 9, 80000, 44250))
        self.assertEqual(compare(self.items, budget=0), [("None", 0, 0, 0)])

    def test_lower_adoption_changes_choice(self):
        self.items[0] = replace(self.items[0], adoption=Decimal("0.60"))
        self.assertEqual(compare(self.items)[0][0], "C")

    def test_routing_precedes_economics(self):
        self.assertEqual([p.route for p in self.items[3:]], ["Reuse", "Find owner"])
        self.assertEqual(compare(self.items[3:]), [("None", 0, 0, 0)])

    def test_invalid_fraction(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "test.csv"
            path.write_text(DEFAULT_DATA.read_text().replace("0.75", "75"))
            with self.assertRaisesRegex(ValueError, "adoption"):
                read_proposals(path)


if __name__ == "__main__":
    unittest.main()
