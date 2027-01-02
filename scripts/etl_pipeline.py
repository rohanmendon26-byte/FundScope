
"""
FundScope - Mutual Fund Analytics Platform
ETL Pipeline

Responsibilities:
1. Extract 10 raw CSV datasets.
2. Validate required columns.
3. Remove exact duplicate records.
4. Convert date and numeric columns.
5. Save cleaned datasets in data/processed/.
6. Generate a validation report and execution log.

Execution:
    python scripts/etl_pipeline.py
"""

import logging
import sys
from pathlib import Path

import pandas as pd


# --------------------------------------------------
# 1. PROJECT PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
LOG_DIR = PROJECT_ROOT / "logs"

LOG_FILE = LOG_DIR / "etl_pipeline.log"
REPORT_FILE = PROCESSED_DIR / "etl_validation_report.csv"


# --------------------------------------------------
# 2. DATASET CONFIGURATION
# --------------------------------------------------

DATASETS = {
    "01_fund_master.csv": {
        "required": [
            "amfi_code", "fund_house", "scheme_name", "category",
            "sub_category", "plan", "launch_date", "benchmark",
            "expense_ratio_pct", "exit_load_pct", "min_sip_amount",
            "min_lumpsum_amount", "fund_manager", "risk_category",
            "sebi_category_code"
        ],
        "dates": ["launch_date"],
        "numeric": [
            "expense_ratio_pct", "exit_load_pct",
            "min_sip_amount", "min_lumpsum_amount"
        ]
    },

    "02_nav_history.csv": {
        "required": ["amfi_code", "date", "nav"],
        "dates": ["date"],
        "numeric": ["nav"]
    },

    "03_aum_by_fund_house.csv": {
        "required": [
            "date", "fund_house", "aum_lakh_crore",
            "aum_crore", "num_schemes"
        ],
        "dates": ["date"],
        "numeric": [
            "aum_lakh_crore", "aum_crore", "num_schemes"
        ]
    },

    "04_monthly_sip_inflows.csv": {
        "required": [
            "month", "sip_inflow_crore",
            "active_sip_accounts_crore",
            "new_sip_accounts_lakh",
            "sip_aum_lakh_crore", "yoy_growth_pct"
        ],
        "dates": ["month"],
        "numeric": [
            "sip_inflow_crore", "active_sip_accounts_crore",
            "new_sip_accounts_lakh", "sip_aum_lakh_crore",
            "yoy_growth_pct"
        ]
    },

    "05_category_inflows.csv": {
        "required": ["month", "category", "net_inflow_crore"],
        "dates": ["month"],
        "numeric": ["net_inflow_crore"]
    },

    "06_industry_folio_count.csv": {
        "required": [
            "month", "total_folios_crore",
            "equity_folios_crore", "debt_folios_crore",
            "hybrid_folios_crore", "others_folios_crore"
        ],
        "dates": ["month"],
        "numeric": [
            "total_folios_crore", "equity_folios_crore",
            "debt_folios_crore", "hybrid_folios_crore",
            "others_folios_crore"
        ]
    },

    "07_scheme_performance.csv": {
        "required": [
            "amfi_code", "scheme_name", "fund_house",
            "category", "plan", "return_1yr_pct",
            "return_3yr_pct", "return_5yr_pct",
            "benchmark_3yr_pct", "alpha", "beta",
            "sharpe_ratio", "sortino_ratio",
            "std_dev_ann_pct", "max_drawdown_pct",
            "aum_crore", "expense_ratio_pct",
            "morningstar_rating", "risk_grade"
        ],
        "dates": [],
        "numeric": [
            "return_1yr_pct", "return_3yr_pct",
            "return_5yr_pct", "benchmark_3yr_pct",
            "alpha", "beta", "sharpe_ratio",
            "sortino_ratio", "std_dev_ann_pct",
            "max_drawdown_pct", "aum_crore",
            "expense_ratio_pct", "morningstar_rating"
        ]
    },

    "08_investor_transactions.csv": {
        "required": [
            "investor_id", "transaction_date", "amfi_code",
            "transaction_type", "amount_inr", "state",
            "city", "city_tier", "age_group", "gender",
            "annual_income_lakh", "payment_mode", "kyc_status"
        ],
        "dates": ["transaction_date"],
        "numeric": ["amount_inr", "annual_income_lakh"]
    },

    "09_portfolio_holdings.csv": {
        "required": [
            "amfi_code", "stock_symbol", "stock_name",
            "sector", "weight_pct", "market_value_cr",
            "current_price_inr", "portfolio_date"
        ],
        "dates": ["portfolio_date"],
        "numeric": [
            "weight_pct", "market_value_cr", "current_price_inr"
        ]
    },

    "10_benchmark_indices.csv": {
        "required": ["date", "index_name", "close_value"],
        "dates": ["date"],
        "numeric": ["close_value"]
    }
}


# --------------------------------------------------
# 3. LOGGING CONFIGURATION
# --------------------------------------------------

def setup_logging():
    """Configure console and file-based execution logging."""

    LOG_DIR.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(LOG_FILE, encoding="utf-8"),
            logging.StreamHandler(sys.stdout)
        ],
        force=True
    )


# --------------------------------------------------
# 4. EXTRACT AND VALIDATE
# --------------------------------------------------

