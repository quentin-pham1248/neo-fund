-- 002_analytics_views.sql
-- Power BI analytics schema and reporting views

CREATE SCHEMA IF NOT EXISTS analytics;

-- 1. Current Holdings View
CREATE OR REPLACE VIEW analytics.v_current_holdings AS
WITH position_agg AS (
    SELECT
        t.symbol,
        SUM(CASE WHEN t.side = 'BUY' THEN t.quantity ELSE -t.quantity END) AS net_quantity,
        SUM(CASE WHEN t.side = 'BUY' THEN t.quantity ELSE 0 END) AS total_bought_qty,
        SUM(CASE WHEN t.side = 'BUY' THEN (t.quantity * t.price + t.fee) ELSE 0 END) AS total_bought_cost
    FROM public.trade_ledger t
    GROUP BY t.symbol
    HAVING SUM(CASE WHEN t.side = 'BUY' THEN t.quantity ELSE -t.quantity END) > 0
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
        (pa.total_bought_cost / NULLIF(pa.total_bought_qty, 0)) AS avg_cost,
        lp.last_close,
        lp.price_date,
        (pa.net_quantity * lp.last_close) AS market_value,
        (pa.net_quantity * (lp.last_close - (pa.total_bought_cost / NULLIF(pa.total_bought_qty, 0)))) AS unrealized_pnl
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

-- 2. NAV Performance View
CREATE OR REPLACE VIEW analytics.v_nav_performance AS
WITH base AS (
    SELECT
        n.nav_date,
        n.cash_balance,
        n.equity_value,
        n.total_nav,
        n.net_cash_flow,
        n.daily_return,
        n.twr_cumulative,
        n.realized_pnl,
        n.unrealized_pnl,
        n.vnindex_close,
        FIRST_VALUE(n.vnindex_close) OVER (ORDER BY n.nav_date ASC) AS base_vnindex,
        MAX(n.total_nav) OVER (ORDER BY n.nav_date ASC ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW) AS peak_nav
    FROM public.portfolio_daily_nav n
)
SELECT
    b.nav_date,
    b.cash_balance,
    b.equity_value,
    b.total_nav,
    b.net_cash_flow,
    b.daily_return,
    b.twr_cumulative,
    b.realized_pnl,
    b.unrealized_pnl,
    b.vnindex_close,
    CASE
        WHEN b.base_vnindex IS NOT NULL AND b.base_vnindex > 0 AND b.vnindex_close IS NOT NULL
        THEN (b.vnindex_close / b.base_vnindex) - 1.0
        ELSE NULL
    END AS vnindex_cumulative_return,
    CASE
        WHEN b.peak_nav > 0
        THEN (b.total_nav / b.peak_nav) - 1.0
        ELSE 0.0
    END AS drawdown_pct
FROM base b
ORDER BY b.nav_date ASC;

-- 3. Agent Signal Board View (latest signal per ticker)
CREATE OR REPLACE VIEW analytics.v_agent_signal_board AS
WITH latest_signals AS (
    SELECT DISTINCT ON (s.symbol)
        s.symbol,
        s.signal_date,
        s.signal,
        s.score,
        s.ma20,
        s.ma50,
        s.ma200,
        s.rsi14,
        s.volume_ratio,
        s.high_52w,
        s.low_52w,
        s.pe,
        s.pb,
        s.roe,
        s.rationale
    FROM public.agent_signals s
    ORDER BY s.symbol, s.signal_date DESC
),
latest_prices AS (
    SELECT DISTINCT ON (p.symbol)
        p.symbol,
        p.trade_date AS price_date,
        p.close AS last_close,
        p.volume AS last_volume
    FROM public.market_prices_daily p
    ORDER BY p.symbol, p.trade_date DESC
)
SELECT
    ls.symbol,
    mt.name,
    mt.exchange,
    mt.sector,
    mt.industry,
    mt.is_vn30,
    mt.is_vn100,
    mt.is_watchlist,
    ls.signal_date,
    ls.signal,
    ls.score,
    lp.last_close,
    lp.last_volume,
    lp.price_date,
    ls.ma20,
    ls.ma50,
    ls.ma200,
    ls.rsi14,
    ls.volume_ratio,
    ls.high_52w,
    ls.low_52w,
    ls.pe,
    ls.pb,
    ls.roe,
    ls.rationale
FROM latest_signals ls
JOIN public.market_tickers mt ON mt.symbol = ls.symbol
LEFT JOIN latest_prices lp ON lp.symbol = ls.symbol
ORDER BY ls.score DESC, ls.symbol ASC;
