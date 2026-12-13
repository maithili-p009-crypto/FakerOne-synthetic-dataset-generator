
import pandas as pd
import os


def evaluate_correlations(reference_df, original_df, independent_df, joint_df):

    datasets = {
        "PaySim Reference": reference_df[
            ["amount", "oldbalanceOrg"]
        ],
        "Original Synthetic": original_df[
            ["transaction_amount", "account_balance"]
        ],
        "Independent Matching": independent_df[
            ["transaction_amount", "account_balance"]
        ],
        "Joint Matching": joint_df[
            ["transaction_amount", "account_balance"]
        ]
    }

    results = []

    for name, df in datasets.items():

        correlation = df.corr(method="pearson").iloc[0, 1]

        results.append({
            "Dataset": name,
            "Pearson Correlation": round(correlation, 4)
        })

    results_df = pd.DataFrame(results)

    reference_correlation = results_df.loc[
        results_df["Dataset"] == "PaySim Reference",
        "Pearson Correlation"
    ].iloc[0]

    results_df["Absolute Difference from Reference"] = (
        results_df["Pearson Correlation"] - reference_correlation
    ).abs().round(4)

    os.makedirs("reports", exist_ok=True)

    results_df.to_csv(
        "reports/correlation_comparison.csv",
        index=False
    )

    print("\n===== CORRELATION COMPARISON =====")
    print(results_df.to_string(index=False))

    return results_df


if __name__ == "__main__":

    from src.reference_loader import load_reference_data

    reference_df = load_reference_data()

    original_df = pd.read_csv(
        "data/raw/customer_data.csv"
    )

    independent_df = pd.read_csv(
        "data/processed/customer_data_matched.csv"
    )

    joint_df = pd.read_csv(
        "data/processed/customer_data_joint_matched.csv"
    )

    evaluate_correlations(
        reference_df,
        original_df,
        independent_df,
        joint_df
    )
