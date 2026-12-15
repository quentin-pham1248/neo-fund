-- 005_full_vietcap_fields.sql
-- Expand market_prices_daily with full Vietcap IQ price-history / market-indices fields
-- and add financial_metrics dictionary table.

ALTER TABLE public.market_prices_daily
    ADD COLUMN IF NOT EXISTS market_cap NUMERIC(24, 2),
    ADD COLUMN IF NOT EXISTS total_shares NUMERIC(24, 2),
    ADD COLUMN IF NOT EXISTS ceiling_price NUMERIC(18, 4),
    ADD COLUMN IF NOT EXISTS floor_price NUMERIC(18, 4),
    ADD COLUMN IF NOT EXISTS reference_price NUMERIC(18, 4),
    ADD COLUMN IF NOT EXISTS match_price NUMERIC(18, 4),
    ADD COLUMN IF NOT EXISTS price_change NUMERIC(18, 4),
    ADD COLUMN IF NOT EXISTS percent_price_change NUMERIC(12, 6),
    ADD COLUMN IF NOT EXISTS average_price NUMERIC(18, 4),
    ADD COLUMN IF NOT EXISTS reference_price_adjusted NUMERIC(18, 4),
    ADD COLUMN IF NOT EXISTS open_price_adjusted NUMERIC(18, 4),
    ADD COLUMN IF NOT EXISTS close_price_adjusted NUMERIC(18, 4),
    ADD COLUMN IF NOT EXISTS highest_price_adjusted NUMERIC(18, 4),
    ADD COLUMN IF NOT EXISTS lowest_price_adjusted NUMERIC(18, 4),
    ADD COLUMN IF NOT EXISTS average_price_adjusted NUMERIC(18, 4),
    ADD COLUMN IF NOT EXISTS price_change_adjusted NUMERIC(18, 4),
    ADD COLUMN IF NOT EXISTS percent_price_change_adjusted NUMERIC(12, 6),
    ADD COLUMN IF NOT EXISTS total_match_volume NUMERIC(20, 2),
    ADD COLUMN IF NOT EXISTS total_match_value NUMERIC(24, 2),
    ADD COLUMN IF NOT EXISTS total_deal_volume NUMERIC(20, 2),
    ADD COLUMN IF NOT EXISTS total_deal_value NUMERIC(24, 2),
    ADD COLUMN IF NOT EXISTS total_buy_trade NUMERIC(20, 2),
    ADD COLUMN IF NOT EXISTS total_buy_trade_volume NUMERIC(20, 2),
    ADD COLUMN IF NOT EXISTS total_sell_trade NUMERIC(20, 2),
    ADD COLUMN IF NOT EXISTS total_sell_trade_volume NUMERIC(20, 2),
    ADD COLUMN IF NOT EXISTS total_buy_unmatched_volume NUMERIC(20, 2),
    ADD COLUMN IF NOT EXISTS total_sell_unmatched_volume NUMERIC(20, 2),
    ADD COLUMN IF NOT EXISTS foreign_buy_volume_total NUMERIC(20, 2),
    ADD COLUMN IF NOT EXISTS foreign_buy_value_total NUMERIC(24, 2),
    ADD COLUMN IF NOT EXISTS foreign_sell_volume_total NUMERIC(20, 2),
    ADD COLUMN IF NOT EXISTS foreign_sell_value_total NUMERIC(24, 2),
    ADD COLUMN IF NOT EXISTS foreign_net_volume_total NUMERIC(20, 2),
    ADD COLUMN IF NOT EXISTS foreign_net_value_total NUMERIC(24, 2),
    ADD COLUMN IF NOT EXISTS foreign_owned_percentage NUMERIC(12, 6);

CREATE TABLE IF NOT EXISTS public.financial_metrics (
    section TEXT NOT NULL,
    field_code TEXT NOT NULL,
    title_vi TEXT,
    title_en TEXT,
    level INT,
    parent TEXT,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    PRIMARY KEY (section, field_code)
);

ALTER TABLE public.financial_metrics ENABLE ROW LEVEL SECURITY;
