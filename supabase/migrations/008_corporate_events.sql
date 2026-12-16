-- 008_corporate_events.sql
-- Corporate events table, extended trade_ledger sides/prices, and updated v_current_holdings view

-- 1. Corporate Events table
CREATE TABLE IF NOT EXISTS public.corporate_events (
    id BIGSERIAL PRIMARY KEY,
    symbol TEXT NOT NULL REFERENCES public.market_tickers(symbol) ON DELETE CASCADE,
    event_code TEXT NOT NULL,
    event_name TEXT,
    ex_date DATE NOT NULL,
    record_date DATE,
    execution_date DATE,
    cash_dividend_per_share NUMERIC(18, 4) DEFAULT 0,
    stock_ratio NUMERIC(12, 6) DEFAULT 0,
    issue_price NUMERIC(18, 4),
    raw_json JSONB,
    status TEXT NOT NULL DEFAULT 'PENDING' CHECK (status IN ('PENDING', 'RECEIVABLE', 'APPLIED', 'IGNORED')),
    applied_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (symbol, event_code, ex_date)
);

CREATE INDEX IF NOT EXISTS idx_corporate_events_symbol_ex_date
    ON public.corporate_events (symbol, ex_date DESC);

CREATE INDEX IF NOT EXISTS idx_corporate_events_status_ex_date
    ON public.corporate_events (status, ex_date);

-- Enable Row Level Security (matching 003_enable_rls.sql, 006_neo_fund_layer1.sql, 007_institutional_funds.sql)
ALTER TABLE public.corporate_events ENABLE ROW LEVEL SECURITY;

-- 2. Extend public.trade_ledger for corporate action sides and zero-cost share receipts
ALTER TABLE public.trade_ledger
    DROP CONSTRAINT IF EXISTS trade_ledger_side_check,
    ADD CONSTRAINT trade_ledger_side_check
        CHECK (side IN ('BUY', 'SELL', 'STOCK_DIVIDEND', 'BONUS', 'SPLIT', 'RIGHTS_ISSUE'));

ALTER TABLE public.trade_ledger
    DROP CONSTRAINT IF EXISTS trade_ledger_price_check,
    ADD CONSTRAINT trade_ledger_price_check
        CHECK (price >= 0);

-- 3. Update analytics.v_current_holdings to include corporate action share receipts in net_quantity and avg_cost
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
    ) AS equity_weight_pct
FROM valued_positions vp
ORDER BY vp.market_value DESC NULLS LAST;
