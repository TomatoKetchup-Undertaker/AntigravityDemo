import unittest

from table_scraper import parse_tables
class TaskEdgeCaseTests(unittest.TestCase):
    def test_empty_and_wrong_type_html_are_rejected(self):
        for value in ("", None, 42):
            with self.subTest(value=value), self.assertRaises(ValueError):
                parse_tables(value)
