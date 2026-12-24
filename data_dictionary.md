# Mutual Fund Analytics Platform

## Data Dictionary

### Project Overview

This document describes the datasets used in the Bluestock Fintech Mutual Fund Analytics Platform.

The project uses 10 CSV datasets containing mutual fund scheme details, NAV history, AUM, SIP inflows, investor transactions, portfolio holdings and benchmark information.

### Dataset Summary

| Dataset | Rows | Columns |
|---|---:|---:|
| 01_fund_master.csv | 40 | 15 |
| 02_nav_history.csv | 46000 | 3 |
| 03_aum_by_fund_house.csv | 90 | 5 |
| 04_monthly_sip_inflows.csv | 48 | 6 |
| 05_category_inflows.csv | 144 | 3 |
| 06_industry_folio_count.csv | 21 | 6 |
| 07_scheme_performance.csv | 40 | 19 |
| 08_investor_transactions.csv | 32778 | 13 |
| 09_portfolio_holdings.csv | 322 | 8 |
| 10_benchmark_indices.csv | 8050 | 3 |

## 01_fund_master.csv

**Description:** Contains mutual fund scheme details such as AMC, category, plan, benchmark and expense ratio.

**Rows:** 40

**Columns:** 15

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | int64 | Unique AMFI identifier assigned to a mutual fund scheme. |
| fund_house | object | Asset Management Company (AMC) managing the fund. |
| scheme_name | object | Official name of the mutual fund scheme. |
| category | object | Dataset attribute representing category. |
| sub_category | object | Dataset attribute representing sub category. |
| plan | object | Dataset attribute representing plan. |
| launch_date | object | Dataset attribute representing launch date. |
| benchmark | object | Index used to compare fund performance. |
| expense_ratio_pct | float64 | Annual fund operating expense as a percentage of assets. |
| exit_load_pct | float64 | Dataset attribute representing exit load pct. |
| min_sip_amount | int64 | Dataset attribute representing min sip amount. |
| min_lumpsum_amount | int64 | Dataset attribute representing min lumpsum amount. |
| fund_manager | object | Dataset attribute representing fund manager. |
| risk_category | object | Risk classification of the mutual fund scheme. |
| sebi_category_code | object | Dataset attribute representing sebi category code. |

**Missing values:** 0

**Duplicate rows:** 0


## 02_nav_history.csv

**Description:** Contains historical Net Asset Value (NAV) records for mutual fund schemes.

**Rows:** 46000

**Columns:** 3

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | int64 | Unique AMFI identifier assigned to a mutual fund scheme. |
| date | object | Date associated with the recorded data. |
| nav | float64 | Net Asset Value per unit of a mutual fund. |

**Missing values:** 0

**Duplicate rows:** 0


## 03_aum_by_fund_house.csv

**Description:** Contains Assets Under Management (AUM) information for each fund house over time.

**Rows:** 90

**Columns:** 5

| Column | Data Type | Business Definition |
|---|---|---|
| date | object | Date associated with the recorded data. |
| fund_house | object | Asset Management Company (AMC) managing the fund. |
| aum_lakh_crore | float64 | Assets Under Management expressed in lakh crore rupees. |
| aum_crore | int64 | Assets Under Management expressed in crore rupees. |
| num_schemes | int64 | Dataset attribute representing num schemes. |

**Missing values:** 0

**Duplicate rows:** 0


## 04_monthly_sip_inflows.csv

**Description:** Contains monthly Systematic Investment Plan (SIP) inflow and account statistics.

**Rows:** 48

**Columns:** 6

| Column | Data Type | Business Definition |
|---|---|---|
| month | object | Dataset attribute representing month. |
| sip_inflow_crore | int64 | Monthly SIP investment inflow in crore rupees. |
| active_sip_accounts_crore | float64 | Dataset attribute representing active sip accounts crore. |
| new_sip_accounts_lakh | float64 | Dataset attribute representing new sip accounts lakh. |
| sip_aum_lakh_crore | float64 | Dataset attribute representing sip aum lakh crore. |
| yoy_growth_pct | float64 | Year-over-year growth rate expressed as a percentage. |

**Missing values:** 12

**Duplicate rows:** 0


## 05_category_inflows.csv

**Description:** Contains monthly net investment inflows grouped by mutual fund category.

**Rows:** 144

**Columns:** 3

| Column | Data Type | Business Definition |
|---|---|---|
| month | object | Dataset attribute representing month. |
| category | object | Dataset attribute representing category. |
| net_inflow_crore | float64 | Net investment inflow in crore rupees. |

**Missing values:** 0

**Duplicate rows:** 0


## 06_industry_folio_count.csv

**Description:** Contains industry-wide mutual fund folio statistics by month and category.

**Rows:** 21

**Columns:** 6

