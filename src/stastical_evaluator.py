
import pandas as pd
import numpy as np
import os

from scipy.stats import ks_2samp, chi2_contingency


def generate_statistical_profile(df):

    os.makedirs("reports", exist_ok=True)

    # Numerical column statistics
    numeric_summary = df.describe().T

    numeric_summary.rename_axis(
    "Feature"
).reset_index().to_csv(
    "reports/numeric_summary.csv",
    index=False
)
    # Categorical column statistics
    categorical_columns = df.select_dtypes(
    include=["str", "object"]
).columns
    categorical_data = []

    for column in categorical_columns:

        categorical_data.append({
            "Column": column,
            "Unique_Values": df[column].nunique(),
            "Most_Common": df[column].mode()[0],
            "Frequency": df[column].value_counts().iloc[0]
        })

    categorical_summary = pd.DataFrame(categorical_data)

    categorical_summary.to_csv(
        "reports/categorical_summary.csv",
        index=False
    )

    # Correlation analysis
    correlation = df.select_dtypes(
        include=np.number
    ).corr()

    correlation.to_csv(
        "reports/correlation_matrix.csv"
    )

    print("Statistical profile generated successfully!")



def compare_datasets(reference_df, synthetic_df):

    results = []

    # Numerical comparison: KS test
    numeric_columns = reference_df.select_dtypes(
        include="number"
    ).columns.intersection(
        synthetic_df.select_dtypes(include="number").columns
    )

    for column in numeric_columns:

        statistic, p_value = ks_2samp(
            reference_df[column].dropna(),
            synthetic_df[column].dropna()
        )

        results.append({
            "Column": column,
            "Test": "KS Test",
            "Statistic": statistic,
            "P_Value": p_value
        })

    # Categorical comparison: Chi-square test
    categorical_columns = reference_df.select_dtypes(
        include="object"
    ).columns.intersection(
        synthetic_df.select_dtypes(include="object").columns
    )

    for column in categorical_columns:

        ref_counts = reference_df[column].value_counts()
        syn_counts = synthetic_df[column].value_counts()

        categories = ref_counts.index.union(syn_counts.index)

        contingency_table = pd.DataFrame({
            "Reference": ref_counts.reindex(
                categories, fill_value=0
            ),
            "Synthetic": syn_counts.reindex(
                categories, fill_value=0
            )
        })

        if contingency_table.shape[0] >= 2:

            statistic, p_value, _, _ = chi2_contingency(
                contingency_table
            )

            results.append({
                "Column": column,
                "Test": "Chi-square",
                "Statistic": statistic,
                "P_Value": p_value
            })

    comparison = pd.DataFrame(results)

    comparison.to_csv(
        "reports/statistical_comparison.csv",
        index=False
    )

    return comparison

def compare_faker_with_paysim(
    reference_df,
    synthetic_df
):

    
    # Explicitly map compatible numerical fields
    column_mapping = {
        "amount": "transaction_amount",
        "oldbalanceOrg": "account_balance"
    }

    results = []

    for reference_col, synthetic_col in column_mapping.items():

        reference_values = reference_df[reference_col].dropna()
        synthetic_values = synthetic_df[synthetic_col].dropna()

        statistic, p_value = ks_2samp(
            reference_values,
            synthetic_values
        )

        results.append({
            "Reference_Column": reference_col,
            "Synthetic_Column": synthetic_col,
            "KS_Statistic": round(statistic, 4),
            "P_Value": round(p_value, 6),
            "Interpretation": (
                "Distribution difference detected"
                if p_value < 0.05
                else "No significant difference detected"
            )
        })

    results_df = pd.DataFrame(results)

    results_df.to_csv(
        "reports/paysim_comparison.csv",
        index=False
    )

    return results_df


if __name__ == "__main__":

    from src.reference_loader import load_reference_data

    synthetic_df = pd.read_csv(
        "data/raw/customer_data.csv"
    )

    reference_df = load_reference_data()

    generate_statistical_profile(synthetic_df)

    comparison = compare_faker_with_paysim(
        reference_df,
        synthetic_df
    )

    print("\n===== FAKER VS PAYSIM =====")
    print(comparison)

    print("\nComparison completed!")

