"""Sample study: Trend Filter MA20 > MA50 on VNINDEX (read-only Supabase data)."""

from __future__ import annotations

import pandas as pd

from neo_research.db import ResearchDB
from neo_research.stats import summarize_backtest


def run() -> None:
    db = ResearchDB()
    df = db.fetch_prices(symbols=["VNINDEX"], start_date="2021-01-01")
    if df.empty:
        print("Không có dữ liệu VNINDEX từ Supabase.")
        return

    df = df.sort_values("trade_date").reset_index(drop=True)
    df["ret"] = df["close"].pct_change()
    df["ma20"] = df["close"].rolling(20).mean()
    df["ma50"] = df["close"].rolling(50).mean()

    # Signal at close of t-1 applied to return at t (avoid look-ahead bias)
    df["signal"] = (df["ma20"] > df["ma50"]).astype(float)
    df["strategy_ret"] = df["signal"].shift(1) * df["ret"]

    bh_summary = summarize_backtest(df["ret"].dropna())
    strat_summary = summarize_backtest(df["strategy_ret"].dropna())

    print("--- Buy & Hold VNINDEX ---")
    for k, v in bh_summary.items():
        print(f"  {k:16s}: {v:.6f}")

    print("\n--- MA20 > MA50 Trend Filter ---")
    for k, v in strat_summary.items():
        print(f"  {k:16s}: {v:.6f}")


if __name__ == "__main__":
    run()
