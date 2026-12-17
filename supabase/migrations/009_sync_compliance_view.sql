-- 009_sync_compliance_view.sql
-- Align analytics.v_portfolio_compliance thresholds and satellite scope (including BANK) with Python NavCalculator.

CREATE OR REPLACE VIEW analytics.v_portfolio_compliance AS
WITH latest_nav AS (
    SELECT
        nav_date,
        cash_balance,
        equity_value,
        total_nav,
        margin_debt,
        equity_ratio
    FROM public.portfolio_daily_nav
    ORDER BY nav_date DESC
    LIMIT 1
),
latest_regime AS (
    SELECT
        week_id,
        as_of_date,
        regime,
        max_margin_allowed
    FROM public.market_regime_weekly
    ORDER BY as_of_date DESC
    LIMIT 1
),
holdings_classified AS (
    SELECT
        h.symbol,
        h.market_value,
        CASE
            WHEN w.group_type IS NOT NULL THEN w.group_type
            WHEN h.symbol = 'FUEVFVND' THEN 'CORE'
            ELSE 'SATELLITE'
        END AS group_type
    FROM analytics.v_current_holdings h
    LEFT JOIN public.watchlist w ON w.symbol = h.symbol AND w.is_active = TRUE
),
agg AS (
    SELECT
        COALESCE(SUM(CASE WHEN group_type = 'CORE' THEN market_value ELSE 0 END), 0) AS core_value,
        COALESCE(SUM(CASE WHEN group_type = 'BANK' THEN market_value ELSE 0 END), 0) AS bank_value,
        COALESCE(SUM(CASE WHEN group_type IN ('BANK', 'SATELLITE') THEN market_value ELSE 0 END), 0) AS satellite_value,
        COALESCE(MAX(CASE WHEN group_type IN ('BANK', 'SATELLITE') THEN market_value ELSE 0 END), 0) AS max_satellite_value,
        COALESCE(SUM(market_value), 0) AS total_holdings_value
    FROM holdings_classified
),
calc AS (
    SELECT
        ln.nav_date,
        COALESCE(ln.total_nav, a.total_holdings_value) AS total_nav,
        COALESCE(ln.margin_debt, 0) AS margin_debt,
        ln.equity_ratio,
        lr.week_id AS regime_week_id,
        lr.regime AS current_regime,
        ROUND(COALESCE(lr.max_margin_allowed, 0) * 100.0, 2) AS max_margin_allowed_pct,
        ROUND((a.core_value / NULLIF(COALESCE(ln.total_nav, a.total_holdings_value), 0)) * 100.0, 2) AS core_pct,
        ROUND((a.bank_value / NULLIF(COALESCE(ln.total_nav, a.total_holdings_value), 0)) * 100.0, 2) AS bank_pct,
        ROUND((a.satellite_value / NULLIF(COALESCE(ln.total_nav, a.total_holdings_value), 0)) * 100.0, 2) AS satellite_pct,
        ROUND((a.max_satellite_value / NULLIF(COALESCE(ln.total_nav, a.total_holdings_value), 0)) * 100.0, 2) AS max_single_satellite_pct,
        ROUND((COALESCE(ln.margin_debt, 0) / NULLIF(ln.total_nav, 0)) * 100.0, 2) AS margin_pct
    FROM agg a
    LEFT JOIN latest_nav ln ON TRUE
    LEFT JOIN latest_regime lr ON TRUE
)
SELECT
    c.*,
    (
        ABS(COALESCE(c.core_pct, 0) - 40.0) >= 5.0
        OR (c.current_regime = 'RISK_OFF' AND COALESCE(c.bank_pct, 0) > 0)
        OR (COALESCE(c.current_regime, 'NEUTRAL') <> 'RISK_OFF' AND (COALESCE(c.bank_pct, 0) <= 15.0 OR COALESCE(c.bank_pct, 0) >= 35.0))
        OR COALESCE(c.max_single_satellite_pct, 0) > 10.0
        OR COALESCE(c.margin_pct, 0) > COALESCE(c.max_margin_allowed_pct, 0)
    ) AS rebalance_needed
FROM calc c;
