
import pandas as pd
from scipy.stats import ks_2samp
import os


def evaluate_distributions(reference_df, original_df, matched_df):

    column_mapping = {
        "amount": "transaction_amount",
        "oldbalanceOrg": "account_balance"
    }

    results = []

    for reference_col, synthetic_col in column_mapping.items():

        reference_values = reference_df[reference_col].dropna()
        original_values = original_df[synthetic_col].dropna()
        matched_values = matched_df[synthetic_col].dropna()

        original_stat, original_p = ks_2samp(
            reference_values,
            original_values
        )

        matched_stat, matched_p = ks_2samp(
            reference_values,
            matched_values
        )

        results.append({
            "Reference_Column": reference_col,
            "Original_KS": round(original_stat, 4),
            "Matched_KS": round(matched_stat, 4),
            "Original_P_Value": original_p,
            "Matched_P_Value": matched_p,
            "Improvement": round(original_stat - matched_stat, 4)
        })

    results_df = pd.DataFrame(results)

    os.makedirs("reports", exist_ok=True)

    results_df.to_csv(
        "reports/distribution_evaluation.csv",
        index=False
    )

    return results_df


if __name__ == "__main__":

    from src.reference_loader import load_reference_data

    reference_df = load_reference_data()

    original_df = pd.read_csv(
        "data/raw/customer_data.csv"
    )

    matched_df = pd.read_csv(
        "data/processed/customer_data_matched.csv"
    )

    results = evaluate_distributions(
        reference_df,
        original_df,
        matched_df
    )

    print("\n===== DISTRIBUTION EVALUATION =====")
    print(results.to_string(index=False))

    print("\nEvaluation completed!")
