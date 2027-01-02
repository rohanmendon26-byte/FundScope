"""
FundScope - Performance Metrics Pipeline
---------------------------------------
Recreates the core calculations from Performance_Analytics.ipynb:
daily returns, CAGR, Sharpe, Sortino, Alpha/Beta, maximum drawdown,
fund scorecard, and tracking error.

Run from any working directory:
    python scripts/compute_metrics.py

Expected input files:
    data/processed/01_fund_master.csv
    data/processed/02_nav_history.csv
    data/processed/10_benchmark_indices.csv
"""

from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import linregress
from dateutil.relativedelta import relativedelta


# Resolve project folders from this script's location.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

FUND_MASTER_FILE = PROCESSED_DIR / "01_fund_master.csv"
NAV_FILE = PROCESSED_DIR / "02_nav_history.csv"
BENCHMARK_FILE = PROCESSED_DIR / "10_benchmark_indices.csv"

TRADING_DAYS = 252
RISK_FREE_RATE = 0.065


def load_data():
    """Load and validate the source datasets."""
    for file_path in (FUND_MASTER_FILE, NAV_FILE, BENCHMARK_FILE):
        if not file_path.exists():
            raise FileNotFoundError(f"Required input file not found: {file_path}")

    fund_master = pd.read_csv(FUND_MASTER_FILE)
    nav_df = pd.read_csv(NAV_FILE)
    benchmark_df = pd.read_csv(BENCHMARK_FILE)

    required_fund = {"amfi_code", "scheme_name", "expense_ratio_pct"}
    required_nav = {"amfi_code", "date", "nav"}
    required_benchmark = {"date", "index_name", "close_value"}

    for name, df, required in [
        ("Fund master", fund_master, required_fund),
        ("NAV history", nav_df, required_nav),
        ("Benchmark", benchmark_df, required_benchmark),
    ]:
        missing = required.difference(df.columns)
        if missing:
            raise ValueError(f"{name} dataset is missing columns: {sorted(missing)}")

    nav_df["date"] = pd.to_datetime(
        nav_df["date"], format="mixed", dayfirst=True, errors="coerce"
    )
    benchmark_df["date"] = pd.to_datetime(
        benchmark_df["date"], format="mixed", dayfirst=True, errors="coerce"
    )
    nav_df["nav"] = pd.to_numeric(nav_df["nav"], errors="coerce")
    benchmark_df["close_value"] = pd.to_numeric(
        benchmark_df["close_value"], errors="coerce"
    )

    nav_df = nav_df.dropna(subset=["amfi_code", "date", "nav"])
    nav_df = nav_df[nav_df["nav"] > 0].copy()
    benchmark_df = benchmark_df.dropna(
        subset=["date", "index_name", "close_value"]
    )
    benchmark_df = benchmark_df[benchmark_df["close_value"] > 0].copy()

    nav_df = nav_df.sort_values(["amfi_code", "date"]).copy()
    nav_df["daily_return"] = nav_df.groupby("amfi_code")["nav"].pct_change()

    return fund_master, nav_df, benchmark_df


def calculate_cagr(nav_df, fund_master):
    results = []
    for code, group in nav_df.groupby("amfi_code"):
        group = group.sort_values("date")
        end_row = group.iloc[-1]
        end_date, end_nav = end_row["date"], end_row["nav"]

        result = {
            "amfi_code": code,
            "latest_date": end_date,
            "latest_nav": end_nav,
        }

        for years in (1, 3, 5):
            target_date = end_date - relativedelta(years=years)
            past_data = group[group["date"] <= target_date]

            if past_data.empty:
                cagr = np.nan
            else:
                start_row = past_data.iloc[-1]
                actual_years = (end_date - start_row["date"]).days / 365.25
                if start_row["nav"] <= 0 or actual_years <= 0:
                    cagr = np.nan
                else:
                    cagr = (end_nav / start_row["nav"]) ** (1 / actual_years) - 1

            result[f"cagr_{years}yr_pct"] = cagr * 100 if pd.notna(cagr) else np.nan

        results.append(result)

    cagr_df = pd.DataFrame(results).merge(
        fund_master[["amfi_code", "scheme_name"]],
        on="amfi_code",
        how="left",
    )
    return cagr_df[
        ["amfi_code", "scheme_name", "latest_date", "latest_nav",
         "cagr_1yr_pct", "cagr_3yr_pct", "cagr_5yr_pct"]
    ]



