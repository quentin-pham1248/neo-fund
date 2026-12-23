"""Supabase data access layer for the neo-fund Market Dashboard."""

from __future__ import annotations

import os
from datetime import date, timedelta
from typing import Optional

import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from supabase import Client, create_client

load_dotenv()


def get_supabase_client() -> Client:
    """Create a Supabase client from environment variables."""
    url = os.getenv("SUPABASE_URL", "").strip()
    key = os.getenv("SUPABASE_KEY", "").strip()
    if not url or not key:
        raise ValueError(
            "Thiếu biến môi trường SUPABASE_URL hoặc SUPABASE_KEY. "
            "Vui lòng kiểm tra file .env."
        )
    return create_client(url, key)


@st.cache_data(ttl=300, show_spinner=False)
def load_tickers() -> pd.DataFrame:
    """Load ticker metadata from public.market_tickers."""
    client = get_supabase_client()
    resp = (
        client.table("market_tickers")
        .select(
            "symbol,name,exchange,sector,industry,is_vn30,is_vn100,is_watchlist,is_benchmark"
        )
        .execute()
    )
    df = pd.DataFrame(resp.data or [])
    if not df.empty:
        df = df.sort_values("symbol").reset_index(drop=True)
    return df


@st.cache_data(ttl=300, show_spinner=False)
def load_prices(start_date: date, symbols: Optional[list[str]] = None) -> pd.DataFrame:
    """Load daily OHLCV prices from public.market_prices_daily starting at start_date."""
    client = get_supabase_client()
    all_rows: list[dict] = []
    page_size = 1000
    offset = 0

    while True:
        query = (
            client.table("market_prices_daily")
            .select("symbol,trade_date,open,high,low,close,volume,value,adj_close")
            .gte("trade_date", start_date.isoformat())
            .order("trade_date", desc=False)
            .range(offset, offset + page_size - 1)
        )
        if symbols:
            query = query.in_("symbol", symbols)
        resp = query.execute()
        rows = resp.data or []
        all_rows.extend(rows)
        if len(rows) < page_size:
            break
        offset += page_size

    df = pd.DataFrame(all_rows)
    if df.empty:
        return df
    df["trade_date"] = pd.to_datetime(df["trade_date"])
    for col in ["open", "high", "low", "close", "volume", "value", "adj_close"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Use adjusted close (and proportionally adjusted OHL) when available
    if "adj_close" in df.columns and "close" in df.columns:
        valid_adj = df["adj_close"].notna() & (df["adj_close"] > 0)
        valid_raw = df["close"].notna() & (df["close"] > 0)
        factor = (df["adj_close"] / df["close"]).where(valid_adj & valid_raw, 1.0)
        for col in ["open", "high", "low"]:
            if col in df.columns:
                df[col] = (df[col] * factor).where(valid_adj & valid_raw, df[col])
        df["close"] = df["adj_close"].where(valid_adj, df["close"])

    return df.sort_values(["symbol", "trade_date"]).reset_index(drop=True)


@st.cache_data(ttl=300, show_spinner=False)
def load_market_regime(limit: int = 12) -> pd.DataFrame:
    """Load weekly market regime snapshots."""
    client = get_supabase_client()
    resp = (
        client.table("market_regime_weekly")
        .select(
            "week_id,as_of_date,regime,vnindex_close,vn30_close,"
            "distribution_days,breadth_pct_above_ma50,max_margin_allowed,notes"
        )
        .order("as_of_date", desc=True)
        .limit(limit)
        .execute()
    )
    df = pd.DataFrame(resp.data or [])
    if not df.empty:
        df["as_of_date"] = pd.to_datetime(df["as_of_date"])
        for col in [
            "vnindex_close",
            "vn30_close",
            "distribution_days",
            "breadth_pct_above_ma50",
            "max_margin_allowed",
        ]:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


@st.cache_data(ttl=300, show_spinner=False)
def load_latest_signals(since_date: date) -> pd.DataFrame:
    """Load the latest agent_signals row per symbol on or after since_date."""
    client = get_supabase_client()
    resp = (
        client.table("agent_signals")
        .select(
            "symbol,signal_date,signal,score,ma20,ma50,ma200,rsi14,"
            "volume_ratio,high_52w,low_52w,pe,pb,roe,rationale"
        )
        .gte("signal_date", (since_date - timedelta(days=7)).isoformat())
        .order("signal_date", desc=True)
        .limit(1000)
        .execute()
    )
    df = pd.DataFrame(resp.data or [])
    if df.empty:
        return df
    df["signal_date"] = pd.to_datetime(df["signal_date"])
    for col in [
        "score",
        "ma20",
        "ma50",
        "ma200",
        "rsi14",
        "volume_ratio",
        "high_52w",
        "low_52w",
        "pe",
        "pb",
        "roe",
    ]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    df = (
        df.sort_values(["signal_date", "score"], ascending=[False, False])
        .drop_duplicates(subset=["symbol"], keep="first")
        .reset_index(drop=True)
    )
    return df


@st.cache_data(ttl=300, show_spinner=False)
def load_volume_profile(symbol: str, limit: int = 5) -> pd.DataFrame:
    """Load latest volume profile levels (POC, VAH, VAL) for a symbol."""
    client = get_supabase_client()
    resp = (
        client.table("stock_volume_profile")
        .select("symbol,as_of_date,lookback_days,poc,vah,val")
        .eq("symbol", symbol)
        .order("as_of_date", desc=True)
        .limit(limit)
        .execute()
    )
    df = pd.DataFrame(resp.data or [])
    if not df.empty:
        df["as_of_date"] = pd.to_datetime(df["as_of_date"])
        for col in ["poc", "vah", "val"]:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


@st.cache_data(ttl=300, show_spinner=False)
def load_watchlist() -> pd.DataFrame:
    """Load active watchlist classification."""
    client = get_supabase_client()
    resp = (
        client.table("watchlist")
        .select("symbol,group_type,is_active")
        .eq("is_active", True)
        .execute()
    )
    return pd.DataFrame(resp.data or [])
