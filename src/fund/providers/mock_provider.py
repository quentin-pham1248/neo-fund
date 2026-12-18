"""Deterministic mock market data provider for offline testing and dry runs."""

from __future__ import annotations

import math
from datetime import date, timedelta

from fund.providers.base import (
    CorporateEvent,
    DailyPrice,
    FundHoldingRecord,
    FundamentalRecord,
    InstitutionalFund,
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

    def get_institutional_funds(self, *, equity_only: bool = True) -> list[InstitutionalFund]:
        """Return deterministic mock institutional funds (equity + optional bond fund)."""
        as_of = date(2026, 12, 15)
        funds = [
            InstitutionalFund(
                fund_code="VESAF",
                organ_code="900001",
                fund_name="Quỹ Đầu tư Cổ phiếu Tiếp cận Thị trường VinaCapital",
                fund_name_en="VinaCapital Equity Special Access Fund",
                fund_type="Open End Fund",
                fund_structure="Equity",
                nav_per_unit=32500.0,
                as_of_date=as_of,
            ),
            InstitutionalFund(
                fund_code="DCDS",
                organ_code="900002",
                fund_name="Quỹ Đầu tư Chứng khoán Năng động DC",
                fund_name_en="DC Dynamic Securities Fund",
                fund_type="Open End Fund",
                fund_structure="Equity",
                nav_per_unit=78400.0,
                as_of_date=as_of,
            ),
            InstitutionalFund(
                fund_code="FUEVFVND",
                organ_code="900003",
                fund_name="Quỹ ETF DCVFMVN DIAMOND",
                fund_name_en="DCVFMVN DIAMOND ETF",
                fund_type="ETF Fund",
                fund_structure="Equity",
                nav_per_unit=34100.0,
                as_of_date=as_of,
            ),
            InstitutionalFund(
                fund_code="ABBF",
                organ_code="900004",
                fund_name="Quỹ Đầu tư Trái phiếu An Bình",
                fund_name_en="An Binh Bond Fund",
                fund_type="Open End Fund",
                fund_structure="Bond",
                nav_per_unit=15200.0,
                as_of_date=as_of,
            ),
        ]
        if equity_only:
            return [f for f in funds if f.fund_structure != "Bond"]
        return funds

    def get_fund_holdings(
        self,
        fund_code: str | None = None,
        organ_code: str | None = None,
        as_of_date: date | None = None,
    ) -> list[FundHoldingRecord]:
        """Return deterministic mock stock holdings for equity funds."""
        rep_date = as_of_date or date(2026, 12, 15)
        mock_data: dict[str, list[tuple[str, float, float, float, float]]] = {
            "VESAF": [
                ("FPT", 9.8, 1_200_000, 162_000_000_000.0, 135_000.0),
                ("MBB", 7.5, 4_500_000, 117_000_000_000.0, 26_000.0),
                ("IDC", 5.2, 1_400_000, 81_200_000_000.0, 58_000.0),
            ],
            "DCDS": [
                ("FPT", 10.4, 2_100_000, 283_500_000_000.0, 135_000.0),
                ("HPG", 8.1, 7_800_000, 210_600_000_000.0, 27_000.0),
                ("MWG", 6.9, 2_600_000, 171_600_000_000.0, 66_000.0),
            ],
            "FUEVFVND": [
                ("FPT", 14.5, 12_000_000, 1_620_000_000_000.0, 135_000.0),
                ("MBB", 11.2, 48_000_000, 1_248_000_000_000.0, 26_000.0),
                ("MWG", 10.8, 18_000_000, 1_188_000_000_000.0, 66_000.0),
            ],
        }
        target = (fund_code or "").strip().upper()
        if not target and organ_code:
            for f in self.get_institutional_funds(equity_only=False):
                if f.organ_code == organ_code:
                    target = f.fund_code
                    break
        codes = [target] if target else list(mock_data)
        records: list[FundHoldingRecord] = []
        for code in codes:
            for sym, w, shares, mv, px in mock_data.get(code, []):
                records.append(
                    FundHoldingRecord(
                        fund_code=code,
                        symbol=sym,
                        report_date=rep_date,
                        weight_pct=w,
                        shares_held=shares,
                        market_value=mv,
                        market_price=px,
                    )
                )
        return records

    def get_fund_holdings_history(
        self,
        fund_code: str | None = None,
        organ_code: str | None = None,
        from_month: str = "2021-01",
        to_month: str | None = None,
    ) -> list[FundHoldingRecord]:
        """Return deterministic multi-month top-10 mock holdings for equity funds."""
        sample_dates = [date(2026, 10, 31), date(2026, 11, 30)]
        records: list[FundHoldingRecord] = []
        for idx, rep_date in enumerate(sample_dates):
            month_key = rep_date.strftime("%Y-%m")
            if month_key < from_month or (to_month and month_key > to_month):
                continue
            for item in self.get_fund_holdings(
                fund_code=fund_code,
                organ_code=organ_code,
                as_of_date=rep_date,
            ):
                records.append(
                    item.model_copy(
                        update={
                            "report_date": rep_date,
                            "weight_pct": round((item.weight_pct or 0.0) + idx * 0.2, 4),
                        }
                    )
                )
        return records

    def get_corporate_events(
        self,
        symbol: str,
        from_date: date | None = None,
        to_date: date | None = None,
        event_codes: tuple[str, ...] = ("DIV", "ISS"),
    ) -> list[CorporateEvent]:
        """Return deterministic sample DIV and ISS corporate events."""
        sym = symbol.strip().upper()
        if not sym or sym in ("VNINDEX", "VN30"):
            return []

        sample_events = [
            CorporateEvent(
                symbol=sym,
                event_code="DIV",
                event_name=f"{sym} Cash Dividend 1,500 VND/share",
                ex_date=date(2026, 6, 15),
                record_date=date(2026, 6, 16),
                execution_date=date(2026, 7, 10),
                cash_dividend_per_share=1500.0,
                stock_ratio=0.0,
                issue_price=None,
                raw_json={"source": "mock", "eventCode": "DIV", "ticker": sym},
            ),
            CorporateEvent(
                symbol=sym,
                event_code="ISS",
                event_name=f"{sym} Stock Issue / Bonus 10%",
                ex_date=date(2026, 9, 10),
                record_date=date(2026, 9, 11),
                execution_date=date(2026, 10, 15),
                cash_dividend_per_share=0.0,
                stock_ratio=0.1,
                issue_price=10000.0,
                raw_json={"source": "mock", "eventCode": "ISS", "ticker": sym},
            ),
        ]

        allowed_codes = {c.strip().upper() for c in event_codes if c.strip()}
        filtered: list[CorporateEvent] = []
        for event in sample_events:
            if allowed_codes and event.event_code not in allowed_codes:
                continue
            if from_date is not None and event.ex_date < from_date:
                continue
            if to_date is not None and event.ex_date > to_date:
                continue
            filtered.append(event)
        return filtered
