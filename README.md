# 📊 FundScope – Mutual Fund Analytics Platform

<p align="center">
  <strong>Turning Mutual Fund Data into Meaningful Investment Insights</strong>
</p>

<p align="center">
  A comprehensive data analytics platform that transforms mutual fund data into actionable insights through ETL automation, financial analytics, advanced risk metrics, and interactive Power BI dashboards.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/SQL-SQLite-003B57?logo=sqlite&logoColor=white" />
  <img src="https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi&logoColor=black" />
  <img src="https://img.shields.io/badge/Status-Completed-success" />
  <img src="https://img.shields.io/badge/Project-Data%20Analytics-orange" />
</p>

---

## 🌟 Overview

**FundScope** is an end-to-end Mutual Fund Analytics Platform developed to analyze mutual fund performance, understand investor behavior, evaluate market trends, and assess investment risks.

The project integrates data from AMFI India and MFAPI, processes multiple datasets through an automated ETL pipeline, stores structured information in a SQLite database, and applies financial analytics to generate meaningful insights.

An interactive **Power BI dashboard** presents the findings through visualizations, KPIs, and dynamic filters.

## 🎯 Project Objectives

- Automate mutual fund data extraction, transformation, and loading.
- Build a structured relational database for financial datasets.
- Analyze mutual fund performance using financial indicators.
- Evaluate investment risks and benchmark performance.
- Understand investor transactions and SIP trends.
- Develop a risk-based mutual fund recommendation system.
- Present analytical insights through interactive dashboards.

## ✨ Key Features

### 🔄 Automated ETL Pipeline
- Extracts data from multiple CSV datasets.
- Validates required columns and data types.
- Handles missing values and duplicate records.
- Performs date and numeric conversions.
- Generates validation reports and execution logs.

### 📈 Mutual Fund Performance Analytics
- Daily NAV returns
- 1-year and 3-year CAGR analysis
- Sharpe Ratio
- Sortino Ratio
- Alpha and Beta
- Maximum Drawdown
- Tracking Error
- Fund Performance Scorecard

### 🧠 Advanced Analytics
- Value at Risk (VaR)
- Conditional Value at Risk (CVaR)
- Rolling Sharpe Ratio
- SIP Continuity Analysis
- Investor Cohort Analysis
- Fund House Concentration (HHI)
- Risk-based Fund Recommendation System

### 📊 Interactive Power BI Dashboard

The dashboard contains four analytical pages:

| Dashboard Page | Key Insights |
|---|---|
| Industry Overview | AUM trends, SIP inflows, folio count and AMC comparison |
| Fund Performance | Returns, risk metrics, fund rankings and NAV trends |
| Investor Analytics | Transaction patterns, investor demographics and geographical distribution |
| SIP & Market Trends | Monthly SIP trends, category inflows and benchmark movements |

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Financial Analytics | SciPy |
| Database | SQLite |
| Dashboard | Microsoft Power BI |
| Data Sources | AMFI India, MFAPI |
| Development Tools | Jupyter Notebook, VS Code, Git, GitHub |

## 🏗️ Project Architecture

```text
          DATA SOURCES
        AMFI India | MFAPI
                |
                ▼
          DATA INGESTION
       CSV Files | API Fetch
                |
                ▼
          ETL PIPELINE
    Extract → Transform → Load
                |
                ▼
        DATA VALIDATION
      Cleaning | Quality Checks
                |
                ▼
          SQLITE DATABASE
       Structured Data Storage
                |
                ▼
        DATA ANALYTICS
    EDA | Performance | Risk
                |
                ▼
       ADVANCED ANALYTICS
     VaR | CVaR | Recommender
                |
                ▼
       POWER BI DASHBOARD
                |
                ▼
       ACTIONABLE INSIGHTS
```

## 📁 Project Structure

