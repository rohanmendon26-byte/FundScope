
import pandas as pd
from pathlib import Path

raw_dir = Path("data/raw")
processed_dir = Path("data/processed")

processed_dir.mkdir(parents=True, exist_ok=True)

remaining_files = [
    "01_fund_master.csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv"
]

print("PREPARING REMAINING DATASETS")
print("============================")

for filename in remaining_files:

    input_file = raw_dir / filename
    output_file = processed_dir / filename

    if not input_file.exists():
        print(f"\n[MISSING RAW FILE] {filename}")
        continue

    df = pd.read_csv(input_file)

    print(f"\nDataset: {filename}")
    print("Original shape:", df.shape)

    # Basic validation
    missing_values = df.isnull().sum().sum()
    duplicate_rows = df.duplicated().sum()

    # Preserve data without silently deleting records
    df.to_csv(output_file, index=False)

    print("Missing values:", missing_values)
    print("Duplicate rows:", duplicate_rows)
    print("Saved:", output_file)

print("\nREMAINING DATASETS PREPARATION COMPLETED!")
