
import pandas as pd
from src.quality_checker import check_data_quality

df = pd.read_csv("data/raw/customer_data.csv")

# Introduce some data-quality problems
df.loc[0, "age"] = 15
df.loc[1, "transaction_amount"] = -500
df.loc[2, "account_balance"] = -1000
df.loc[3, "name"] = None

# Add a duplicate row
df.loc[len(df)] = df.iloc[4]

# Run quality checks
report = check_data_quality(df)

print("\n===== TESTING CORRUPTED DATA =====")

for check, result in report.items():
    print(f"{check}: {result}")
