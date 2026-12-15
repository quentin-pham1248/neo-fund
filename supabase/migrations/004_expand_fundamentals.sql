-- 004_expand_fundamentals.sql
-- Add Balance Sheet & Cash Flow summary columns to financial_fundamentals

ALTER TABLE public.financial_fundamentals
    ADD COLUMN IF NOT EXISTS total_assets NUMERIC(20, 2),
    ADD COLUMN IF NOT EXISTS total_equity NUMERIC(20, 2),
    ADD COLUMN IF NOT EXISTS total_debt NUMERIC(20, 2),
    ADD COLUMN IF NOT EXISTS cfo NUMERIC(20, 2);
