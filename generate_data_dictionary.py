import pandas as pd
from pathlib import Path

processed_dir = Path("data/processed")
output_file = Path("data_dictionary.md")

datasets = {
    "01_fund_master.csv": "Contains mutual fund scheme details such as AMC, category, plan, benchmark and expense ratio.",
    "02_nav_history.csv": "Contains historical Net Asset Value (NAV) records for mutual fund schemes.",
    "03_aum_by_fund_house.csv": "Contains Assets Under Management (AUM) information for each fund house over time.",
    "04_monthly_sip_inflows.csv": "Contains monthly Systematic Investment Plan (SIP) inflow and account statistics.",
    "05_category_inflows.csv": "Contains monthly net investment inflows grouped by mutual fund category.",
    "06_industry_folio_count.csv": "Contains industry-wide mutual fund folio statistics by month and category.",
    "07_scheme_performance.csv": "Contains mutual fund returns, risk metrics, expense ratios and performance indicators.",
    "08_investor_transactions.csv": "Contains investor transaction records including SIP, Lumpsum and Redemption.",
    "09_portfolio_holdings.csv": "Contains stock-level portfolio holdings, weights and market values for mutual fund schemes.",
    "10_benchmark_indices.csv": "Contains historical closing values of benchmark market indices."
}

business_definitions = {
    "amfi_code": "Unique AMFI identifier assigned to a mutual fund scheme.",
    "fund_house": "Asset Management Company (AMC) managing the fund.",
    "scheme_name": "Official name of the mutual fund scheme.",
    "nav": "Net Asset Value per unit of a mutual fund.",
    "date": "Date associated with the recorded data.",
    "transaction_date": "Date on which an investor transaction occurred.",
    "transaction_type": "Type of transaction: SIP, Lumpsum or Redemption.",
    "amount_inr": "Transaction amount in Indian Rupees.",
    "aum_crore": "Assets Under Management expressed in crore rupees.",
    "aum_lakh_crore": "Assets Under Management expressed in lakh crore rupees.",
    "expense_ratio_pct": "Annual fund operating expense as a percentage of assets.",
    "return_1yr_pct": "Fund return over one year, expressed as a percentage.",
    "return_3yr_pct": "Fund return over three years, expressed as a percentage.",
    "return_5yr_pct": "Fund return over five years, expressed as a percentage.",
    "sharpe_ratio": "Risk-adjusted return measured using the Sharpe ratio.",
    "sortino_ratio": "Risk-adjusted return considering downside volatility.",
    "beta": "Measure of fund sensitivity to market movements.",
    "alpha": "Excess return relative to the benchmark, as defined by the source.",
    "std_dev_ann_pct": "Annualised standard deviation of fund returns.",
    "max_drawdown_pct": "Maximum observed peak-to-trough decline, expressed as a percentage.",
    "risk_category": "Risk classification of the mutual fund scheme.",
    "risk_grade": "Risk grade assigned to the scheme.",
    "benchmark": "Index used to compare fund performance.",
    "benchmark_3yr_pct": "Benchmark return over three years.",
    "kyc_status": "Investor Know Your Customer verification status.",
    "investor_id": "Unique identifier for an investor.",
    "state": "Indian state associated with the investor.",
    "city": "City associated with the investor.",
    "stock_symbol": "Trading symbol of a portfolio stock.",
    "stock_name": "Name of a stock held in the portfolio.",
    "sector": "Industry sector of a portfolio stock.",
    "weight_pct": "Percentage weight of a stock in the portfolio.",
    "market_value_cr": "Market value of a holding in crore rupees.",
    "close_value": "Closing value of a benchmark index.",
    "index_name": "Name of the benchmark market index.",
    "sip_inflow_crore": "Monthly SIP investment inflow in crore rupees.",
    "yoy_growth_pct": "Year-over-year growth rate expressed as a percentage.",
    "net_inflow_crore": "Net investment inflow in crore rupees."
}

lines = [
    "# Mutual Fund Analytics Platform",
    "",
    "## Data Dictionary",
    "",
    "### Project Overview",
    "",
    "This document describes the datasets used in the Bluestock Fintech Mutual Fund Analytics Platform.",
    "",
    "The project uses 10 CSV datasets containing mutual fund scheme details, NAV history, AUM, SIP inflows, investor transactions, portfolio holdings and benchmark information.",
    "",
    "### Dataset Summary",
    "",
    "| Dataset | Rows | Columns |",
    "|---|---:|---:|"
]

for filename in datasets:
    df = pd.read_csv(processed_dir / filename)
    lines.append(f"| {filename} | {len(df)} | {len(df.columns)} |")

for filename, description in datasets.items():
    df = pd.read_csv(processed_dir / filename)

    lines.extend([
        "",
        f"## {filename}",
        "",
        f"**Description:** {description}",
        "",
        f"**Rows:** {len(df)}",
        "",
        f"**Columns:** {len(df.columns)}",
        "",
        "| Column | Data Type | Business Definition |",
        "|---|---|---|"
    ])

    for column in df.columns:
        dtype = str(df[column].dtype)
        definition = business_definitions.get(
            column,
            f"Dataset attribute representing {column.replace('_', ' ')}."
        )

        lines.append(f"| {column} | {dtype} | {definition} |")

    missing = int(df.isnull().sum().sum())
    duplicates = int(df.duplicated().sum())

    lines.extend([
        "",
        f"**Missing values:** {missing}",
        "",
        f"**Duplicate rows:** {duplicates}",
        ""
    ])

lines.extend([
    "## Data Sources",
    "",
    "- Provided Bluestock Fintech capstone project CSV datasets.",
    "- AMFI / mfapi.in for mutual fund NAV reference and live NAV ingestion.",
    "",
    "## Database Information",
    "",
    "The project uses SQLite with six main dimension and fact tables:",
    "",
    "- dim_fund",
    "- dim_date",
    "- fact_nav",
    "- fact_transactions",
    "- fact_performance",
    "- fact_aum",
    "",
    "All 10 source datasets are also retained in separate staging tables."
])

output_file.write_text("\n".join(lines), encoding="utf-8")

print("DATA DICTIONARY GENERATED SUCCESSFULLY!")
print("File:", output_file)
print("Datasets documented:", len(datasets))
