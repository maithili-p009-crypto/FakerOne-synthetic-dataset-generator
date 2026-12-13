
import pandas as pd

def load_reference_data():

    file_path = "data/reference/PS_20174392719_1491204439457_log.csv"

    # Load only the first 10,000 records
    df = pd.read_csv(file_path, nrows=10000)

    print("Reference dataset loaded!")
    print("\nDataset shape:", df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nFirst 5 records:")
    print(df.head())

    print("\nData types:")
    print(df.dtypes)

    return df


if __name__ == "__main__":
    load_reference_data()
