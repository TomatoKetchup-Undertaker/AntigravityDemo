import unittest

import pandas as pd

from dashboard_data import filter_sales, sales_summary, validate_sales


class DashboardDataTests(unittest.TestCase):
    def setUp(self):
        self.frame = pd.DataFrame({"date": ["2026-01-02", "2026-01-03", "2026-01-04"],
                                   "region": ["North", "South", "North"],
                                   "product": ["Core", "Plus", "Core"],
                                   "units": [2, 3, 1], "revenue": [20, 45, 10]})

    def test_filters_and_summary_match_selected_sales(self):
        selected = filter_sales(self.frame, region="North", product="Core")
        self.assertEqual(sales_summary(selected), {"revenue": 30.0, "units": 3, "orders": 2})

    def test_invalid_columns_and_negative_values_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "Missing required sales columns"):
            validate_sales(pd.DataFrame({"date": ["2026-01-01"]}))
        broken = self.frame.copy()
        broken.loc[0, "revenue"] = -1
        with self.assertRaisesRegex(ValueError, "cannot be negative"):
            validate_sales(broken)


if __name__ == "__main__":
    unittest.main()
