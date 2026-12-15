-- 001_initial_schema.sql
-- Initial database schema for vn-solo-fund

CREATE TABLE IF NOT EXISTS public.market_tickers (
    symbol TEXT PRIMARY KEY,
    name TEXT,
    exchange TEXT,
    sector TEXT,
    industry TEXT,
    is_vn30 BOOLEAN NOT NULL DEFAULT FALSE,
    is_vn100 BOOLEAN NOT NULL DEFAULT FALSE,
    is_watchlist BOOLEAN NOT NULL DEFAULT FALSE,
    is_benchmark BOOLEAN NOT NULL DEFAULT FALSE,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS public.market_prices_daily (
    symbol TEXT NOT NULL REFERENCES public.market_tickers(symbol) ON DELETE CASCADE,
    trade_date DATE NOT NULL,
    open NUMERIC(18, 4),
    high NUMERIC(18, 4),
    low NUMERIC(18, 4),
    close NUMERIC(18, 4) NOT NULL,
    volume BIGINT NOT NULL DEFAULT 0,
    value NUMERIC(20, 2),
    adj_close NUMERIC(18, 4),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    PRIMARY KEY (symbol, trade_date)
);

CREATE INDEX IF NOT EXISTS idx_market_prices_daily_date
    ON public.market_prices_daily (trade_date DESC);

CREATE TABLE IF NOT EXISTS public.financial_fundamentals (
    id BIGSERIAL PRIMARY KEY,
    symbol TEXT NOT NULL REFERENCES public.market_tickers(symbol) ON DELETE CASCADE,
    period_type TEXT NOT NULL CHECK (period_type IN ('Q', 'Y')),
    year INT NOT NULL CHECK (year >= 2021),
    quarter INT NOT NULL DEFAULT 0 CHECK (quarter BETWEEN 0 AND 4),
    report_date DATE,
    revenue NUMERIC(20, 2),
    net_income NUMERIC(20, 2),
    eps NUMERIC(18, 4),
    pe NUMERIC(12, 4),
    pb NUMERIC(12, 4),
    roe NUMERIC(12, 6),
    roa NUMERIC(12, 6),
    debt_to_equity NUMERIC(12, 4),
    gross_margin NUMERIC(12, 6),
    net_margin NUMERIC(12, 6),
    raw_json JSONB,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (symbol, period_type, year, quarter)
);

CREATE INDEX IF NOT EXISTS idx_financial_fundamentals_symbol_period
    ON public.financial_fundamentals (symbol, year DESC, quarter DESC);

CREATE TABLE IF NOT EXISTS public.agent_signals (
    id BIGSERIAL PRIMARY KEY,
    symbol TEXT NOT NULL REFERENCES public.market_tickers(symbol) ON DELETE CASCADE,
    signal_date DATE NOT NULL,
    signal TEXT NOT NULL CHECK (signal IN ('BULLISH', 'NEUTRAL', 'BEARISH')),
    score NUMERIC(6, 2) NOT NULL CHECK (score >= 0 AND score <= 100),
    ma20 NUMERIC(18, 4),
    ma50 NUMERIC(18, 4),
    ma200 NUMERIC(18, 4),
    rsi14 NUMERIC(8, 4),
    volume_ratio NUMERIC(10, 4),
    high_52w NUMERIC(18, 4),
    low_52w NUMERIC(18, 4),
    pe NUMERIC(12, 4),
    pb NUMERIC(12, 4),
    roe NUMERIC(12, 6),
    rationale TEXT,
    metadata JSONB,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE (symbol, signal_date)
);

CREATE INDEX IF NOT EXISTS idx_agent_signals_date_score
    ON public.agent_signals (signal_date DESC, score DESC);

CREATE TABLE IF NOT EXISTS public.cash_transactions (
    id BIGSERIAL PRIMARY KEY,
    tx_date DATE NOT NULL,
    tx_type TEXT NOT NULL CHECK (tx_type IN ('DEPOSIT', 'WITHDRAW', 'DIVIDEND', 'FEE')),
    amount NUMERIC(20, 2) NOT NULL,
    currency TEXT NOT NULL DEFAULT 'VND',
    note TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_cash_transactions_date
    ON public.cash_transactions (tx_date);

CREATE TABLE IF NOT EXISTS public.trade_ledger (
    id BIGSERIAL PRIMARY KEY,
    trade_date DATE NOT NULL,
    symbol TEXT NOT NULL REFERENCES public.market_tickers(symbol),
    side TEXT NOT NULL CHECK (side IN ('BUY', 'SELL')) ,
    quantity NUMERIC(18, 4) NOT NULL CHECK (quantity > 0),
    price NUMERIC(18, 4) NOT NULL CHECK (price > 0),
    fee NUMERIC(18, 2) NOT NULL DEFAULT 0,
    tax NUMERIC(18, 2) NOT NULL DEFAULT 0,
    total_amount NUMERIC(20, 2) NOT NULL,
    note TEXT,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_trade_ledger_date_symbol
    ON public.trade_ledger (trade_date, symbol);

CREATE TABLE IF NOT EXISTS public.portfolio_daily_nav (
    nav_date DATE PRIMARY KEY,
    cash_balance NUMERIC(20, 2) NOT NULL,
    equity_value NUMERIC(20, 2) NOT NULL,
    total_nav NUMERIC(20, 2) NOT NULL,
    net_cash_flow NUMERIC(20, 2) NOT NULL DEFAULT 0,
    daily_return NUMERIC(14, 8),
    twr_cumulative NUMERIC(14, 8),
    realized_pnl NUMERIC(20, 2) NOT NULL DEFAULT 0,
    unrealized_pnl NUMERIC(20, 2) NOT NULL DEFAULT 0,
    vnindex_close NUMERIC(18, 4),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
