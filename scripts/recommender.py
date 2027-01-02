
"""
FundScope - Mutual Fund Recommendation System

Recommends mutual fund schemes based on investor risk appetite.
Funds are ranked using their historical Sharpe ratios.
"""

import logging
from pathlib import Path

import pandas as pd


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "processed"

# Risk appetite mapping
RISK_MAPPING = {
    "Low": ["Low"],
    "Moderate": ["Moderate", "Moderately High"],
    "High": ["High", "Very High"],
}


def setup_logging():
    """Configure logging for the recommendation system."""
    log_dir = PROJECT_ROOT / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(
                log_dir / "recommender.log",
                encoding="utf-8",
            ),
            logging.StreamHandler(),
        ],
        force=True,
    )


def recommend_funds(risk_appetite):
    """
    Recommend the top three funds for a selected risk appetite.

    Args:
        risk_appetite: Low, Moderate, or High.

    Returns:
        DataFrame containing the recommended funds,
        or an empty DataFrame if no recommendations are available.
    """
    risk_appetite = risk_appetite.strip().title()

    if risk_appetite not in RISK_MAPPING:
        logging.error("Invalid risk appetite: %s", risk_appetite)
        return pd.DataFrame()

    performance_path = DATA_DIR / "07_scheme_performance.csv"
    master_path = DATA_DIR / "01_fund_master.csv"

    try:
        performance = pd.read_csv(performance_path)
        fund_master = pd.read_csv(master_path)

        required_performance = {
            "amfi_code",
            "risk_grade",
            "sharpe_ratio",
            "return_3yr_pct",
        }

        required_master = {"amfi_code", "scheme_name"}

        if not required_performance.issubset(performance.columns):
            raise ValueError(
                "Performance dataset is missing required columns."
            )

        if not required_master.issubset(fund_master.columns):
            raise ValueError(
                "Fund master dataset is missing required columns."
            )

        # Filter funds by risk appetite
        matching_funds = performance[
            performance["risk_grade"].isin(
                RISK_MAPPING[risk_appetite]
            )
        ].copy()

        if matching_funds.empty:
            logging.warning(
                "No funds found for %s risk appetite.",
                risk_appetite,
            )
            return pd.DataFrame()

        # Add fund names from master dataset
        if "scheme_name" not in matching_funds.columns:
            matching_funds = matching_funds.merge(
                fund_master[["amfi_code", "scheme_name"]],
                on="amfi_code",
                how="left",
            )

        # Convert metrics to numeric
        matching_funds["sharpe_ratio"] = pd.to_numeric(
            matching_funds["sharpe_ratio"],
            errors="coerce",
        )

        matching_funds["return_3yr_pct"] = pd.to_numeric(
            matching_funds["return_3yr_pct"],
            errors="coerce",
        )

        matching_funds = matching_funds.dropna(
            subset=["scheme_name", "sharpe_ratio"]
        )

        if matching_funds.empty:
            logging.warning("No funds have valid Sharpe ratios.")
            return pd.DataFrame()

        # Rank funds by Sharpe ratio
        recommendations = (
            matching_funds
            .sort_values("sharpe_ratio", ascending=False)
            .head(3)
        )

        result = recommendations[
            [
                "scheme_name",
                "risk_grade",
                "sharpe_ratio",
                "return_3yr_pct",
            ]
        ].copy()

        result.columns = [
            "Fund Name",
            "Risk Grade",
            "Sharpe Ratio",
            "3-Year Return (%)",
        ]

        print(
            f"\nTop 3 Fund Recommendations "
            f"for {risk_appetite} Risk Appetite"
        )
        print("=" * 90)
        print(result.to_string(index=False))

        print(
            "\nNote: Recommendations are based on historical "
            "Sharpe ratios."
        )
        print("Past performance does not guarantee future returns.")

        logging.info(
            "Generated %s recommendations for %s risk appetite.",
            len(result),
            risk_appetite,
        )

        return result

    except FileNotFoundError:
        logging.exception("Required dataset file was not found.")
        return pd.DataFrame()

    except Exception:
        logging.exception("Recommendation generation failed.")
        return pd.DataFrame()


def main():
    """Run the interactive fund recommendation system."""
    setup_logging()

    print("=" * 45)
    print("       FUNDSCOPE FUND RECOMMENDER")
    print("=" * 45)

    print("\nSelect Your Risk Appetite:")
    print("1. Low")
    print("2. Moderate")
    print("3. High")

    options = {
        "1": "Low",
        "2": "Moderate",
        "3": "High",
    }

    choice = input("\nEnter your choice (1/2/3): ").strip()

    if choice in options:
        recommend_funds(options[choice])
    else:
        logging.error("Invalid choice. Please select 1, 2, or 3.")


if __name__ == "__main__":
    main()
