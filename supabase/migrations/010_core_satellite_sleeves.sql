-- 010_core_satellite_sleeves.sql
-- Core-Satellite dual-sleeve accounting schema, basket targets, sleeve daily NAV, and analytics views.

-- 1. Extend public.trade_ledger with sleeve column and index
ALTER TABLE public.trade_ledger
    ADD COLUMN IF NOT EXISTS sleeve TEXT NOT NULL DEFAULT 'SATELLITE';

ALTER TABLE public.trade_ledger
    DROP CONSTRAINT IF EXISTS trade_ledger_sleeve_check,
    ADD CONSTRAINT trade_ledger_sleeve_check
        CHECK (sleeve IN ('CORE', 'SATELLITE'));

CREATE INDEX IF NOT EXISTS idx_trade_ledger_sleeve_date_symbol
    ON public.trade_ledger (sleeve, trade_date, symbol);

-- 2. Extend public.cash_transactions with sleeve column, internal transfer tx_types, and index
ALTER TABLE public.cash_transactions
    ADD COLUMN IF NOT EXISTS sleeve TEXT NOT NULL DEFAULT 'SATELLITE';

ALTER TABLE public.cash_transactions
    DROP CONSTRAINT IF EXISTS cash_transactions_sleeve_check,
    ADD CONSTRAINT cash_transactions_sleeve_check
        CHECK (sleeve IN ('CORE', 'SATELLITE'));

ALTER TABLE public.cash_transactions
    DROP CONSTRAINT IF EXISTS cash_transactions_tx_type_check,
    ADD CONSTRAINT cash_transactions_tx_type_check
        CHECK (tx_type IN (
            'DEPOSIT',
            'WITHDRAW',
            'DIVIDEND',
            'FEE',
            'MARGIN_INTEREST',
            'INTERNAL_TRANSFER_IN',
            'INTERNAL_TRANSFER_OUT'
        ));

CREATE INDEX IF NOT EXISTS idx_cash_transactions_sleeve_date
    ON public.cash_transactions (sleeve, tx_date);

-- 3. Core Basket Targets table
CREATE TABLE IF NOT EXISTS public.core_basket_targets (
    basket_id TEXT NOT NULL,
    symbol TEXT NOT NULL REFERENCES public.market_tickers(symbol) ON DELETE CASCADE,
    target_weight NUMERIC(8, 6) NOT NULL CHECK (target_weight >= 0 AND target_weight <= 1),
    is_bank BOOLEAN NOT NULL DEFAULT FALSE,
    effective_from DATE NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    PRIMARY KEY (basket_id, symbol, effective_from)
);

CREATE INDEX IF NOT EXISTS idx_core_basket_targets_active
    ON public.core_basket_targets (basket_id, is_active, effective_from DESC);

ALTER TABLE public.core_basket_targets ENABLE ROW LEVEL SECURITY;

-- 4. Portfolio Sleeve Daily NAV table
CREATE TABLE IF NOT EXISTS public.portfolio_sleeve_daily_nav (
    nav_date DATE NOT NULL,
    sleeve TEXT NOT NULL CHECK (sleeve IN ('CORE', 'SATELLITE')),
    cash_balance NUMERIC(20, 2) NOT NULL,
    equity_value NUMERIC(20, 2) NOT NULL,
    total_nav NUMERIC(20, 2) NOT NULL,
    net_cash_flow NUMERIC(20, 2) NOT NULL DEFAULT 0,
    daily_return NUMERIC(14, 8),
    twr_cumulative NUMERIC(14, 8),
    realized_pnl NUMERIC(20, 2) NOT NULL DEFAULT 0,
    unrealized_pnl NUMERIC(20, 2) NOT NULL DEFAULT 0,
    margin_debt NUMERIC(20, 2) NOT NULL DEFAULT 0,
    daily_margin_interest NUMERIC(20, 2) NOT NULL DEFAULT 0,
    equity_ratio NUMERIC(10, 6),
    weight_in_fund_pct NUMERIC(10, 4),
    contribution_to_fund_return NUMERIC(14, 8),
    vnindex_close NUMERIC(18, 4),
    benchmark_vnindex_return NUMERIC(14, 8),
    fuevfvnd_close NUMERIC(18, 4),
    benchmark_fuevfvnd_return NUMERIC(14, 8),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    PRIMARY KEY (nav_date, sleeve)
);

CREATE INDEX IF NOT EXISTS idx_portfolio_sleeve_daily_nav_sleeve_date
    ON public.portfolio_sleeve_daily_nav (sleeve, nav_date DESC);

