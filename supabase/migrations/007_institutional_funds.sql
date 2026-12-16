-- 007_institutional_funds.sql
-- Institutional equity funds and their stock holdings from Vietcap IQ

-- 1. Institutional Funds master table
CREATE TABLE IF NOT EXISTS public.institutional_funds (
    fund_code TEXT PRIMARY KEY,
    organ_code TEXT,
    fund_name TEXT,
    fund_name_en TEXT,
    fund_type TEXT,
    fund_structure TEXT,
    management_company TEXT,
    nav_per_unit NUMERIC(18, 4),
    total_nav NUMERIC(22, 2),
    as_of_date DATE,
    raw_json JSONB,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_institutional_funds_structure
    ON public.institutional_funds (fund_structure);

-- 2. Fund Holdings table (historical & latest snapshots per fund and symbol)
CREATE TABLE IF NOT EXISTS public.fund_holdings (
    fund_code TEXT NOT NULL REFERENCES public.institutional_funds(fund_code) ON DELETE CASCADE,
    symbol TEXT NOT NULL,
    report_date DATE NOT NULL,
    weight_pct NUMERIC(10, 4),
    shares_held NUMERIC(20, 2),
    market_value NUMERIC(22, 2),
    change_shares NUMERIC(20, 2),
    change_weight_pct NUMERIC(10, 4),
    market_price NUMERIC(18, 4),
    icb_code TEXT,
    raw_json JSONB,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    PRIMARY KEY (fund_code, symbol, report_date)
);

CREATE INDEX IF NOT EXISTS idx_fund_holdings_symbol_date
    ON public.fund_holdings (symbol, report_date DESC);

CREATE INDEX IF NOT EXISTS idx_fund_holdings_fund_date
    ON public.fund_holdings (fund_code, report_date DESC);

-- 3. Enable Row Level Security (matching 003_enable_rls.sql & 006_neo_fund_layer1.sql)
ALTER TABLE public.institutional_funds ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.fund_holdings ENABLE ROW LEVEL SECURITY;

-- 4. Analytics Views for Watchlist screening and Power BI
CREATE SCHEMA IF NOT EXISTS analytics;

CREATE OR REPLACE VIEW analytics.v_fund_holding_details AS
WITH latest_fund_report AS (
    SELECT
        fund_code,
        MAX(report_date) AS latest_report_date
    FROM public.fund_holdings
    GROUP BY fund_code
)
SELECT
    fh.fund_code,
    f.fund_name,
    f.fund_type,
    f.fund_structure,
    fh.symbol,
    fh.report_date,
    fh.weight_pct,
    fh.shares_held,
    fh.market_value,
    fh.change_shares,
    fh.change_weight_pct,
    fh.market_price,
    fh.icb_code,
    (w.symbol IS NOT NULL AND w.is_active = TRUE) AS in_watchlist,
    w.group_type AS watchlist_group
FROM public.fund_holdings fh
INNER JOIN latest_fund_report lfr
    ON lfr.fund_code = fh.fund_code
    AND lfr.latest_report_date = fh.report_date
INNER JOIN public.institutional_funds f
    ON f.fund_code = fh.fund_code
LEFT JOIN public.watchlist w
    ON w.symbol = fh.symbol;

CREATE OR REPLACE VIEW analytics.v_fund_consensus_holdings AS
SELECT
    d.symbol,
    COUNT(DISTINCT d.fund_code) AS fund_count,
    COALESCE(SUM(d.shares_held), 0) AS total_shares_held,
    COALESCE(SUM(d.market_value), 0) AS total_market_value,
    ROUND(AVG(d.weight_pct), 4) AS avg_weight_pct,
    MAX(d.weight_pct) AS max_weight_pct,
    MAX(d.report_date) AS latest_report_date,
    BOOL_OR(d.in_watchlist) AS in_watchlist,
    MAX(d.watchlist_group) AS watchlist_group,
    STRING_AGG(DISTINCT d.fund_code, ', ' ORDER BY d.fund_code) AS fund_codes
FROM analytics.v_fund_holding_details d
GROUP BY d.symbol
ORDER BY fund_count DESC, total_market_value DESC NULLS LAST;
