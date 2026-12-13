
import pandas as pd


def analyze_customer_data(df):

    # Basic statistics
    analysis = {
        "total_customers": len(df),

        "average_age": round(df["age"].mean(), 2),

        "average_transaction": round(
            df["transaction_amount"].mean(), 2
        ),

        "median_transaction": round(
            df["transaction_amount"].median(), 2
        ),

        "highest_transaction": df["transaction_amount"].max(),

        "lowest_transaction": df["transaction_amount"].min(),

        "total_transaction_amount": round(
            df["transaction_amount"].sum(), 2
        ),

        "average_account_balance": round(
            df["account_balance"].mean(), 2
        )
    }

    # Customer distribution by city
    city_distribution = df["city"].value_counts()

    # Transaction distribution by type
    transaction_distribution = df["transaction_type"].value_counts()

    return analysis, city_distribution, transaction_distribution


if __name__ == "__main__":

    # Load dataset
    df = pd.read_csv("data/raw/customer_data.csv")

    # Perform analysis
    analysis, city_distribution, transaction_distribution = (
        analyze_customer_data(df)
    )

    print("\n===== CUSTOMER DATA ANALYSIS =====")

    for key, value in analysis.items():
        print(f"{key}: {value}")

    print("\n===== CITY DISTRIBUTION =====")
    print(city_distribution)

    print("\n===== TRANSACTION TYPE DISTRIBUTION =====")
    print(transaction_distribution)

    # Save analysis results
    pd.DataFrame(
        list(analysis.items()),
        columns=["Metric", "Value"]
    ).to_csv("reports/customer_analysis.csv", index=False)

    city_distribution.to_csv("reports/city_distribution.csv")

    transaction_distribution.to_csv(
        "reports/transaction_distribution.csv"
    )

    print("\nAnalysis completed successfully!")
