
import pandas as pd
from pathlib import Path

# File paths
input_file = Path("data/raw/08_investor_transactions.csv")
output_dir = Path("data/processed")
output_file = output_dir / "08_investor_transactions.csv"

output_dir.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(input_file)

print("ORIGINAL DATA SHAPE:", df.shape)

# 1. Clean transaction types
df["transaction_type"] = (
    df["transaction_type"]
    .astype("string")
    .str.strip()
    .str.title()
)

valid_types = ["Sip", "Lumpsum", "Redemption"]

# Standardise SIP capitalization
df["transaction_type"] = df["transaction_type"].replace({
    "Sip": "SIP"
})

invalid_types = ~df["transaction_type"].isin(
    ["SIP", "Lumpsum", "Redemption"]
)

# 2. Clean transaction dates
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"],
    errors="coerce"
)

invalid_dates = df["transaction_date"].isna().sum()

# 3. Validate transaction amounts
df["amount_inr"] = pd.to_numeric(
    df["amount_inr"],
    errors="coerce"
)

invalid_amounts = (
    df["amount_inr"].isna() |
    (df["amount_inr"] <= 0)
)

# 4. Validate KYC status
df["kyc_status"] = (
    df["kyc_status"]
    .astype("string")
    .str.strip()
    .str.title()
)

valid_kyc = ["Verified", "Pending"]

invalid_kyc = ~df["kyc_status"].isin(valid_kyc)

# 5. Remove invalid records
invalid_records = (
    invalid_types |
    df["transaction_date"].isna() |
    invalid_amounts |
    invalid_kyc
)

removed_records = invalid_records.sum()

df = df.loc[~invalid_records].copy()

# 6. Sort records
df = df.sort_values(
    by=["transaction_date", "investor_id"]
)

# 7. Save cleaned dataset
df.to_csv(output_file, index=False)

# 8. Display summary
print("\nTRANSACTION CLEANING SUMMARY")
print("-----------------------------")
print("Invalid transaction types:", invalid_types.sum())
print("Invalid dates:", invalid_dates)
print("Invalid amounts:", invalid_amounts.sum())
print("Invalid KYC statuses:", invalid_kyc.sum())
print("Records removed:", removed_records)
print("Final shape:", df.shape)

print("\nCleaned file saved at:", output_file)
print("\nINVESTOR TRANSACTIONS CLEANING COMPLETED!")