ALTER TABLE public.portfolio_sleeve_daily_nav ENABLE ROW LEVEL SECURITY;

-- 5. Analytics schema views
CREATE SCHEMA IF NOT EXISTS analytics;

-- 5a. Holdings grouped by (sleeve, symbol)
CREATE OR REPLACE VIEW analytics.v_holdings_by_sleeve AS
WITH position_agg AS (
    SELECT
        t.sleeve,
        t.symbol,
        SUM(
            CASE
                WHEN t.side IN ('BUY', 'STOCK_DIVIDEND', 'BONUS', 'SPLIT', 'RIGHTS_ISSUE') THEN t.quantity
                ELSE -t.quantity
            END
        ) AS net_quantity,
        SUM(
            CASE
                WHEN t.side IN ('BUY', 'STOCK_DIVIDEND', 'BONUS', 'SPLIT', 'RIGHTS_ISSUE') THEN t.quantity
                ELSE 0
            END
        ) AS total_receiving_qty,
        SUM(
            CASE
                WHEN t.side IN ('BUY', 'STOCK_DIVIDEND', 'BONUS', 'SPLIT', 'RIGHTS_ISSUE') THEN (t.quantity * t.price + t.fee)
                ELSE 0
            END
        ) AS total_bought_cost
    FROM public.trade_ledger t
    GROUP BY t.sleeve, t.symbol
    HAVING SUM(
        CASE
            WHEN t.side IN ('BUY', 'STOCK_DIVIDEND', 'BONUS', 'SPLIT', 'RIGHTS_ISSUE') THEN t.quantity
            ELSE -t.quantity
        END
    ) > 0
),
latest_prices AS (
    SELECT DISTINCT ON (p.symbol)
        p.symbol,
        p.trade_date AS price_date,
        p.close AS last_close
    FROM public.market_prices_daily p
    ORDER BY p.symbol, p.trade_date DESC
),
valued_positions AS (
    SELECT
        pa.sleeve,
        pa.symbol,
        mt.name,
        mt.sector,
        mt.industry,
        pa.net_quantity,
        (pa.total_bought_cost / NULLIF(pa.total_receiving_qty, 0)) AS avg_cost,
        lp.last_close,
        lp.price_date,
        (pa.net_quantity * lp.last_close) AS market_value,
        (pa.net_quantity * (lp.last_close - (pa.total_bought_cost / NULLIF(pa.total_receiving_qty, 0)))) AS unrealized_pnl
    FROM position_agg pa
    JOIN public.market_tickers mt ON mt.symbol = pa.symbol
    LEFT JOIN latest_prices lp ON lp.symbol = pa.symbol
)
SELECT
    vp.sleeve,
    vp.symbol,
    vp.name,
    vp.sector,
    vp.industry,
    vp.net_quantity,
    ROUND(vp.avg_cost, 2) AS avg_cost,
    vp.last_close,
    vp.price_date,
    ROUND(vp.market_value, 2) AS market_value,
    ROUND(vp.unrealized_pnl, 2) AS unrealized_pnl,
    ROUND(
        (vp.unrealized_pnl / NULLIF(vp.net_quantity * vp.avg_cost, 0)) * 100.0,
        2
    ) AS unrealized_pnl_pct,
    ROUND(
        (vp.market_value / NULLIF(SUM(vp.market_value) OVER (PARTITION BY vp.sleeve), 0)) * 100.0,
        2
    ) AS sleeve_weight_pct,
    ROUND(
        (vp.market_value / NULLIF(SUM(vp.market_value) OVER (), 0)) * 100.0,
        2
    ) AS fund_weight_pct
FROM valued_positions vp
ORDER BY vp.sleeve ASC, vp.market_value DESC NULLS LAST;

