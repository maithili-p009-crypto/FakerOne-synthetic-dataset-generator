
import pandas as pd

def check_data_quality(df):

    report = {}

    # 1. Missing values
    report["missing_values"] = int(df.isnull().sum().sum())

    # 2. Duplicate rows
    report["duplicate_rows"] = int(df.duplicated().sum())

    # 3. Duplicate customer IDs
    report["duplicate_customer_ids"] = int(
        df["customer_id"].duplicated().sum()
    )

    # 4. Invalid ages
    report["invalid_ages"] = int(
        ((df["age"] < 18) | (df["age"] > 65)).sum()
    )

    # 5. Negative transaction amounts
    report["negative_transactions"] = int(
        (df["transaction_amount"] < 0).sum()
    )

    # 6. Negative account balances
    report["negative_balances"] = int(
        (df["account_balance"] < 0).sum()
    )

    return report


if __name__ == "__main__":

    df = pd.read_csv("data/raw/customer_data.csv")

    report = check_data_quality(df)

    print("\n===== DATA QUALITY REPORT =====")

    for check, result in report.items():
        print(f"{check}: {result}")

    print("\nQuality check completed!")
