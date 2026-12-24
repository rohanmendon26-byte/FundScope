
from pathlib import Path

processed_dir = Path("data/processed")

required_files = [
    "01_fund_master.csv",
    "02_nav_history.csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "07_scheme_performance.csv",
    "08_investor_transactions.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv"
]

print("PROCESSED DATASET CHECK")
print("-----------------------")

for file in required_files:
    path = processed_dir / file

    if path.exists():
        print("[FOUND]   ", file)
    else:
        print("[MISSING] ", file)