def calculate_sharpe_sortino(nav_df, fund_master):
    """Calculate annualized Sharpe and Sortino ratios for each fund."""

    daily_rf = RISK_FREE_RATE / TRADING_DAYS
    sharpe_results = []
    sortino_results = []

    for code, group in nav_df.groupby("amfi_code"):
        returns = group["daily_return"].dropna()

        avg_return = returns.mean()
        daily_std = returns.std()

        # Sharpe ratio
        sharpe = (
            ((avg_return - daily_rf) / daily_std) * np.sqrt(TRADING_DAYS)
            if pd.notna(daily_std) and daily_std != 0
            else np.nan
        )

        sharpe_results.append({
            "amfi_code": code,
            "average_daily_return": avg_return,
            "daily_std": daily_std,
            "sharpe_ratio": sharpe
        })

        # Sortino ratio using downside deviation across all observations.
        excess_returns = returns - daily_rf

        downside_deviation = np.sqrt(
            np.mean(np.square(np.minimum(excess_returns, 0)))
        )

        sortino = (
            ((avg_return - daily_rf) / downside_deviation)
            * np.sqrt(TRADING_DAYS)
            if pd.notna(downside_deviation) and downside_deviation > 0
            else np.nan
        )

        sortino_results.append({
            "amfi_code": code,
            "average_daily_return": avg_return,
            "downside_std": downside_deviation,
            "sortino_ratio": sortino
        })

    sharpe_df = pd.DataFrame(sharpe_results).merge(
        fund_master[["amfi_code", "scheme_name"]],
        on="amfi_code",
        how="left"
    )

    sharpe_df["sharpe_rank"] = sharpe_df["sharpe_ratio"].rank(
        ascending=False,
        method="min"
    )

    sharpe_df = sharpe_df.sort_values("sharpe_rank")

    sortino_df = pd.DataFrame(sortino_results).merge(
        fund_master[["amfi_code", "scheme_name"]],
        on="amfi_code",
        how="left"
    )

    sortino_df["sortino_rank"] = sortino_df["sortino_ratio"].rank(
        ascending=False,
        method="min"
    )

    sortino_df = sortino_df.sort_values("sortino_rank")

    return sharpe_df, sortino_df



def calculate_alpha_beta(nav_df, benchmark_df, fund_master):
    nifty100 = benchmark_df[
        benchmark_df["index_name"] == "NIFTY100"
    ].sort_values("date").copy()
    nifty100["benchmark_return"] = nifty100["close_value"].pct_change()
    nifty100 = nifty100[["date", "benchmark_return"]]

    results = []
    for code, group in nav_df.groupby("amfi_code"):
        merged = pd.merge(
            group[["date", "daily_return"]],
            nifty100,
            on="date",
            how="inner",
        ).dropna()

        if len(merged) < 2 or merged["benchmark_return"].nunique() < 2:
            alpha, beta, r_squared = np.nan, np.nan, np.nan
        else:
            regression = linregress(
                merged["benchmark_return"], merged["daily_return"]
            )
            beta = regression.slope
            alpha = regression.intercept * TRADING_DAYS * 100
            r_squared = regression.rvalue ** 2

        results.append({
            "amfi_code": code,
            "alpha_pct": alpha,
            "beta": beta,
            "r_squared": r_squared,
            "observations": len(merged),
        })

    alpha_beta_df = pd.DataFrame(results).merge(
        fund_master[["amfi_code", "scheme_name"]], on="amfi_code", how="left"
    )
    return alpha_beta_df[
        ["amfi_code", "scheme_name", "alpha_pct", "beta", "r_squared", "observations"]
    ].sort_values("alpha_pct", ascending=False)


def calculate_drawdown(nav_df, fund_master):
    results = []
    for code, group in nav_df.groupby("amfi_code"):
        group = group.sort_values("date").copy()
        group["running_max"] = group["nav"].cummax()
        group["drawdown"] = group["nav"] / group["running_max"] - 1

        worst_idx = group["drawdown"].idxmin()
        worst_row = group.loc[worst_idx]
        peak_rows = group[
            (group["date"] <= worst_row["date"])
            & (group["nav"] == worst_row["running_max"])
        ]
        peak_date = peak_rows.iloc[-1]["date"]

        results.append({
            "amfi_code": code,
            "max_drawdown_pct": worst_row["drawdown"] * 100,
            "peak_date": peak_date,
            "trough_date": worst_row["date"],
        })

    drawdown_df = pd.DataFrame(results).merge(
        fund_master[["amfi_code", "scheme_name"]], on="amfi_code", how="left"
    )
    return drawdown_df[
        ["amfi_code", "scheme_name", "max_drawdown_pct", "peak_date", "trough_date"]
    ].sort_values("max_drawdown_pct")