| Column | Data Type | Business Definition |
|---|---|---|
| month | object | Dataset attribute representing month. |
| total_folios_crore | float64 | Dataset attribute representing total folios crore. |
| equity_folios_crore | float64 | Dataset attribute representing equity folios crore. |
| debt_folios_crore | float64 | Dataset attribute representing debt folios crore. |
| hybrid_folios_crore | float64 | Dataset attribute representing hybrid folios crore. |
| others_folios_crore | float64 | Dataset attribute representing others folios crore. |

**Missing values:** 0

**Duplicate rows:** 0


## 07_scheme_performance.csv

**Description:** Contains mutual fund returns, risk metrics, expense ratios and performance indicators.

**Rows:** 40

**Columns:** 19

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | int64 | Unique AMFI identifier assigned to a mutual fund scheme. |
| scheme_name | object | Official name of the mutual fund scheme. |
| fund_house | object | Asset Management Company (AMC) managing the fund. |
| category | object | Dataset attribute representing category. |
| plan | object | Dataset attribute representing plan. |
| return_1yr_pct | float64 | Fund return over one year, expressed as a percentage. |
| return_3yr_pct | float64 | Fund return over three years, expressed as a percentage. |
| return_5yr_pct | float64 | Fund return over five years, expressed as a percentage. |
| benchmark_3yr_pct | float64 | Benchmark return over three years. |
| alpha | float64 | Excess return relative to the benchmark, as defined by the source. |
| beta | float64 | Measure of fund sensitivity to market movements. |
| sharpe_ratio | float64 | Risk-adjusted return measured using the Sharpe ratio. |
| sortino_ratio | float64 | Risk-adjusted return considering downside volatility. |
| std_dev_ann_pct | float64 | Annualised standard deviation of fund returns. |
| max_drawdown_pct | float64 | Maximum observed peak-to-trough decline, expressed as a percentage. |
| aum_crore | int64 | Assets Under Management expressed in crore rupees. |
| expense_ratio_pct | float64 | Annual fund operating expense as a percentage of assets. |
| morningstar_rating | int64 | Dataset attribute representing morningstar rating. |
| risk_grade | object | Risk grade assigned to the scheme. |

**Missing values:** 0

**Duplicate rows:** 0


## 08_investor_transactions.csv

**Description:** Contains investor transaction records including SIP, Lumpsum and Redemption.

**Rows:** 32778

**Columns:** 13

| Column | Data Type | Business Definition |
|---|---|---|
| investor_id | object | Unique identifier for an investor. |
| transaction_date | object | Date on which an investor transaction occurred. |
| amfi_code | int64 | Unique AMFI identifier assigned to a mutual fund scheme. |
| transaction_type | object | Type of transaction: SIP, Lumpsum or Redemption. |
| amount_inr | int64 | Transaction amount in Indian Rupees. |
| state | object | Indian state associated with the investor. |
| city | object | City associated with the investor. |
| city_tier | object | Dataset attribute representing city tier. |
| age_group | object | Dataset attribute representing age group. |
| gender | object | Dataset attribute representing gender. |
| annual_income_lakh | float64 | Dataset attribute representing annual income lakh. |
| payment_mode | object | Dataset attribute representing payment mode. |
| kyc_status | object | Investor Know Your Customer verification status. |

**Missing values:** 0

**Duplicate rows:** 0


## 09_portfolio_holdings.csv

**Description:** Contains stock-level portfolio holdings, weights and market values for mutual fund schemes.

**Rows:** 322

**Columns:** 8

| Column | Data Type | Business Definition |
|---|---|---|
| amfi_code | int64 | Unique AMFI identifier assigned to a mutual fund scheme. |
| stock_symbol | object | Trading symbol of a portfolio stock. |
| stock_name | object | Name of a stock held in the portfolio. |
| sector | object | Industry sector of a portfolio stock. |
| weight_pct | float64 | Percentage weight of a stock in the portfolio. |
| market_value_cr | float64 | Market value of a holding in crore rupees. |
| current_price_inr | float64 | Dataset attribute representing current price inr. |
| portfolio_date | object | Dataset attribute representing portfolio date. |

**Missing values:** 0

**Duplicate rows:** 0


## 10_benchmark_indices.csv

**Description:** Contains historical closing values of benchmark market indices.

**Rows:** 8050

**Columns:** 3

| Column | Data Type | Business Definition |
|---|---|---|
| date | object | Date associated with the recorded data. |
| index_name | object | Name of the benchmark market index. |
| close_value | float64 | Closing value of a benchmark index. |

**Missing values:** 0

**Duplicate rows:** 0

## Data Sources

- Provided Bluestock Fintech capstone project CSV datasets.
- AMFI / mfapi.in for mutual fund NAV reference and live NAV ingestion.

## Database Information

The project uses SQLite with six main dimension and fact tables:

- dim_fund
- dim_date
- fact_nav
- fact_transactions
- fact_performance
- fact_aum

All 10 source datasets are also retained in separate staging tables.