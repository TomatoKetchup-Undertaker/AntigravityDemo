import unittest

from environment_demo import run_demo


class EnvironmentDemoTests(unittest.TestCase):
    def test_required_libraries_load_and_regression_returns_results(self):
        result = run_demo()
        self.assertEqual(set(result["versions"]), {"pandas", "numpy", "scipy", "scikit-learn"})
        self.assertGreater(result["predicted_score_after_7_hours"], 0)
        self.assertGreater(result["pearson_correlation"], 0.9)


if __name__ == "__main__":
    unittest.main()
