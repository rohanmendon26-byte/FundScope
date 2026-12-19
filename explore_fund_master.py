
import pandas as pd

# Load fund master dataset
df = pd.read_csv("data/raw/01_fund_master.csv")

print("FUND MASTER DATASET")
print("=" * 50)

# Basic information
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

# Unique fund houses
print("\nUnique Fund Houses:")
print(df["fund_house"].unique())

# Unique categories
print("\nUnique Categories:")
print(df["category"].unique())

# Unique sub-categories
print("\nUnique Sub-Categories:")
print(df["sub_category"].unique())

# Unique risk grades
print("\nUnique Risk Categories:")
print(df["risk_category"].unique())

# AMFI scheme codes
print("\nAMFI Scheme Codes:")
print(df["amfi_code"].head(10))

print("\nTotal Unique AMFI Codes:")
print(df["amfi_code"].nunique())

print("\nFund Master Exploration Completed!")
