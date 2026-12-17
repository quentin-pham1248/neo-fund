"""Read-only data loader for neo-fund Supabase / PostgreSQL."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import pandas as pd
import psycopg
from dotenv import load_dotenv
from supabase import Client, create_client


def _find_env_file() -> Path | None:
    """Locate .env in research/ first, then fallback to neo-fund root."""
    candidates = [
        Path.cwd() / ".env",
        Path(__file__).resolve().parents[2] / ".env",  # research/.env
        Path(__file__).resolve().parents[3] / ".env",  # neo-fund/.env
    ]
    for path in candidates:
        if path.is_file():
            return path
    return None


class ResearchDB:
    """Strictly read-only access to neo-fund Supabase tables and views."""

    def __init__(self, env_path: Path | None = None) -> None:
        resolved_env = env_path or _find_env_file()
        if resolved_env is not None:
            load_dotenv(resolved_env, override=False)

        self.supabase_url = os.getenv("SUPABASE_URL", "").strip()
        self.supabase_key = os.getenv("SUPABASE_KEY", "").strip()
        self.supabase_db_url = os.getenv("SUPABASE_DB_URL", "").strip()
        self._client: Client | None = None

    @property
    def client(self) -> Client:
        """Lazy-initialize Supabase REST client."""
        if self._client is None:
            if not self.supabase_url or not self.supabase_key:
                raise RuntimeError(
                    "Missing SUPABASE_URL or SUPABASE_KEY in environment / .env."
                )
            self._client = create_client(self.supabase_url, self.supabase_key)
        return self._client

    def query_sql(self, sql: str, params: dict[str, Any] | tuple[Any, ...] | None = None) -> pd.DataFrame:
        """Execute a read-only SQL query via SUPABASE_DB_URL and return a DataFrame."""
        if not self.supabase_db_url:
            raise RuntimeError(
                "Missing SUPABASE_DB_URL in environment / .env for direct SQL queries."
            )
        with psycopg.connect(self.supabase_db_url) as conn:
            conn.read_only = True
            with conn.cursor() as cur:
                cur.execute(sql, params)
                if cur.description is None:
                    return pd.DataFrame()
                columns = [desc.name for desc in cur.description]
                rows = cur.fetchall()
        return pd.DataFrame(rows, columns=columns)

    def fetch_table(
        self,
        table_name: str,
        columns: str = "*",
        filters: dict[str, Any] | None = None,
        limit: int | None = None,
        page_size: int = 1000,
    ) -> pd.DataFrame:
        """Fetch rows from a Supabase table or view (read-only SELECT with pagination)."""
        rows: list[dict[str, Any]] = []
        offset = 0

        while True:
            query = self.client.table(table_name).select(columns)
            if filters:
                for key, val in filters.items():
                    query = query.eq(key, val)

            end = offset + page_size - 1
            if limit is not None:
                remaining = limit - len(rows)
                if remaining <= 0:
                    break
                end = offset + min(page_size, remaining) - 1

            resp = query.range(offset, end).execute()
            batch = resp.data or []
            rows.extend(batch)

            if len(batch) < page_size or (limit is not None and len(rows) >= limit):
                break
            offset += page_size

        return pd.DataFrame(rows)

    def fetch_prices(
        self,
        symbols: list[str] | None = None,
        start_date: str | None = None,
        end_date: str | None = None,
    ) -> pd.DataFrame:
        """Convenience SQL loader for public.market_prices_daily."""
        conditions = ["1=1"]
        params: dict[str, Any] = {}
        if symbols:
            conditions.append("symbol = ANY(%(symbols)s)")
            params["symbols"] = symbols
        if start_date:
            conditions.append("trade_date >= %(start_date)s")
            params["start_date"] = start_date
        if end_date:
            conditions.append("trade_date <= %(end_date)s")
            params["end_date"] = end_date

        sql = f"""
            SELECT symbol, trade_date, open, high, low, close, volume, value
            FROM public.market_prices_daily
            WHERE {' AND '.join(conditions)}
            ORDER BY symbol, trade_date
        """
        df = self.query_sql(sql, params)
        if not df.empty and "trade_date" in df.columns:
            df["trade_date"] = pd.to_datetime(df["trade_date"])
        return df

    def fetch_tickers(self, universe: str | None = None) -> pd.DataFrame:
        """Load ticker metadata from public.market_tickers."""
        filters = {"universe": universe} if universe else None
        return self.fetch_table("market_tickers", filters=filters)

    def fetch_prices_rest(
        self,
        start_date: str = "2021-01-01",
        end_date: str = "2026-11-30",
        columns: str = "symbol,trade_date,close,adj_close,close_price_adjusted,market_cap,total_shares",
        page_size: int = 1000,
    ) -> pd.DataFrame:
        """Fetch daily prices via Supabase REST API with date filtering and pagination."""
        rows: list[dict[str, Any]] = []
        offset = 0
        while True:
            resp = (
                self.client.table("market_prices_daily")
                .select(columns)
                .gte("trade_date", start_date)
                .lte("trade_date", end_date)
                .order("symbol")
                .order("trade_date")
                .range(offset, offset + page_size - 1)
                .execute()
            )
            batch = resp.data or []
            rows.extend(batch)
            if len(batch) < page_size:
                break
            offset += page_size

        df = pd.DataFrame(rows)
        if not df.empty and "trade_date" in df.columns:
            df["trade_date"] = pd.to_datetime(df["trade_date"])
        return df

    def fetch_fundamentals_rest(
        self,
        period_type: str = "Q",
        columns: str = "symbol,period_type,year,quarter,report_date,total_equity,pb,roe",
    ) -> pd.DataFrame:
        """Fetch financial fundamentals via Supabase REST API."""
        return self.fetch_table(
            "financial_fundamentals",
            columns=columns,
            filters={"period_type": period_type},
        )

    @staticmethod
    def load_or_cache(cache_path: Path, loader_fn: Any) -> pd.DataFrame:
        """Load DataFrame from local pickle/parquet cache if present, else fetch and cache."""
        if cache_path.is_file():
            if cache_path.suffix == ".parquet":
                return pd.read_parquet(cache_path)
            return pd.read_pickle(cache_path)
        df = loader_fn()
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        if cache_path.suffix == ".parquet":
            df.to_parquet(cache_path, index=False)
        else:
            df.to_pickle(cache_path)
        return df
