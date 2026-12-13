
import pandas as pd
import numpy as np
import os


def match_numeric_distributions(reference_df, synthetic_df):

    synthetic_df = synthetic_df.copy()

    column_mapping = {
        "amount": "transaction_amount",
        "oldbalanceOrg": "account_balance"
    }

    rng = np.random.default_rng(42)

    for reference_col, synthetic_col in column_mapping.items():

        reference_values = reference_df[reference_col].dropna()

        # Randomly sample reference values
        sampled_values = rng.choice(
            reference_values,
            size=len(synthetic_df),
            replace=True
        )

        # Add small noise to avoid exact value copying
        noise = rng.normal(
            loc=0,
            scale=reference_values.std() * 0.005,
            size=len(synthetic_df)
        )

        matched_values = sampled_values + noise

        # Prevent negative amounts or balances
        synthetic_df[synthetic_col] = np.maximum(
            matched_values, 0
        )

    os.makedirs("data/processed", exist_ok=True)

    synthetic_df.to_csv(
        "data/processed/customer_data_matched.csv",
        index=False
    )

    print("Distribution matching completed!")
    print("Matched dataset shape:", synthetic_df.shape)

    return synthetic_df


if __name__ == "__main__":

    from src.reference_loader import load_reference_data

    reference_df = load_reference_data()

    synthetic_df = pd.read_csv(
        "data/raw/customer_data.csv"
    )

    matched_df = match_numeric_distributions(
        reference_df,
        synthetic_df
    )

    print("\nMatched dataset preview:")
    print(matched_df.head())
