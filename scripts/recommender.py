
import pandas as pd
from pathlib import Path

# Locate processed dataset
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "processed"

# Risk appetite mapping
RISK_MAPPING = {
    "Low": ["Low"],
    "Moderate": ["Moderate", "Moderately High"],
    "High": ["High", "Very High"]
}


def recommend_funds(risk_appetite):

    risk_appetite = risk_appetite.strip().title()

    if risk_appetite not in RISK_MAPPING:
        print("Invalid risk appetite!")
        print("Choose Low, Moderate, or High.")
        return

    # Load performance and fund details
    performance = pd.read_csv(
        DATA_PATH / "07_scheme_performance.csv"
    )

    fund_master = pd.read_csv(
        DATA_PATH / "01_fund_master.csv"
    )

    # Filter based on selected risk appetite
    matching_funds = performance[
        performance["risk_grade"].isin(
            RISK_MAPPING[risk_appetite]
        )
    ].copy()

    # Add fund details only if scheme_name is missing
    if "scheme_name" not in matching_funds.columns:
        matching_funds = matching_funds.merge(
            fund_master[["amfi_code", "scheme_name"]],
            on="amfi_code",
            how="left"
        )

    # Rank by Sharpe ratio
    recommendations = (
        matching_funds
        .sort_values("sharpe_ratio", ascending=False)
        .head(3)
    )

    # Display recommendation table
    result = recommendations[
        [
            "scheme_name",
            "risk_grade",
            "sharpe_ratio",
            "return_3yr_pct"
        ]
    ].copy()

    result.columns = [
        "Fund Name",
        "Risk Grade",
        "Sharpe Ratio",
        "3-Year Return (%)"
    ]

    print(f"\nTop 3 Fund Recommendations for {risk_appetite} Risk Appetite")
    print("=" * 90)

    print(result.to_string(index=False))

    print("\nNote: Recommendations are based on historical Sharpe ratios.")
    print("Past performance does not guarantee future returns.")


if __name__ == "__main__":

    print("===================================")
    print("     FUNDSCOPE FUND RECOMMENDER")
    print("===================================")

    print("\nSelect Your Risk Appetite:")
    print("1. Low")
    print("2. Moderate")
    print("3. High")

    choice = input("\nEnter your choice (1/2/3): ").strip()

    options = {
        "1": "Low",
        "2": "Moderate",
        "3": "High"
    }

    if choice in options:
        recommend_funds(options[choice])
    else:
        print("Invalid choice! Please select 1, 2, or 3.")
