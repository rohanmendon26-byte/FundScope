import pandas as pd
import sqlite3
from pathlib import Path

# Project paths
PROCESSED_DIR = Path("data/processed")
DB_PATH = "bluestock_mf.db"
SCHEMA_PATH = "schema.sql"

# Connect to SQLite
conn = sqlite3.connect(DB_PATH)

# Enable foreign keys
conn.execute("PRAGMA foreign_keys = ON;")

# Load database schema
with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
    schema = file.read()

conn.executescript(schema)

print("DATABASE SCHEMA CREATED SUCCESSFULLY!")

# -------------------------------------------------
# 1. Load all 10 CSV files into staging tables
# -------------------------------------------------

datasets = {
    "01_fund_master.csv": "stg_fund_master",
    "02_nav_history.csv": "stg_nav_history",
    "03_aum_by_fund_house.csv": "stg_aum_by_fund_house",
    "04_monthly_sip_inflows.csv": "stg_monthly_sip_inflows",
    "05_category_inflows.csv": "stg_category_inflows",
    "06_industry_folio_count.csv": "stg_industry_folio_count",
    "07_scheme_performance.csv": "stg_scheme_performance",
    "08_investor_transactions.csv": "stg_investor_transactions",
    "09_portfolio_holdings.csv": "stg_portfolio_holdings",
    "10_benchmark_indices.csv": "stg_benchmark_indices"
}

source_counts = {}

for filename, table_name in datasets.items():
    file_path = PROCESSED_DIR / filename

    df = pd.read_csv(file_path)

    # Store missing numeric values as SQL NULL
    df.to_sql(table_name, conn, if_exists="replace", index=False)

    source_counts[table_name] = len(df)

    print(f"Loaded {filename}: {len(df)} rows")

# -------------------------------------------------
# 2. Clear existing fact and dimension records
# -------------------------------------------------

conn.execute("DELETE FROM fact_nav")
conn.execute("DELETE FROM fact_transactions")
conn.execute("DELETE FROM fact_performance")
conn.execute("DELETE FROM fact_aum")
conn.execute("DELETE FROM dim_fund")
conn.execute("DELETE FROM dim_date")

# -------------------------------------------------
# 3. Populate Fund Dimension
# -------------------------------------------------

funds = pd.read_sql_query("""
    SELECT
        amfi_code,
        scheme_name,
        fund_house,
        category,
        sub_category,
        plan,
        risk_category AS risk_grade
    FROM stg_fund_master
""", conn)

funds.to_sql("dim_fund", conn, if_exists="append", index=False)

print("dim_fund populated:", len(funds))

# -------------------------------------------------
# 4. Populate Date Dimension
# -------------------------------------------------

date_series = pd.concat([
    pd.read_sql_query(
        "SELECT date FROM stg_nav_history", conn
    )["date"],

    pd.read_sql_query(
        "SELECT transaction_date AS date FROM stg_investor_transactions",
        conn
    )["date"],

    pd.read_sql_query(
        "SELECT date FROM stg_aum_by_fund_house", conn
    )["date"]
]).dropna().astype(str).drop_duplicates()

date_series = pd.to_datetime(
    date_series,
    format="mixed",
    dayfirst=True,
    errors="coerce"
).dropna()

dates = pd.DataFrame({"date": date_series.dt.strftime("%Y-%m-%d").unique()})
dates["year"] = pd.to_datetime(dates["date"]).dt.year
dates["month"] = pd.to_datetime(dates["date"]).dt.month
dates["quarter"] = pd.to_datetime(dates["date"]).dt.quarter
dates["month_name"] = pd.to_datetime(dates["date"]).dt.month_name()
dates["day"] = pd.to_datetime(dates["date"]).dt.day

dates.to_sql("dim_date", conn, if_exists="append", index=False)

print("dim_date populated:", len(dates))

# -------------------------------------------------
# 5. Populate NAV Fact
# -------------------------------------------------

nav = pd.read_sql_query("""
    SELECT amfi_code, date, nav
    FROM stg_nav_history
""", conn)

nav["date"] = pd.to_datetime(nav["date"],format="mixed",dayfirst=True).dt.strftime("%Y-%m-%d")
nav.to_sql("fact_nav", conn, if_exists="append", index=False)

print("fact_nav populated:", len(nav))

# -------------------------------------------------
# 6. Populate Transactions Fact
# -------------------------------------------------

transactions = pd.read_sql_query("""
    SELECT
        investor_id,
        amfi_code,
        transaction_date,
        transaction_type,
        amount_inr,
        state,
        city,
        kyc_status
    FROM stg_investor_transactions
""", conn)

transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"],
    format="mixed",
    dayfirst=True
).dt.strftime("%Y-%m-%d")

transactions.to_sql(
    "fact_transactions", conn, if_exists="append", index=False
)

print("fact_transactions populated:", len(transactions))

# -------------------------------------------------
# 7. Populate Performance Fact
# -------------------------------------------------

performance = pd.read_sql_query("""
    SELECT
        amfi_code,
        return_1yr_pct,
        return_3yr_pct,
        return_5yr_pct,
        benchmark_3yr_pct,
        alpha,
        beta,
        sharpe_ratio,
        sortino_ratio,
        std_dev_ann_pct,
        max_drawdown_pct,
        aum_crore,
        expense_ratio_pct,
        morningstar_rating
    FROM stg_scheme_performance
""", conn)

performance.to_sql(
    "fact_performance", conn, if_exists="append", index=False
)

print("fact_performance populated:", len(performance))

# -------------------------------------------------
# 8. Populate AUM Fact
# -------------------------------------------------

aum = pd.read_sql_query("""
    SELECT fund_house, date, aum_crore
    FROM stg_aum_by_fund_house
""", conn)

aum["date"] = pd.to_datetime(
    aum["date"],
    format="mixed",
    dayfirst=True
).dt.strftime("%Y-%m-%d")

aum.to_sql("fact_aum", conn, if_exists="append", index=False)

print("fact_aum populated:", len(aum))

# -------------------------------------------------
# 9. Verify row counts
# -------------------------------------------------

print("\nDATABASE ROW COUNT VERIFICATION")
print("=" * 45)

tables = [
    "dim_fund",
    "dim_date",
    "fact_nav",
    "fact_transactions",
    "fact_performance",
    "fact_aum"
]

for table in tables:
    count = conn.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    print(f"{table}: {count} rows")

print("\nSTAGING TABLE VERIFICATION")
print("=" * 45)

for table, expected_count in source_counts.items():
    actual_count = conn.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]

    status = "PASS" if actual_count == expected_count else "FAIL"

    print(
        f"{table}: {actual_count}/{expected_count} rows - {status}"
    )

# -------------------------------------------------
# 10. Check foreign key integrity
# -------------------------------------------------

print("\nFOREIGN KEY CHECK")
print("=" * 45)

for table in tables:
    violations = conn.execute(
        f"PRAGMA foreign_key_check({table})"
    ).fetchall()

    print(
        f"{table}:",
        "PASS" if not violations else f"{len(violations)} violations"
    )

conn.commit()
conn.close()

print("\nDATABASE LOADING COMPLETED!")
