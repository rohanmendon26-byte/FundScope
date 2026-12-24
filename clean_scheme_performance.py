
import pandas as pd
from pathlib import Path

# File paths
input_file = Path("data/raw/07_scheme_performance.csv")
output_dir = Path("data/processed")
output_file = output_dir / "07_scheme_performance.csv"

output_dir.mkdir(parents=True, exist_ok=True)

# Load dataset
df = pd.read_csv(input_file)

print("ORIGINAL DATA SHAPE:", df.shape)

# Numeric columns
numeric_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct",
    "morningstar_rating"
]

# Convert numeric columns
for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Check missing values created during conversion
invalid_numeric = df[numeric_columns].isna().sum().sum()

# Check expense ratio
invalid_expense = (
    (df["expense_ratio_pct"] < 0.1) |
    (df["expense_ratio_pct"] > 2.5)
)

# Check negative AUM
invalid_aum = df["aum_crore"] <= 0

# Flag unusual return values for review.
# This is a review flag, not an automatic deletion rule.
return_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct"
]

unusual_returns = (
    (df[return_columns] < -100) |
    (df[return_columns] > 100)
).any(axis=1)

# Remove records with invalid numeric values
invalid_records = (
    df[numeric_columns].isna().any(axis=1) |
    invalid_expense |
    invalid_aum
)

removed_records = invalid_records.sum()

df = df.loc[~invalid_records].copy()

# Save cleaned dataset
df.to_csv(output_file, index=False)

# Cleaning summary
print("\nSCHEME PERFORMANCE CLEANING SUMMARY")
print("------------------------------------")
print("Invalid numeric values:", invalid_numeric)
print("Expense ratio violations:", invalid_expense.sum())
print("Invalid AUM records:", invalid_aum.sum())
print("Unusual return records flagged:", unusual_returns.sum())
print("Records removed:", removed_records)
print("Final shape:", df.shape)

print("\nCleaned file saved at:", output_file)
print("\nSCHEME PERFORMANCE CLEANING COMPLETED!")
