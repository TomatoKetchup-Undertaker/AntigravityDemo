import unittest

import pandas as pd

from feature_engineering import compare_r_squared, engineer_features, make_sample_data


class FeatureEngineeringTests(unittest.TestCase):
    def test_helper_features_and_holdout_r_squared_are_returned(self):
        frame = make_sample_data()
        result = engineer_features(frame)
        self.assertIn("area_squared_k", result.columns)
        scores = compare_r_squared(frame)
        self.assertGreater(scores["engineered"], scores["baseline"])

    def test_bad_columns_and_zero_area_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "Missing required columns"):
            engineer_features(pd.DataFrame({"area_sqft": [1]}))
        frame = make_sample_data()
        frame.loc[0, "area_sqft"] = 0
        with self.assertRaisesRegex(ValueError, "greater than zero"):
            engineer_features(frame)


if __name__ == "__main__":
    unittest.main()
