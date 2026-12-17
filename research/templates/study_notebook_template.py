"""Template script for executing a quantitative study using read-only Supabase data."""

from __future__ import annotations

import pandas as pd

from neo_research.db import ResearchDB
from neo_research.stats import summarize_backtest


def load_data(db: ResearchDB) -> pd.DataFrame:
    """Load required datasets from Supabase (read-only)."""
    # Example: fetch daily prices for VN30 or specific symbols
    return db.fetch_prices(symbols=["VNINDEX", "VN30"], start_date="2021-01-01")


def build_model_and_returns(df: pd.DataFrame) -> pd.Series:
    """Implement quantitative signal / model and compute strategy periodic returns."""
    if df.empty:
        return pd.Series(dtype=float)

    vnindex = df[df["symbol"] == "VNINDEX"].sort_values("trade_date").copy()
    vnindex["ret"] = vnindex["close"].pct_change()
    # Replace with actual signal & lag(1) return calculation
    return vnindex["ret"].dropna()


def main() -> None:
    db = ResearchDB()
    df = load_data(db)
    if df.empty:
        print("No data returned from Supabase. Check .env or date filters.")
        return

    strategy_returns = build_model_and_returns(df)
    summary = summarize_backtest(strategy_returns)

    print("=== Quantitative Study Summary ===")
    for k, v in summary.items():
        print(f"{k:18s}: {v:.6f}")


if __name__ == "__main__":
    main()
