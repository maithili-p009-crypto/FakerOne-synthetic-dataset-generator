
import unittest
import pandas as pd
from unittest.mock import patch

from src.distribution_matcher import match_numeric_distributions
from src.joint_distribution_matcher import match_joint_distributions


class TestDistributionMatching(unittest.TestCase):

    def setUp(self):
        self.reference_df = pd.DataFrame({
            "amount": [100, 200, 300, 400, 500],
            "oldbalanceOrg": [1000, 2000, 3000, 4000, 5000]
        })

        self.synthetic_df = pd.DataFrame({
            "customer_id": ["C001", "C002", "C003"],
            "transaction_amount": [150, 250, 350],
            "account_balance": [1500, 2500, 3500]
        })

    @patch("pandas.DataFrame.to_csv")
    def test_independent_matching(self, mock_to_csv):

        result = match_numeric_distributions(
            self.reference_df,
            self.synthetic_df
        )

        self.assertEqual(len(result), 3)

        self.assertTrue(
            (result["transaction_amount"] >= 0).all()
        )

        self.assertTrue(
            (result["account_balance"] >= 0).all()
        )

        mock_to_csv.assert_called_once()

    @patch("pandas.DataFrame.to_csv")
    def test_joint_matching(self, mock_to_csv):

        result = match_joint_distributions(
            self.reference_df,
            self.synthetic_df
        )

        self.assertEqual(len(result), 3)

        reference_pairs = set(
            zip(
                self.reference_df["amount"],
                self.reference_df["oldbalanceOrg"]
            )
        )

        matched_pairs = set(
            zip(
                result["transaction_amount"],
                result["account_balance"]
            )
        )

        self.assertTrue(
            matched_pairs.issubset(reference_pairs)
        )

        mock_to_csv.assert_called_once()


if __name__ == "__main__":
    unittest.main()
