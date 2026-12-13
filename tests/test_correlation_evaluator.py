
import unittest
import pandas as pd
from unittest.mock import patch

from src.correlation_evaluator import evaluate_correlations


class TestCorrelationEvaluator(unittest.TestCase):

    def setUp(self):
        self.reference_df = pd.DataFrame({
            "amount": [10, 20, 30, 40, 50],
            "oldbalanceOrg": [100, 200, 300, 400, 500]
        })

        self.original_df = pd.DataFrame({
            "transaction_amount": [10, 20, 30, 40, 50],
            "account_balance": [50, 40, 30, 20, 10]
        })

        self.independent_df = pd.DataFrame({
            "transaction_amount": [10, 20, 30, 40, 50],
            "account_balance": [20, 40, 60, 80, 100]
        })

        self.joint_df = pd.DataFrame({
            "transaction_amount": [10, 20, 30, 40, 50],
            "account_balance": [100, 200, 300, 400, 500]
        })

    @patch("pandas.DataFrame.to_csv")
    def test_correlation_output(self, mock_to_csv):

        result = evaluate_correlations(
            self.reference_df,
            self.original_df,
            self.independent_df,
            self.joint_df
        )

        self.assertEqual(len(result), 4)
        self.assertIn("Pearson Correlation", result.columns)
        self.assertIn(
            "Absolute Difference from Reference",
            result.columns
        )

        mock_to_csv.assert_called_once()

    @patch("pandas.DataFrame.to_csv")
    def test_joint_matching_preserves_correlation(self, mock_to_csv):

        result = evaluate_correlations(
            self.reference_df,
            self.original_df,
            self.independent_df,
            self.joint_df
        )

        joint_difference = result.loc[
            result["Dataset"] == "Joint Matching",
            "Absolute Difference from Reference"
        ].iloc[0]

        self.assertAlmostEqual(joint_difference, 0.0, places=4)

        mock_to_csv.assert_called_once()


if __name__ == "__main__":
    unittest.main()
