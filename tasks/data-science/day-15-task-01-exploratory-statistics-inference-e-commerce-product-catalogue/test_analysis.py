import tempfile
import unittest
from pathlib import Path

import pandas as pd

from analysis import analyze, save_plots, validate_data


class ExploratoryStatisticsTests(unittest.TestCase):
    def setUp(self):
        self.frame = pd.DataFrame({"x": [1, 2, 3, 1, 2, 3], "metric": [1, 2, 3, 4, 5, 7], "group": ["A"] * 3 + ["B"] * 3})

    def test_anova_and_scatter_statistics_are_returned(self):
        result = analyze(self.frame)
        self.assertEqual(result["groups"], 2)
        self.assertGreaterEqual(result["anova_f_statistic"], 0)
        self.assertGreaterEqual(result["anova_p_value"], 0)

    def test_scatter_and_boxplot_files_are_created(self):
        with tempfile.TemporaryDirectory() as temp:
            paths = save_plots(self.frame, Path(temp))
            self.assertEqual(len(paths), 2)
            self.assertTrue(all(Path(path).is_file() for path in paths))

    def test_invalid_columns_and_single_group_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "Missing required columns"):
            validate_data(pd.DataFrame({"metric": [1]}))
        with self.assertRaisesRegex(ValueError, "at least two groups"):
            analyze(pd.DataFrame({"x": [1, 2], "metric": [2, 3], "group": ["A", "A"]}))


if __name__ == "__main__":
    unittest.main()
