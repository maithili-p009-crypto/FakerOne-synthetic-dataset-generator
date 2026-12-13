
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def visualize_customer_data(df):

    os.makedirs("reports/graphs", exist_ok=True)

    sns.set_theme(style="whitegrid")

    # 1. Customer age distribution
    plt.figure(figsize=(8, 5))
    sns.histplot(data=df, x="age", bins=15, kde=True)
    plt.title("Customer Age Distribution")
    plt.xlabel("Age")
    plt.ylabel("Number of Customers")
    plt.savefig("reports/graphs/age_distribution.png")
    plt.close()

    # 2. Transaction amount distribution
    plt.figure(figsize=(8, 5))
    sns.histplot(
        data=df,
        x="transaction_amount",
        bins=30,
        kde=True
    )
    plt.title("Transaction Amount Distribution")
    plt.xlabel("Transaction Amount")
    plt.ylabel("Frequency")
    plt.savefig("reports/graphs/transaction_distribution.png")
    plt.close()

    # 3. Transaction type distribution
    plt.figure(figsize=(8, 5))
    sns.countplot(
        data=df,
        x="transaction_type",
        hue="transaction_type",
        legend=False
    )
    plt.title("Transaction Type Distribution")
    plt.xlabel("Transaction Type")
    plt.ylabel("Number of Transactions")
    plt.savefig("reports/graphs/transaction_types.png")
    plt.close()

    # 4. Top 10 customer cities
    top_cities = df["city"].value_counts().head(10)

    plt.figure(figsize=(9, 5))
    sns.barplot(
        x=top_cities.values,
        y=top_cities.index
    )
    plt.title("Top 10 Customer Cities")
    plt.xlabel("Number of Customers")
    plt.ylabel("City")
    plt.tight_layout()
    plt.savefig("reports/graphs/top_cities.png")
    plt.close()

    print("All visualizations generated successfully!")


if __name__ == "__main__":

    df = pd.read_csv("data/raw/customer_data.csv")

    visualize_customer_data(df)
