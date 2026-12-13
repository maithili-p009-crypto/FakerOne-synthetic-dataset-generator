
import pandas as pd
import numpy as np
import os


def calculate_quality_score(df, distribution_ks):

    total_cells = df.shape[0] * df.shape[1]

    # 1. Completeness
    missing_cells = df.isnull().sum().sum()

    completeness = (
        1 - missing_cells / total_cells
    ) * 100 if total_cells else 0

    # 2. Uniqueness: customer ID uniqueness
    duplicate_ids = df["customer_id"].duplicated().sum()

    uniqueness = (
        1 - duplicate_ids / len(df)
    ) * 100 if len(df) else 0

    # 3. Validity
    invalid_records = (
        (df["age"] < 18) |
        (df["age"] > 65) |
        (df["transaction_amount"] < 0) |
        (df["account_balance"] < 0)
    ).sum()

    validity = (
        1 - invalid_records / len(df)
    ) * 100 if len(df) else 0

    # 4. Distribution similarity
    distribution_similarity = (
        1 - np.mean(distribution_ks)
    ) * 100 if len(distribution_ks) else 0

    # Weighted overall score
    overall_score = (
        completeness * 0.25 +
        uniqueness * 0.25 +
        validity * 0.25 +
        distribution_similarity * 0.25
    )

    return {
        "Completeness": round(completeness, 2),
        "Uniqueness": round(uniqueness, 2),
        "Validity": round(validity, 2),
        "Distribution Similarity": round(
            distribution_similarity, 2
        ),
        "Overall Score": round(overall_score, 2)
    }


def generate_scorecard():

    original_df = pd.read_csv(
        "data/raw/customer_data.csv"
    )

    matched_df = pd.read_csv(
        "data/processed/customer_data_matched.csv"
    )

    evaluation_df = pd.read_csv(
        "reports/distribution_evaluation.csv"
    )

    original_ks = evaluation_df["Original_KS"].tolist()
    matched_ks = evaluation_df["Matched_KS"].tolist()

    original_score = calculate_quality_score(
        original_df, original_ks
    )

    matched_score = calculate_quality_score(
        matched_df, matched_ks
    )

    scorecard = pd.DataFrame([
        {"Dataset": "Original Synthetic Data", **original_score},
        {"Dataset": "Distribution Matched Data", **matched_score}
    ])

    os.makedirs("reports", exist_ok=True)

    scorecard.to_csv(
        "reports/quality_scorecard.csv",
        index=False
    )

    print("\n===== DATA QUALITY SCORECARD =====")
    print(scorecard.to_string(index=False))

    print("\nScorecard generated successfully!")

    return scorecard


if __name__ == "__main__":
    generate_scorecard()
