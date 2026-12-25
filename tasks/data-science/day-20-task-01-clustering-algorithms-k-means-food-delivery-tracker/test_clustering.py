import unittest

import pandas as pd

from clustering import make_sample_data, segment_customers, validate_customers


class CustomerClusteringTests(unittest.TestCase):
    def test_silhouette_scores_choose_a_valid_customer_segmentation(self):
        clustered, scores, best = segment_customers(make_sample_data())
        self.assertGreaterEqual(best, 2)
        self.assertIn("cluster", clustered.columns)
        self.assertTrue(all(item["silhouette"] <= 1 for item in scores))

    def test_invalid_inputs_are_reported(self):
        with self.assertRaisesRegex(ValueError, "Missing required customer features"):
            validate_customers(pd.DataFrame({"orders": [1]}), 4)
        with self.assertRaisesRegex(ValueError, "Maximum clusters"):
            validate_customers(make_sample_data(), 1)


if __name__ == "__main__":
    unittest.main()
