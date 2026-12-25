import unittest

import pandas as pd

from imputation import impute_missing_values
class TaskEdgeCaseTests(unittest.TestCase):
    def test_empty_and_wrong_type_inputs_are_rejected(self):
        for value in (pd.DataFrame(), None, [1, 2]):
            with self.subTest(value=value), self.assertRaises(ValueError):
                impute_missing_values(value)
