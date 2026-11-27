
"""Automated tests for the Loja Vetor sales analysis pipeline."""

import unittest
import pandas as pd

from analysis import (
    clean_sales,
    analyze_sales,
    DATA_DIR,
)


class TestSalesAnalysis(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        """Load datasets and prepare reports for testing."""

        cls.raw_sales = pd.read_csv(
            DATA_DIR / "raw_sales.csv",
            dtype={"order_id": "string"}
        )

        cls.sales, cls.removal_reasons = clean_sales(
            cls.raw_sales
        )

        cls.reports = analyze_sales(
            cls.sales,
            pd.read_csv(DATA_DIR / "targets.csv")
        )

    def test_data_cleaning(self):
        """Verify that invalid records are removed."""

        self.assertEqual(len(self.raw_sales), 214)
        self.assertEqual(len(self.sales), 210)
        self.assertEqual(
            sum(self.removal_reasons.values()), 4
        )

    def test_unique_orders(self):
        """Verify that duplicate orders are removed."""

        self.assertEqual(
            self.sales["order_id"].nunique(),
            len(self.sales)
        )

    def test_positive_values(self):
        """Verify that quantities and revenue are positive."""

        self.assertTrue(
            (self.sales["quantity"] > 0).all()
        )

        self.assertTrue(
            (self.sales["revenue"] > 0).all()
        )

    def test_channel_reconciliation(self):
        """Verify revenue consistency across sales channels."""

        self.assertAlmostEqual(
            self.sales["revenue"].sum(),
            self.reports["channels"]["revenue"].sum(),
            places=2
        )

    def test_product_reconciliation(self):
        """Verify gross profit consistency across products."""

        self.assertAlmostEqual(
            self.sales["gross_profit"].sum(),
            self.reports["products"]["gross_profit"].sum(),
            places=2
        )

    def test_target_reconciliation(self):
        """Verify revenue consistency across target categories."""

        self.assertAlmostEqual(
            self.sales["revenue"].sum(),
            self.reports["targets"]["revenue"].sum(),
            places=2
        )

    def test_daily_ml_dataset(self):
        """Verify that the daily dataset contains 30 observations."""

        self.assertEqual(
            len(self.reports["daily_ml"]), 30
        )

    def test_gross_profit_calculation(self):
        """Verify the gross profit formula."""

        sale = self.sales.iloc[0]

        self.assertAlmostEqual(
            sale["gross_profit"],
            sale["revenue"] - sale["total_cost"],
            places=2
        )

    def test_target_status(self):
        """Verify valid revenue target classifications."""

        statuses = set(
            self.reports["targets"]["status"]
        )

        self.assertTrue(
            statuses.issubset({
                "Achieved",
                "Below Target"
            })
        )

    def test_reference_results(self):
        """Verify that internationalization preserves results."""

        self.assertAlmostEqual(
            self.sales["revenue"].sum(),
            50474.80,
            places=2
        )

        self.assertAlmostEqual(
            self.sales["gross_profit"].sum(),
            24150.80,
            places=2
        )

        self.assertEqual(
            self.sales["quantity"].sum(),
            352
        )


if __name__ == "__main__":
    unittest.main()
