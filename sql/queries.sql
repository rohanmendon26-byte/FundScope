-- =====================================================
-- BLUESTOCK FINTECH
-- MUTUAL FUND ANALYTICS PLATFORM
-- DAY 2: 10 ANALYTICAL SQL QUERIES
-- =====================================================


-- 1. TOP 5 MUTUAL FUNDS BY AUM
-- Uses scheme-level AUM from fact_performance.

SELECT
    f.scheme_name,
    f.fund_house,
    p.aum_crore
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
ORDER BY p.aum_crore DESC
LIMIT 5;


-- 2. AVERAGE NAV PER MONTH

SELECT
    d.year,
    d.month,
    d.month_name,
    ROUND(AVG(n.nav), 2) AS average_nav
FROM fact_nav n
JOIN dim_date d
    ON n.date = d.date
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;


-- 3. MONTHLY SIP INFLOW AND YEAR-OVER-YEAR GROWTH

SELECT
    month,
    sip_inflow_crore,
    active_sip_accounts_crore,
    new_sip_accounts_lakh,
    yoy_growth_pct
FROM stg_monthly_sip_inflows
ORDER BY month;


-- 4. NUMBER OF TRANSACTIONS BY STATE

SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_transaction_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;


-- 5. FUNDS WITH EXPENSE RATIO BELOW 1%

SELECT
    f.scheme_name,
    f.fund_house,
    p.expense_ratio_pct
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
WHERE p.expense_ratio_pct < 1.0
ORDER BY p.expense_ratio_pct ASC;


-- 6. TOP 5 FUNDS BY 3-YEAR RETURNS

SELECT
    f.scheme_name,
    f.fund_house,
    p.return_3yr_pct
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
ORDER BY p.return_3yr_pct DESC
LIMIT 5;


-- 7. AVERAGE TRANSACTION AMOUNT BY TYPE

SELECT
    transaction_type,
    COUNT(*) AS total_transactions,
    ROUND(AVG(amount_inr), 2) AS average_amount,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount DESC;


-- 8. INVESTOR DISTRIBUTION BY KYC STATUS

SELECT
    kyc_status,
    COUNT(DISTINCT investor_id) AS total_investors
FROM fact_transactions
GROUP BY kyc_status;


-- 9. MONTHLY TRANSACTION VOLUME

SELECT
    d.year,
    d.month,
    d.month_name,
    COUNT(t.transaction_id) AS total_transactions,
    ROUND(SUM(t.amount_inr), 2) AS total_amount
FROM fact_transactions t
JOIN dim_date d
    ON t.transaction_date = d.date
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;


-- 10. TOP 5 FUNDS BY SHARPE RATIO

SELECT
    f.scheme_name,
    f.fund_house,
    p.sharpe_ratio,
    f.risk_grade
FROM fact_performance p
JOIN dim_fund f
    ON p.amfi_code = f.amfi_code
ORDER BY p.sharpe_ratio DESC
LIMIT 5;
