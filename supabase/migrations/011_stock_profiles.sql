-- 011_stock_profiles.sql
-- Daily quantitative stock behavior & factor profiles and latest analytics view.

-- 1. Stock Profiles Daily table
CREATE TABLE IF NOT EXISTS public.stock_profiles_daily (
    symbol TEXT NOT NULL REFERENCES public.market_tickers(symbol) ON DELETE CASCADE,
    profile_date DATE NOT NULL,
    peer_group TEXT NULL,
    market_regime TEXT,
    behavioral_cluster TEXT,
    regime_shift_alert BOOLEAN NOT NULL DEFAULT FALSE,
    baseline_window INT NOT NULL DEFAULT 250,
    recent_window INT NOT NULL DEFAULT 20,
    adtv_baseline NUMERIC(20, 2),
    adtv_recent NUMERIC(20, 2),
    amihud_baseline NUMERIC(18, 10),
    amihud_recent NUMERIC(18, 10),
    cv_log_vol_baseline NUMERIC(12, 6),
    cv_log_vol_recent NUMERIC(12, 6),
    vol_autocorr_1_5 NUMERIC(12, 6),
    spike_concentration NUMERIC(12, 6),
    limit_up_down_ratio NUMERIC(12, 6),
    shadow_ratio NUMERIC(12, 6),
    gap_frequency NUMERIC(12, 6),
    up_down_vol_ratio NUMERIC(12, 6),
    vol_comovement_idx NUMERIC(12, 6),
    rs_sector NUMERIC(12, 6),
    liquidity_share NUMERIC(12, 6),
    beta_idx NUMERIC(12, 6),
    beta_sec_ortho NUMERIC(12, 6),
    up_capture NUMERIC(12, 6),
    down_capture NUMERIC(12, 6),
    residual_std NUMERIC(12, 6),
    residual_last NUMERIC(12, 6),
    percentile_ranks JSONB,
    metadata JSONB,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    PRIMARY KEY (symbol, profile_date)
);

CREATE INDEX IF NOT EXISTS idx_stock_profiles_daily_date_peer
    ON public.stock_profiles_daily (profile_date DESC, peer_group);

CREATE INDEX IF NOT EXISTS idx_stock_profiles_daily_symbol_date
    ON public.stock_profiles_daily (symbol, profile_date DESC);

-- 2. Enable Row Level Security (matching 003_enable_rls.sql)
ALTER TABLE public.stock_profiles_daily ENABLE ROW LEVEL SECURITY;

-- 3. Latest stock profile per symbol view
CREATE SCHEMA IF NOT EXISTS analytics;

CREATE OR REPLACE VIEW analytics.v_stock_profiles_latest AS
SELECT DISTINCT ON (p.symbol)
    p.*
FROM public.stock_profiles_daily p
ORDER BY p.symbol, p.profile_date DESC;
