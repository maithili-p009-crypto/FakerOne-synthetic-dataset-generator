
import pandas as pd
import numpy as np
from faker import Faker
import random

fake = Faker("en_IN")

def generate_customer_data(n=1000):

    data = []

    occupations = [
        "Engineer",
        "Doctor",
        "Teacher",
        "Student",
        "Business",
        "Designer",
        "Analyst"
    ]

    transaction_types = ["UPI", "Card", "Cash", "Net Banking"]

    for i in range(n):

        customer = {
            "customer_id": f"CUST{i+1:04d}",
            "name": fake.name(),
            "age": random.randint(18, 65),
            "gender": random.choice(["Male", "Female"]),
            "occupation": random.choice(occupations),
            "city": fake.city(),
            "email": fake.email(),
            "transaction_amount": round(random.uniform(100, 50000), 2),
            "transaction_type": random.choice(transaction_types),
            "account_balance": round(random.uniform(1000, 200000), 2)
        }

        data.append(customer)

    df = pd.DataFrame(data)

    return df


if __name__ == "__main__":

    df = generate_customer_data(1000)

    df.to_csv("data/raw/customer_data.csv", index=False)

    print("Dataset generated successfully!")
    print(df.head())
    print("\nDataset shape:", df.shape)