def calculate_scorecard(cagr_df, sharpe_df, alpha_beta_df, drawdown_df, fund_master):
    scorecard_df = cagr_df[["amfi_code", "cagr_3yr_pct"]].copy()
    scorecard_df = scorecard_df.merge(
        sharpe_df[["amfi_code", "sharpe_ratio"]], on="amfi_code", how="left"
    )
    scorecard_df = scorecard_df.merge(
        alpha_beta_df[["amfi_code", "alpha_pct"]], on="amfi_code", how="left"
    )
    scorecard_df = scorecard_df.merge(
        drawdown_df[["amfi_code", "max_drawdown_pct"]], on="amfi_code", how="left"
    )
    scorecard_df = scorecard_df.merge(
        fund_master[["amfi_code", "scheme_name", "expense_ratio_pct"]],
        on="amfi_code",
        how="left",
    )

    scorecard_df["return_rank"] = scorecard_df["cagr_3yr_pct"].rank(
        ascending=False, method="min"
    )
    scorecard_df["sharpe_rank"] = scorecard_df["sharpe_ratio"].rank(
        ascending=False, method="min"
    )
    scorecard_df["alpha_rank"] = scorecard_df["alpha_pct"].rank(
        ascending=False, method="min"
    )
    scorecard_df["expense_rank"] = scorecard_df["expense_ratio_pct"].rank(
        ascending=True, method="min"
    )
    scorecard_df["drawdown_rank"] = scorecard_df["max_drawdown_pct"].rank(
        ascending=False, method="min"
    )

    n = len(scorecard_df)
    if n > 1:
        rank_score_columns = [
            ("return_rank", "return_score"),
            ("sharpe_rank", "sharpe_score"),
            ("alpha_rank", "alpha_score"),
            ("expense_rank", "expense_score"),
            ("drawdown_rank", "drawdown_score"),
        ]
        for rank_col, score_col in rank_score_columns:
            scorecard_df[score_col] = ((n - scorecard_df[rank_col]) / (n - 1)) * 100
    else:
        for score_col in (
            "return_score", "sharpe_score", "alpha_score",
            "expense_score", "drawdown_score"
        ):
            scorecard_df[score_col] = np.nan

    scorecard_df["fund_score"] = (
        0.30 * scorecard_df["return_score"]
        + 0.25 * scorecard_df["sharpe_score"]
        + 0.20 * scorecard_df["alpha_score"]
        + 0.15 * scorecard_df["expense_score"]
        + 0.10 * scorecard_df["drawdown_score"]
    )
    scorecard_df = scorecard_df.sort_values("fund_score", ascending=False)
    scorecard_df["overall_rank"] = range(1, len(scorecard_df) + 1)
    return scorecard_df


def calculate_tracking_error(nav_df, benchmark_df, scorecard_df, fund_master):
    benchmark_df = benchmark_df.sort_values(["index_name", "date"]).copy()
    benchmark_df["benchmark_return"] = benchmark_df.groupby(
        "index_name"
    )["close_value"].pct_change()

    top5_codes = scorecard_df.head(5)["amfi_code"].tolist()
    results = []

    for code in top5_codes:
        fund_data = nav_df.loc[
            nav_df["amfi_code"] == code, ["date", "daily_return"]
        ].copy()
        scheme_rows = fund_master.loc[
            fund_master["amfi_code"] == code, "scheme_name"
        ]
        scheme_name = scheme_rows.iloc[0] if not scheme_rows.empty else str(code)

        for index_name in ("NIFTY50", "NIFTY100"):
            index_data = benchmark_df.loc[
                benchmark_df["index_name"] == index_name,
                ["date", "benchmark_return"],
            ]
            merged = pd.merge(
                fund_data, index_data, on="date", how="inner"
            ).dropna()

            tracking_error = (
                (merged["daily_return"] - merged["benchmark_return"]).std()
                * np.sqrt(TRADING_DAYS) * 100
                if len(merged) > 1 else np.nan
            )
            results.append({
                "scheme_name": scheme_name,
                "benchmark": index_name,
                "tracking_error_pct": tracking_error,
                "observations": len(merged),
            })

    return pd.DataFrame(results)


def main():
    print("=" * 65)
    print("FUNDSCOPE - PERFORMANCE METRICS PIPELINE")
    print("=" * 65)

    fund_master, nav_df, benchmark_df = load_data()
    print(f"Loaded {len(fund_master)} fund records and {len(nav_df)} NAV records.")

    cagr_df = calculate_cagr(nav_df, fund_master)
    sharpe_df, sortino_df = calculate_sharpe_sortino(nav_df, fund_master)
    alpha_beta_df = calculate_alpha_beta(nav_df, benchmark_df, fund_master)
    drawdown_df = calculate_drawdown(nav_df, fund_master)
    scorecard_df = calculate_scorecard(
        cagr_df, sharpe_df, alpha_beta_df, drawdown_df, fund_master
    )
    tracking_error_df = calculate_tracking_error(
        nav_df, benchmark_df, scorecard_df, fund_master
    )

    outputs = {
        "nav_daily_returns.csv": nav_df,
        "fund_cagr_comparison.csv": cagr_df,
        "sharpe_ratio.csv": sharpe_df,
        "sortino_ratio.csv": sortino_df,
        "alpha_beta.csv": alpha_beta_df,
        "max_drawdown.csv": drawdown_df,
        "fund_scorecard.csv": scorecard_df,
        "tracking_error.csv": tracking_error_df,
    }

    for filename, dataframe in outputs.items():
        output_path = PROCESSED_DIR / filename
        dataframe.to_csv(output_path, index=False)
        print(f"Saved: {output_path.name} ({len(dataframe)} rows)")

    print("\nPerformance metrics pipeline completed successfully.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        raise SystemExit(f"\nPipeline failed: {exc}") from exc
