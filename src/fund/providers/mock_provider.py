"""Deterministic mock market data provider for offline testing and dry runs."""

from __future__ import annotations

import math
from datetime import date, timedelta

from fund.providers.base import (
    DailyPrice,
    FundamentalRecord,
    MarketDataProvider,
    TickerInfo,
)

_MOCK_TICKERS: list[TickerInfo] = [
    TickerInfo(
        symbol="VNINDEX",
        name="VN-Index Benchmark",
        exchange="HOSE",
        sector="Index",
        industry="Market Index",
        is_benchmark=True,
    ),
    TickerInfo(
        symbol="IDC",
        name="IDICO Corporation - JSC",
        exchange="HNX",
        sector="Real Estate",
        industry="Industrial Parks",
        is_vn30=False,
        is_vn100=False,
        is_watchlist=True,
    ),
    TickerInfo(
        symbol="FPT",
        name="FPT Corporation",
        exchange="HOSE",
        sector="Technology",
        industry="IT Services",
        is_vn30=True,
        is_vn100=True,
        is_watchlist=True,
    ),
    TickerInfo(
        symbol="MBB",
        name="Military Commercial Joint Stock Bank",
        exchange="HOSE",
        sector="Financials",
        industry="Banking",
        is_vn30=True,
        is_vn100=True,
        is_watchlist=True,
    ),
    TickerInfo(
        symbol="VCB",
        name="Vietcombank",
        exchange="HOSE",
        sector="Financials",
        industry="Banking",
        is_vn30=True,
        is_vn100=True,
    ),
    TickerInfo(
        symbol="HPG",
        name="Hoa Phat Group",
        exchange="HOSE",
        sector="Materials",
        industry="Steel",
        is_vn30=True,
        is_vn100=True,
    ),
    TickerInfo(
        symbol="MWG",
        name="Mobile World Investment Corporation",
        exchange="HOSE",
        sector="Consumer Discretionary",
        industry="Retail",
        is_vn30=True,
        is_vn100=True,
    ),
    TickerInfo(
        symbol="ACB",
        name="Asia Commercial Joint Stock Bank",
        exchange="HOSE",
        sector="Financials",
        industry="Banking",
        is_vn30=True,
        is_vn100=True,
    ),
    TickerInfo(
        symbol="KBC",
        name="Kinh Bac City Development Holding",
        exchange="HOSE",
        sector="Real Estate",
        industry="Industrial Parks",
        is_vn30=False,
        is_vn100=True,
    ),
]

_BASE_PRICES: dict[str, float] = {
    "VNINDEX": 1200.0,
    "IDC": 42000.0,
    "FPT": 95000.0,
    "MBB": 22000.0,
    "VCB": 88000.0,
    "HPG": 26000.0,
    "MWG": 52000.0,
    "ACB": 24000.0,
    "KBC": 30000.0,
}