-- 5b. Update analytics.v_current_holdings (keep all existing columns + append sleeve breakdown)
CREATE OR REPLACE VIEW analytics.v_current_holdings AS
WITH position_agg AS (
    SELECT
        t.symbol,
        SUM(
            CASE
                WHEN t.side IN ('BUY', 'STOCK_DIVIDEND', 'BONUS', 'SPLIT', 'RIGHTS_ISSUE') THEN t.quantity
                ELSE -t.quantity
            END
        ) AS net_quantity,
        SUM(
            CASE
                WHEN t.sleeve = 'CORE' THEN
                    CASE
                        WHEN t.side IN ('BUY', 'STOCK_DIVIDEND', 'BONUS', 'SPLIT', 'RIGHTS_ISSUE') THEN t.quantity
                        ELSE -t.quantity
                    END
                ELSE 0
            END
        ) AS core_quantity,
        SUM(
            CASE
                WHEN t.sleeve = 'SATELLITE' THEN
                    CASE
                        WHEN t.side IN ('BUY', 'STOCK_DIVIDEND', 'BONUS', 'SPLIT', 'RIGHTS_ISSUE') THEN t.quantity
                        ELSE -t.quantity
                    END
                ELSE 0
            END
        ) AS sat_quantity,
        SUM(
            CASE
                WHEN t.side IN ('BUY', 'STOCK_DIVIDEND', 'BONUS', 'SPLIT', 'RIGHTS_ISSUE') THEN t.quantity
                ELSE 0
            END
        ) AS total_receiving_qty,
        SUM(
            CASE
                WHEN t.side IN ('BUY', 'STOCK_DIVIDEND', 'BONUS', 'SPLIT', 'RIGHTS_ISSUE') THEN (t.quantity * t.price + t.fee)
                ELSE 0
            END
        ) AS total_bought_cost
    FROM public.trade_ledger t
    GROUP BY t.symbol
    HAVING SUM(
        CASE
            WHEN t.side IN ('BUY', 'STOCK_DIVIDEND', 'BONUS', 'SPLIT', 'RIGHTS_ISSUE') THEN t.quantity
            ELSE -t.quantity
        END
    ) > 0
),
latest_prices AS (
    SELECT DISTINCT ON (p.symbol)
        p.symbol,
        p.trade_date AS price_date,
        p.close AS last_close
    FROM public.market_prices_daily p
    ORDER BY p.symbol, p.trade_date DESC
),
valued_positions AS (
    SELECT
        pa.symbol,
        mt.name,
        mt.sector,
        mt.industry,
        pa.net_quantity,
        pa.core_quantity,
        pa.sat_quantity,
        (pa.total_bought_cost / NULLIF(pa.total_receiving_qty, 0)) AS avg_cost,
        lp.last_close,
        lp.price_date,
        (pa.net_quantity * lp.last_close) AS market_value,
        (pa.net_quantity * (lp.last_close - (pa.total_bought_cost / NULLIF(pa.total_receiving_qty, 0)))) AS unrealized_pnl
    FROM position_agg pa
    JOIN public.market_tickers mt ON mt.symbol = pa.symbol
    LEFT JOIN latest_prices lp ON lp.symbol = pa.symbol
)
SELECT
    vp.symbol,
    vp.name,
    vp.sector,
    vp.industry,
    vp.net_quantity,
    ROUND(vp.avg_cost, 2) AS avg_cost,
    vp.last_close,
    vp.price_date,
    ROUND(vp.market_value, 2) AS market_value,
    ROUND(vp.unrealized_pnl, 2) AS unrealized_pnl,
    ROUND(
        (vp.unrealized_pnl / NULLIF(vp.net_quantity * vp.avg_cost, 0)) * 100.0,
        2
    ) AS unrealized_pnl_pct,
    ROUND(
        (vp.market_value / NULLIF(SUM(vp.market_value) OVER (), 0)) * 100.0,
        2
    ) AS equity_weight_pct,
    vp.core_quantity,
    vp.sat_quantity,
    (vp.core_quantity > 0 AND vp.sat_quantity > 0) AS is_overlapping
FROM valued_positions vp
ORDER BY vp.market_value DESC NULLS LAST;