def extract_data(filename, config):
    """Read a raw CSV file and validate its required columns."""

    file_path = RAW_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"Input file not found: {file_path}")

    dtype = {}

    if filename in [
        "01_fund_master.csv",
        "02_nav_history.csv",
        "07_scheme_performance.csv",
        "08_investor_transactions.csv",
        "09_portfolio_holdings.csv"
    ]:
        dtype["amfi_code"] = "string"

    if filename == "08_investor_transactions.csv":
        dtype["investor_id"] = "string"

    df = pd.read_csv(
        file_path,
        dtype=dtype,
        low_memory=False
    )

    missing_columns = [
        column for column in config["required"]
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns in {filename}: {missing_columns}"
        )

    # Retain additional source columns if present.
    ordered_columns = config["required"] + [
        col for col in df.columns
        if col not in config["required"]
    ]

    return df[ordered_columns].copy()


# --------------------------------------------------
# 5. TRANSFORM AND CLEAN
# --------------------------------------------------

def transform_data(df, config, filename):
    """Remove duplicates and convert date and numeric columns."""

    input_rows = len(df)

    # Remove exact duplicate rows.
    duplicate_count = int(df.duplicated().sum())
    df = df.drop_duplicates().copy()

    # Convert date columns.
    invalid_dates = 0

    for column in config["dates"]:
        original_non_null = df[column].notna()

        if filename == "02_nav_history.csv" and column == "date":
            converted = pd.to_datetime(
                df[column],
                format="%d-%m-%Y",
                errors="coerce"
            )
        else:
            converted = pd.to_datetime(
                df[column],
                errors="coerce"
            )

        invalid_dates += int(
            (original_non_null & converted.isna()).sum()
        )

        df[column] = converted

    # Convert numeric columns.
    invalid_numeric = 0

    for column in config["numeric"]:
        original_non_null = df[column].notna()

        converted = pd.to_numeric(
            df[column],
            errors="coerce"
        )

        invalid_numeric += int(
            (original_non_null & converted.isna()).sum()
        )

        df[column] = converted

    # Sort using available date columns.
    sort_columns = [
        col for col in config["dates"]
        if col in df.columns
    ]

    if sort_columns:
        df = df.sort_values(
            sort_columns,
            kind="stable",
            na_position="last"
        )

    df = df.reset_index(drop=True)

    report = {
        "input_rows": input_rows,
        "output_rows": len(df),
        "duplicates_removed": duplicate_count,
        "invalid_dates": invalid_dates,
        "invalid_numeric_values": invalid_numeric,
        "missing_cells": int(df.isna().sum().sum()),
        "status": "SUCCESS"
    }

    return df, report


# --------------------------------------------------
# 6. LOAD PROCESSED DATA
# --------------------------------------------------

def load_data(df, filename):
    """Save the cleaned dataset as a CSV file."""

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    output_file = PROCESSED_DIR / filename

    df.to_csv(
        output_file,
        index=False,
        date_format="%Y-%m-%d"
    )

    logging.info("Saved processed dataset: %s", output_file)


# --------------------------------------------------
# 7. MAIN ETL PIPELINE
# --------------------------------------------------

def run_pipeline():
    """Execute extraction, transformation and loading for all datasets."""

    setup_logging()

    logging.info("=" * 60)
    logging.info("FUNDSCOPE ETL PIPELINE STARTED")
    logging.info("=" * 60)

    if not RAW_DIR.exists():
        logging.error("Raw data directory does not exist.")
        return 1

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    reports = []
    successful = 0
    failed = 0

    for filename, config in DATASETS.items():
        logging.info("Processing: %s", filename)

        try:
            # Extract
            df = extract_data(filename, config)

            # Transform
            cleaned_df, report = transform_data(
                df,
                config,
                filename
            )

            # Load
            load_data(cleaned_df, filename)

            report["dataset"] = filename
            report["message"] = ""

            reports.append(report)
            successful += 1

            logging.info(
                "SUCCESS: %s | Rows: %s -> %s | "
                "Duplicates removed: %s",
                filename,
                report["input_rows"],
                report["output_rows"],
                report["duplicates_removed"]
            )

        except Exception as error:
            failed += 1

            logging.exception(
                "FAILED: %s | %s",
                filename,
                error
            )

            reports.append({
                "dataset": filename,
                "input_rows": 0,
                "output_rows": 0,
                "duplicates_removed": 0,
                "invalid_dates": 0,
                "invalid_numeric_values": 0,
                "missing_cells": 0,
                "status": "FAILED",
                "message": str(error)
            })

    # Save validation report.
    report_df = pd.DataFrame(reports)

    report_df.to_csv(
        REPORT_FILE,
        index=False
    )

    # Final execution summary.
    logging.info("-" * 60)
    logging.info("ETL PIPELINE COMPLETED")
    logging.info("Successful datasets: %s", successful)
    logging.info("Failed datasets: %s", failed)
    logging.info("Validation report: %s", REPORT_FILE)
    logging.info("Execution log: %s", LOG_FILE)
    logging.info("=" * 60)

    return 0 if failed == 0 else 1


# --------------------------------------------------
# 8. SCRIPT EXECUTION
# --------------------------------------------------

if __name__ == "__main__":
    raise SystemExit(run_pipeline())
