import pandas as pd

file_path = "data/raw/08_investor_transactions.csv"

df = pd.read_csv(file_path)

print("DATASET SHAPE:", df.shape)

print("\nCOLUMN NAMES:")
print(df.columns.tolist())

print("\nTRANSACTION TYPES:")
print(df["transaction_type"].value_counts(dropna=False))

print("\nKYC STATUS VALUES:")
print(df["kyc_status"].value_counts(dropna=False))

print("\nTRANSACTION DATE SAMPLE:")
print(df["transaction_date"].head())

print("\nAMOUNT SUMMARY:")
print(df["amount_inr"].describe())