-- 5c. Sleeve Daily Performance View
CREATE OR REPLACE VIEW analytics.v_sleeve_daily_performance AS
WITH base AS (
    SELECT
        s.nav_date,
        s.sleeve,
        s.total_nav,
        s.twr_cumulative,
        s.daily_return,
        s.weight_in_fund_pct,
        s.contribution_to_fund_return,
        s.vnindex_close,
        s.fuevfvnd_close,
        FIRST_VALUE(s.vnindex_close) OVER (
            PARTITION BY s.sleeve
            ORDER BY s.nav_date ASC
        ) AS base_vnindex,
        FIRST_VALUE(s.fuevfvnd_close) OVER (
            PARTITION BY s.sleeve
            ORDER BY s.nav_date ASC
        ) AS base_fuevfvnd,
        MAX(s.total_nav) OVER (
            PARTITION BY s.sleeve
            ORDER BY s.nav_date ASC
            ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
        ) AS peak_nav
    FROM public.portfolio_sleeve_daily_nav s
)
SELECT
    b.nav_date,
    b.sleeve,
    b.total_nav,
    b.twr_cumulative,
    b.daily_return,
    b.weight_in_fund_pct,
    b.contribution_to_fund_return,
    CASE
        WHEN b.base_vnindex IS NOT NULL AND b.base_vnindex > 0 AND b.vnindex_close IS NOT NULL
        THEN (b.vnindex_close / b.base_vnindex) - 1.0
        ELSE NULL
    END AS vnindex_cumulative_return,
    CASE
        WHEN b.base_fuevfvnd IS NOT NULL AND b.base_fuevfvnd > 0 AND b.fuevfvnd_close IS NOT NULL
        THEN (b.fuevfvnd_close / b.base_fuevfvnd) - 1.0
        ELSE NULL
    END AS fuevfvnd_cumulative_return,
    CASE
        WHEN b.peak_nav > 0
        THEN (b.total_nav / b.peak_nav) - 1.0
        ELSE 0.0
    END AS drawdown_pct
FROM base b
ORDER BY b.nav_date ASC, b.sleeve ASC;

-- 5d. Layer Attribution View (1 row per nav_date pivoting CORE vs SATELLITE vs benchmarks)
CREATE OR REPLACE VIEW analytics.v_layer_attribution AS
WITH pivoted AS (
    SELECT
        p.nav_date,
        MAX(CASE WHEN p.sleeve = 'CORE' THEN p.twr_cumulative END) AS core_twr,
        MAX(CASE WHEN p.sleeve = 'SATELLITE' THEN p.twr_cumulative END) AS sat_twr,
        MAX(CASE WHEN p.sleeve = 'CORE' THEN p.daily_return END) AS core_daily_return,
        MAX(CASE WHEN p.sleeve = 'CORE' THEN p.weight_in_fund_pct END) AS core_weight_pct,
        MAX(CASE WHEN p.sleeve = 'SATELLITE' THEN p.weight_in_fund_pct END) AS sat_weight_pct,
        MAX(CASE WHEN p.sleeve = 'CORE' THEN p.contribution_to_fund_return END) AS core_contribution_daily,
        MAX(CASE WHEN p.sleeve = 'SATELLITE' THEN p.contribution_to_fund_return END) AS sat_contribution_daily,
        MAX(p.vnindex_cumulative_return) AS vnindex_cum,
        MAX(p.fuevfvnd_cumulative_return) AS fuevfvnd_cum
    FROM analytics.v_sleeve_daily_performance p
    GROUP BY p.nav_date
)
SELECT
    d.nav_date,
    d.twr_cumulative AS total_twr,
    pv.core_twr,
    pv.sat_twr,
    pv.core_weight_pct,
    pv.sat_weight_pct,
    pv.vnindex_cum,
    pv.fuevfvnd_cum,
    (pv.core_twr - pv.vnindex_cum) AS core_vs_vnindex,
    (pv.core_twr - pv.fuevfvnd_cum) AS core_vs_fuevfvnd,
    (d.twr_cumulative - pv.core_twr) AS satellite_value_add_twr,
    pv.core_contribution_daily,
    pv.sat_contribution_daily,
    (d.daily_return - pv.core_daily_return) AS active_value_add_daily
FROM public.portfolio_daily_nav d
LEFT JOIN pivoted pv ON pv.nav_date = d.nav_date
ORDER BY d.nav_date ASC;

