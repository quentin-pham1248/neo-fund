-- 003_enable_rls.sql
-- Enable Row Level Security on all public tables (backend service_role & postgres bypass RLS)

ALTER TABLE public.market_tickers ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.market_prices_daily ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.financial_fundamentals ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.agent_signals ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.cash_transactions ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.trade_ledger ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.portfolio_daily_nav ENABLE ROW LEVEL SECURITY;
