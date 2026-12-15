-- 006_neo_fund_layer1.sql
-- Neo-Fund Layer 1 schema: watchlist, weekly market regime, volume profile, margin NAV columns, and compliance view

-- 1. Watchlist (allowed trading universe with group classification)
CREATE TABLE IF NOT EXISTS public.watchlist (
    symbol TEXT PRIMARY KEY REFERENCES public.market_tickers(symbol) ON DELETE CASCADE,
    group_type TEXT NOT NULL CHECK (group_type IN ('CORE', 'BANK', 'SATELLITE')),
    thesis_path TEXT,
    last_quarterly_review DATE,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

-- 2. Weekly Market Regime (VNINDEX / VN30 VSA & breadth classification)
CREATE TABLE IF NOT EXISTS public.market_regime_weekly (
    week_id TEXT PRIMARY KEY,
    as_of_date DATE NOT NULL,
    regime TEXT NOT NULL CHECK (regime IN ('RISK_ON', 'NEUTRAL', 'RISK_OFF')),
    vnindex_close NUMERIC(18, 4),
    vn30_close NUMERIC(18, 4),
    distribution_days INT NOT NULL DEFAULT 0,
    breadth_pct_above_ma50 NUMERIC(8, 4),
    vsa_signals JSONB,
    max_margin_allowed NUMERIC(6, 4) NOT NULL DEFAULT 0,
    notes TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_market_regime_weekly_date
    ON public.market_regime_weekly (as_of_date DESC);

-- 3. Stock Volume Profile (POC, VAH, VAL, HVN/LVN zones)
CREATE TABLE IF NOT EXISTS public.stock_volume_profile (
    symbol TEXT NOT NULL REFERENCES public.market_tickers(symbol) ON DELETE CASCADE,
    as_of_date DATE NOT NULL,
    lookback_days INT NOT NULL CHECK (lookback_days > 0),
    poc NUMERIC(18, 4) NOT NULL,
    vah NUMERIC(18, 4) NOT NULL,
    val NUMERIC(18, 4) NOT NULL,
    hvn_zones JSONB,
    lvn_zones JSONB,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    PRIMARY KEY (symbol, as_of_date, lookback_days)
);

CREATE INDEX IF NOT EXISTS idx_stock_volume_profile_symbol_date
    ON public.stock_volume_profile (symbol, as_of_date DESC);

-- 4. Margin & benchmark columns on portfolio_daily_nav
ALTER TABLE public.portfolio_daily_nav
    ADD COLUMN IF NOT EXISTS margin_debt NUMERIC(20, 2) NOT NULL DEFAULT 0,
    ADD COLUMN IF NOT EXISTS daily_margin_interest NUMERIC(20, 2) NOT NULL DEFAULT 0,
    ADD COLUMN IF NOT EXISTS equity_ratio NUMERIC(10, 6),
    ADD COLUMN IF NOT EXISTS benchmark_vnindex_return NUMERIC(14, 8);

-- 5. Enable Row Level Security on new public tables (matching 003_enable_rls.sql)
ALTER TABLE public.watchlist ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.market_regime_weekly ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.stock_volume_profile ENABLE ROW LEVEL SECURITY;

-- 6. Portfolio Compliance Analytics View
CREATE SCHEMA IF NOT EXISTS analytics;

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
        COALESCE(SUM(CASE WHEN group_type = 'SATELLITE' THEN market_value ELSE 0 END), 0) AS satellite_value,
        COALESCE(MAX(CASE WHEN group_type = 'SATELLITE' THEN market_value ELSE 0 END), 0) AS max_satellite_value,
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
        OR (COALESCE(c.current_regime, 'NEUTRAL') <> 'RISK_OFF' AND (COALESCE(c.bank_pct, 0) < 15.0 OR COALESCE(c.bank_pct, 0) > 35.0))
        OR COALESCE(c.max_single_satellite_pct, 0) > 10.0
        OR COALESCE(c.margin_pct, 0) > COALESCE(c.max_margin_allowed_pct, 0)
    ) AS rebalance_needed
FROM calc c;
