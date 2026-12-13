
import unittest
import pandas as pd
from unittest.mock import patch

from src.distribution_evaluator import evaluate_distributions


class TestDistributionEvaluator(unittest.TestCase):

    def setUp(self):
        self.reference_df = pd.DataFrame({
            "amount": [100, 200, 300, 400, 500],
            "oldbalanceOrg": [1000, 2000, 3000, 4000, 5000]
        })

        self.original_df = pd.DataFrame({
            "transaction_amount": [1000, 2000, 3000, 4000, 5000],
            "account_balance": [10000, 20000, 30000, 40000, 50000]
        })

        self.matched_df = pd.DataFrame({
            "transaction_amount": [100, 200, 300, 400, 500],
            "account_balance": [1000, 2000, 3000, 4000, 5000]
        })

    @patch("pandas.DataFrame.to_csv")
    def test_evaluation_output(self, mock_to_csv):

        result = evaluate_distributions(
            self.reference_df,
            self.original_df,
            self.matched_df
        )

        self.assertEqual(len(result), 2)
        self.assertIn("Original_KS", result.columns)
        self.assertIn("Matched_KS", result.columns)
        self.assertIn("Improvement", result.columns)

        mock_to_csv.assert_called_once()

    @patch("pandas.DataFrame.to_csv")
    def test_matched_data_has_lower_ks(self, mock_to_csv):

        result = evaluate_distributions(
            self.reference_df,
            self.original_df,
            self.matched_df
        )

        self.assertTrue(
            (result["Matched_KS"] < result["Original_KS"]).all()
        )

        mock_to_csv.assert_called_once()


if __name__ == "__main__":
    unittest.main()
