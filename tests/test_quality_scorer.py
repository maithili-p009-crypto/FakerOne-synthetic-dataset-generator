
import unittest
import pandas as pd

from src.quality_scorer import calculate_quality_score


class TestQualityScorer(unittest.TestCase):

    def setUp(self):
        self.df = pd.DataFrame({
            "customer_id": ["C001", "C002", "C003"],
            "age": [25, 30, 40],
            "transaction_amount": [1000, 2000, 3000],
            "account_balance": [5000, 6000, 7000]
        })

    def test_perfect_quality_score(self):
        scores = calculate_quality_score(
            self.df,
            [0.0, 0.0]
        )

        self.assertEqual(scores["Completeness"], 100.0)
        self.assertEqual(scores["Uniqueness"], 100.0)
        self.assertEqual(scores["Validity"], 100.0)
        self.assertEqual(
            scores["Distribution Similarity"], 100.0
        )
        self.assertEqual(scores["Overall Score"], 100.0)

    def test_distribution_similarity(self):
        scores = calculate_quality_score(
            self.df,
            [0.2, 0.4]
        )

        self.assertEqual(
            scores["Distribution Similarity"], 70.0
        )


if __name__ == "__main__":
    unittest.main()