-- 5e. Update analytics.v_portfolio_compliance using analytics.v_holdings_by_sleeve
-- CORE is determined strictly by sleeve = 'CORE' (not hardcoded FUEVFVND).
-- 10% single-stock cap and RISK_OFF bank=0% rule apply ONLY to SATELLITE.
-- Keep existing column order intact and append satellite_sleeve_pct and total_bank_pct.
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
latest_sleeve_nav AS (
    SELECT
        s.nav_date,
        MAX(CASE WHEN s.sleeve = 'CORE' THEN s.total_nav END) AS core_sleeve_nav,
        MAX(CASE WHEN s.sleeve = 'SATELLITE' THEN s.total_nav END) AS sat_sleeve_nav
    FROM public.portfolio_sleeve_daily_nav s
    WHERE s.nav_date = (SELECT MAX(nav_date) FROM public.portfolio_sleeve_daily_nav)
    GROUP BY s.nav_date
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
active_core_banks AS (
    SELECT DISTINCT symbol
    FROM public.core_basket_targets
    WHERE is_active = TRUE
      AND is_bank = TRUE
),
holdings_classified AS (
    SELECT
        h.sleeve,
        h.symbol,
        h.market_value,
        (
            (h.sleeve = 'SATELLITE' AND w.group_type = 'BANK')
            OR (h.sleeve = 'CORE' AND (cb.symbol IS NOT NULL OR w.group_type = 'BANK'))
        ) AS is_bank_holding,
        (h.sleeve = 'SATELLITE' AND w.group_type = 'BANK') AS is_sat_bank_holding
    FROM analytics.v_holdings_by_sleeve h
    LEFT JOIN public.watchlist w ON w.symbol = h.symbol AND w.is_active = TRUE
    LEFT JOIN active_core_banks cb ON cb.symbol = h.symbol
),
agg AS (
    SELECT
        COALESCE(SUM(CASE WHEN sleeve = 'CORE' THEN market_value ELSE 0 END), 0) AS core_holdings_value,
        COALESCE(SUM(CASE WHEN sleeve = 'SATELLITE' THEN market_value ELSE 0 END), 0) AS satellite_holdings_value,
        COALESCE(SUM(CASE WHEN is_sat_bank_holding THEN market_value ELSE 0 END), 0) AS sat_bank_value,
        COALESCE(SUM(CASE WHEN is_bank_holding THEN market_value ELSE 0 END), 0) AS total_bank_value,
        COALESCE(MAX(CASE WHEN sleeve = 'SATELLITE' THEN market_value ELSE 0 END), 0) AS max_satellite_value,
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
        ROUND(
            (COALESCE(lsn.core_sleeve_nav, a.core_holdings_value)
                / NULLIF(COALESCE(ln.total_nav, a.total_holdings_value), 0)) * 100.0,
            2
        ) AS core_pct,
        ROUND(
            (a.sat_bank_value / NULLIF(COALESCE(ln.total_nav, a.total_holdings_value), 0)) * 100.0,
            2
        ) AS bank_pct,
        ROUND(
            (a.satellite_holdings_value / NULLIF(COALESCE(ln.total_nav, a.total_holdings_value), 0)) * 100.0,
            2
        ) AS satellite_pct,
        ROUND(
            (a.max_satellite_value / NULLIF(COALESCE(ln.total_nav, a.total_holdings_value), 0)) * 100.0,
            2
        ) AS max_single_satellite_pct,
        ROUND((COALESCE(ln.margin_debt, 0) / NULLIF(ln.total_nav, 0)) * 100.0, 2) AS margin_pct,
        ROUND(
            (COALESCE(lsn.sat_sleeve_nav, a.satellite_holdings_value)
                / NULLIF(COALESCE(ln.total_nav, a.total_holdings_value), 0)) * 100.0,
            2
        ) AS satellite_sleeve_pct,
        ROUND(
            (a.total_bank_value / NULLIF(COALESCE(ln.total_nav, a.total_holdings_value), 0)) * 100.0,
            2
        ) AS total_bank_pct
    FROM agg a
    LEFT JOIN latest_nav ln ON TRUE
    LEFT JOIN latest_sleeve_nav lsn ON TRUE
    LEFT JOIN latest_regime lr ON TRUE
)
SELECT
    c.nav_date,
    c.total_nav,
    c.margin_debt,
    c.equity_ratio,
    c.regime_week_id,
    c.current_regime,
    c.max_margin_allowed_pct,
    c.core_pct,
    c.bank_pct,
    c.satellite_pct,
    c.max_single_satellite_pct,
    c.margin_pct,
    (
        ABS(COALESCE(c.core_pct, 0) - 40.0) >= 5.0
        OR ABS(COALESCE(c.satellite_sleeve_pct, 0) - 60.0) >= 5.0
        OR (c.current_regime = 'RISK_OFF' AND COALESCE(c.bank_pct, 0) > 0)
        OR (COALESCE(c.current_regime, 'NEUTRAL') <> 'RISK_OFF' AND (COALESCE(c.bank_pct, 0) <= 15.0 OR COALESCE(c.bank_pct, 0) >= 35.0))
        OR COALESCE(c.max_single_satellite_pct, 0) > 10.0
        OR COALESCE(c.margin_pct, 0) > COALESCE(c.max_margin_allowed_pct, 0)
    ) AS rebalance_needed,
    c.satellite_sleeve_pct,
    c.total_bank_pct
FROM calc c;
