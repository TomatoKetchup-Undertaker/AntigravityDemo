import unittest

import sqlite3
from generate_test_data import generate_test_data
from join_queries import execute_join
class TaskEdgeCaseTests(unittest.TestCase):
    def test_bad_join_type_and_invalid_scale_are_rejected(self):
        with sqlite3.connect(":memory:") as connection:
            for value in (None, "cross"):
                with self.subTest(value=value), self.assertRaises(ValueError):
                    execute_join(connection, value)
            for value in (0, "100", True):
                with self.subTest(value=value), self.assertRaises(ValueError):
                    generate_test_data(connection, rows=value)