class MockMarketDataProvider(MarketDataProvider):
    """Generates deterministic, realistic Vietnamese market data from 2021-01-01."""

    def get_index_members(self, index_name: str) -> list[TickerInfo]:
        key = index_name.strip().upper()
        if key == "VN30":
            return [t.model_copy() for t in _MOCK_TICKERS if t.is_vn30]
        if key == "VN100":
            return [t.model_copy() for t in _MOCK_TICKERS if t.is_vn100]
        if key == "VNINDEX":
            return [
                t.model_copy()
                for t in _MOCK_TICKERS
                if t.is_benchmark or t.exchange == "HOSE"
            ]
        raise ValueError(f"Unsupported index_name: {index_name}")

    def get_daily_prices(
        self,
        symbol: str,
        start_date: date,
        end_date: date | None = None,
    ) -> list[DailyPrice]:
        sym = symbol.strip().upper()
        end = end_date or date.today()
        if start_date > end:
            return []

        base = _BASE_PRICES.get(sym, 25000.0)
        seed_offset = sum(ord(ch) for ch in sym) % 31
        is_index = sym == "VNINDEX"

        prices: list[DailyPrice] = []
        current = start_date
        idx = 0
        while current <= end:
            if current.weekday() < 5:
                drift = 1.0 + 0.00025 * idx
                wave = 1.0 + 0.08 * math.sin((idx + seed_offset) / 18.0)
                micro = 1.0 + 0.012 * math.cos((idx * 3 + seed_offset) / 5.0)
                close = round(base * drift * wave * micro, 2 if is_index else 0)
                open_px = round(close * (1.0 - 0.004 * math.sin(idx + 1)), 2 if is_index else 0)
                high = round(max(open_px, close) * 1.012, 2 if is_index else 0)
                low = round(min(open_px, close) * 0.988, 2 if is_index else 0)
                volume = 0 if is_index else int(850_000 + 300_000 * abs(math.sin(idx + seed_offset)))
                value = None if is_index else round(close * volume, 2)
                prices.append(
                    DailyPrice(
                        symbol=sym,
                        trade_date=current,
                        open=open_px,
                        high=high,
                        low=low,
                        close=close,
                        volume=volume,
                        value=value,
                        adj_close=close,
                    )
                )
                idx += 1
            current += timedelta(days=1)

        return prices

    def get_fundamentals(
        self,
        symbol: str,
        start_year: int = 2021,
    ) -> list[FundamentalRecord]:
        sym = symbol.strip().upper()
        first_year = max(start_year, 2021)
        last_year = min(date.today().year, 2026)
        seed = (sum(ord(ch) for ch in sym) % 10) + 1

        records: list[FundamentalRecord] = []
        for year in range(first_year, last_year + 1):
            growth = 1.0 + 0.08 * (year - 2021)
            annual_rev = round(2_500_000_000_000.0 * seed * 0.3 * growth, 2)
            annual_ni = round(annual_rev * 0.22, 2)

            for q in range(1, 5):
                if year == last_year and q > 3:
                    continue
                q_rev = round(annual_rev * (0.22 + 0.02 * q), 2)
                q_ni = round(q_rev * 0.22, 2)
                month = q * 3
                day = 30 if month in (6, 9) else 31
                records.append(
                    FundamentalRecord(
                        symbol=sym,
                        period_type="Q",
                        year=year,
                        quarter=q,
                        report_date=date(year, month, day),
                        revenue=q_rev,
                        net_income=q_ni,
                        eps=round(1100.0 * growth * (0.9 + 0.05 * q), 2),
                        pe=round(10.5 + 0.4 * ((year + q) % 4), 2),
                        pb=round(1.9 + 0.1 * (seed % 5), 2),
                        roe=round(0.18 + 0.015 * (seed % 4), 4),
                        roa=round(0.07 + 0.005 * (seed % 4), 4),
                        debt_to_equity=round(0.85 + 0.1 * (seed % 3), 2),
                        gross_margin=0.31,
                        net_margin=0.22,
                        raw_json={"source": "mock", "year": year, "quarter": q},
                    )
                )

            if year < last_year:
                records.append(
                    FundamentalRecord(
                        symbol=sym,
                        period_type="Y",
                        year=year,
                        quarter=0,
                        report_date=date(year, 12, 31),
                        revenue=annual_rev,
                        net_income=annual_ni,
                        eps=round(4400.0 * growth, 2),
                        pe=round(10.8 + 0.2 * (year % 3), 2),
                        pb=round(2.0 + 0.1 * (seed % 5), 2),
                        roe=round(0.19 + 0.015 * (seed % 4), 4),
                        roa=round(0.075 + 0.005 * (seed % 4), 4),
                        debt_to_equity=round(0.85 + 0.1 * (seed % 3), 2),
                        gross_margin=0.31,
                        net_margin=0.22,
                        raw_json={"source": "mock", "year": year, "quarter": 0},
                    )
                )

        return records
