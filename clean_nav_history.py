import pandas as pd
from pathlib import Path

# File locations
input_file = Path("data/raw/02_nav_history.csv")
output_dir = Path("data/processed")
output_file = output_dir / "02_nav_history.csv"

output_dir.mkdir(parents=True, exist_ok=True)

# Load original dataset
df = pd.read_csv(input_file)

print("ORIGINAL NAV HISTORY")
print("Shape:", df.shape)

# 1. Convert date column
df["date"] = pd.to_datetime(
    df["date"],
    format="mixed",
    dayfirst=True,
    errors="coerce"
)

# 2. Convert NAV into numeric values
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

# 3. Remove records with invalid dates
invalid_dates = df["date"].isna().sum()
df = df.dropna(subset=["date"])

# 4. Sort by scheme and date
df = df.sort_values(
    by=["amfi_code", "date"]
)

# 5. Forward-fill missing NAV within each scheme
missing_before = df["nav"].isna().sum()

df["nav"] = df.groupby("amfi_code")["nav"].ffill()

missing_after = df["nav"].isna().sum()

# 6. Remove duplicate scheme-date records
duplicates = df.duplicated(
    subset=["amfi_code", "date"]
).sum()

df = df.drop_duplicates(
    subset=["amfi_code", "date"],
    keep="last"
)

# 7. Remove invalid NAV values
invalid_nav = (df["nav"].isna() | (df["nav"] <= 0)).sum()

df = df[df["nav"].notna() & (df["nav"] > 0)]

# 8. Save cleaned dataset
df.to_csv(output_file, index=False)

# 9. Display cleaning summary
print("\nCLEANING SUMMARY")
print("-----------------------------")
print("Invalid dates:", invalid_dates)
print("Missing NAV before filling:", missing_before)
print("Missing NAV after filling:", missing_after)
print("Duplicate records removed:", duplicates)
print("Invalid NAV records removed:", invalid_nav)
print("Final shape:", df.shape)

print("\nCleaned file saved at:", output_file)
print("\nNAV HISTORY CLEANING COMPLETED!")