```text
FundScope/
│
├── data/
│   ├── raw/                    # Original datasets
│   ├── processed/              # Cleaned datasets and analytics outputs
│   └── db/                     # SQLite database
│
├── notebooks/
│   ├── EDA_Analysis.ipynb
│   ├── Performance_Analytics.ipynb
│   └── Advanced_Analytics.ipynb
│
├── scripts/
│   ├── etl_pipeline.py
│   ├── compute_metrics.py
│   ├── live_nav_fetch.py
│   └── recommender.py
│
├── sql/                        # SQL schema and analytical queries
│
├── dashboard/                  # Power BI dashboard files
│
├── reports/
│   ├── eda_charts/
│   ├── advanced_analytics/
│   └── dashboard_screenshots/
│
├── logs/
│   └── etl_pipeline.log
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/rohanmendon26-byte/FundScope.git
```

### 2. Navigate to the Project

```bash
cd FundScope
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows**
```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the ETL Pipeline

```bash
python scripts/etl_pipeline.py
```

The pipeline processes the configured raw datasets and generates a validation report at:

`data/processed/etl_validation_report.csv`

Execution logs are stored in:

`logs/etl_pipeline.log`

### 6. Run Performance Metrics

```bash
python scripts/compute_metrics.py
```

### 7. Run the Fund Recommender

```bash
python scripts/recommender.py
```

## 📊 Dataset Overview

The project uses multiple datasets covering mutual fund schemes, NAV history, market activity, and investor behavior.

| Dataset | Records |
|---|---:|
| Fund Master | 40 |
| NAV History | 46,000 |
| AUM by Fund House | 90 |
| Monthly SIP Inflows | 48 |
| Category Inflows | 144 |
| Industry Folio Count | 21 |
| Scheme Performance | 40 |
| Investor Transactions | 32,778 |
| Portfolio Holdings | 322 |
| Benchmark Indices | 8,050 |

*Record counts represent the project dataset used during analysis.*

## 📌 Key Analytical Highlights

- Analyzed 40 mutual fund schemes.
- Processed 46,000 NAV records.
- Analyzed more than 32,000 investor transactions.
- Evaluated fund performance using multiple financial indicators.
- Implemented risk-based fund recommendations.
- Developed four interactive Power BI dashboard pages.
- Automated processing and validation of all 10 primary datasets.

## 📷 Dashboard Preview

The project dashboard contains four pages:

1. Industry Overview
2. Fund Performance
3. Investor Analytics
4. SIP & Market Trends

Dashboard screenshots are available in:

`reports/dashboard_screenshots/`

## ⚠️ Limitations

- The analysis covers a selected set of mutual fund schemes and is not a complete representation of the entire Indian mutual fund industry.
- Historical performance does not guarantee future returns.
- Some advanced metrics depend on the available historical data.
- The recommendation system is an analytical demonstration and should not be treated as personalized financial advice.

## 🔮 Future Enhancements

- Integrate real-time mutual fund data updates.
- Develop a Streamlit-based interactive analytics application.
- Implement portfolio optimization using Modern Portfolio Theory.
- Add Monte Carlo simulations for investment risk analysis.
- Automate scheduled ETL execution and reporting.
- Expand the fund recommendation engine with additional investor suitability parameters.

## 👨‍💻 Author

**Rohan Mendon**

Computer Science and Engineering Student

- GitHub: [@rohanmendon26-byte](https://github.com/rohanmendon26-byte)
- Project: [FundScope – Mutual Fund Analytics Platform](https://github.com/rohanmendon26-byte/FundScope)

## 🙏 Acknowledgements

- **Bluestock Fintech** – Internship and capstone project opportunity.
- **AMFI India** – Mutual fund industry data.
- **MFAPI** – Mutual fund NAV data.

---

<p align="center">
  <strong>FundScope – Explore Data. Understand Risk. Discover Insights.</strong>
</p>

<p align="center">
  ⭐ If you find this project interesting, consider giving the repository a star!
</p>
