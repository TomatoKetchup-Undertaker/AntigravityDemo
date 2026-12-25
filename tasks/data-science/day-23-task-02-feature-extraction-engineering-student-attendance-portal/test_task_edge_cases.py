import unittest

import pandas as pd

from feature_engineering import engineer_features
class TaskEdgeCaseTests(unittest.TestCase):
    def test_empty_and_wrong_type_inputs_are_rejected(self):
        for value in (pd.DataFrame(), None, [1, 2]):
            with self.subTest(value=value), self.assertRaises(ValueError):
                engineer_features(value)
