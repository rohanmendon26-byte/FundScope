
from pathlib import Path
import pandas as pd

# Folder containing the raw CSV datasets
DATA_DIR = Path("data/raw")

# All 10 datasets
datasets = {
    "Fund Master": "01_fund_master.csv",
    "NAV History": "02_nav_history.csv",
    "AUM by Fund House": "03_aum_by_fund_house.csv",
    "Monthly SIP Inflows": "04_monthly_sip_inflows.csv",
    "Category Inflows": "05_category_inflows.csv",
    "Industry Folio Count": "06_industry_folio_count.csv",
    "Scheme Performance": "07_scheme_performance.csv",
    "Investor Transactions": "08_investor_transactions.csv",
    "Portfolio Holdings": "09_portfolio_holdings.csv",
    "Benchmark Indices": "10_benchmark_indices.csv"
}

# Store loaded datasets
data = {}

for name, filename in datasets.items():

    file_path = DATA_DIR / filename

    print("\n" + "=" * 60)
    print(f"DATASET: {name}")
    print("=" * 60)

    try:
        df = pd.read_csv(file_path)
        data[name] = df

        # Dataset dimensions
        print("\nShape:", df.shape)

        # Column names and data types
        print("\nData Types:")
        print(df.dtypes)

        # First five rows
        print("\nFirst 5 Rows:")
        print(df.head())

        # Data quality checks
        print("\nMissing Values:")
        print(df.isnull().sum())

        print("\nDuplicate Rows:", df.duplicated().sum())

    except FileNotFoundError:
        print(f"ERROR: {filename} was not found in {DATA_DIR}")

print("\n" + "=" * 60)
print("DATA INGESTION COMPLETED")
print("Datasets successfully loaded:", len(data))
print("=" * 60)
