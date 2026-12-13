
import pandas as pd
import numpy as np
import os


def match_joint_distributions(reference_df, synthetic_df):

    synthetic_df = synthetic_df.copy()

    # Select paired numerical features from PaySim
    reference_pairs = reference_df[
        ["amount", "oldbalanceOrg"]
    ].dropna().reset_index(drop=True)

    # Random generator for reproducibility
    rng = np.random.default_rng(42)

    # Sample complete rows, preserving feature relationships
    sampled_indices = rng.choice(
        len(reference_pairs),
        size=len(synthetic_df),
        replace=True
    )

    sampled_pairs = reference_pairs.iloc[
        sampled_indices
    ].reset_index(drop=True)

    # Map reference features to synthetic features
    synthetic_df["transaction_amount"] = (
        sampled_pairs["amount"].to_numpy()
    )

    synthetic_df["account_balance"] = (
        sampled_pairs["oldbalanceOrg"].to_numpy()
    )

    # Save joint-matched dataset
    os.makedirs("data/processed", exist_ok=True)

    output_path = (
        "data/processed/customer_data_joint_matched.csv"
    )

    synthetic_df.to_csv(
        output_path,
        index=False
    )

    print("\nJoint distribution matching completed!")
    print("Matched dataset shape:", synthetic_df.shape)
    print("Saved at:", output_path)

    return synthetic_df


if __name__ == "__main__":

    from src.reference_loader import load_reference_data

    reference_df = load_reference_data()

    synthetic_df = pd.read_csv(
        "data/raw/customer_data.csv"
    )

    matched_df = match_joint_distributions(
        reference_df,
        synthetic_df
    )

    print("\nJoint matched dataset preview:")
    print(
        matched_df[
            ["transaction_amount", "account_balance"]
        ].head()
    )
