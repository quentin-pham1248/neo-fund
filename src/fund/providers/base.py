"""Base models and abstract interface for market data providers."""

from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import date
from typing import Any, Literal

from pydantic import BaseModel, Field


class TickerInfo(BaseModel):
    """Metadata for a listed equity ticker or market index."""

    symbol: str
    name: str | None = None
    exchange: str | None = None
    sector: str | None = None
    industry: str | None = None
    is_vn30: bool = False
    is_vn100: bool = False
    is_watchlist: bool = False
    is_benchmark: bool = False


class DailyPrice(BaseModel):
    """Daily OHLCV and full Vietcap trading bar for a ticker or index."""

    symbol: str
    trade_date: date
    open: float | None = None
    high: float | None = None
    low: float | None = None
    close: float
    volume: int = 0
    value: float | None = None
    adj_close: float | None = None
    market_cap: float | None = None
    total_shares: float | None = None
    ceiling_price: float | None = None
    floor_price: float | None = None
    reference_price: float | None = None
    match_price: float | None = None
    price_change: float | None = None
    percent_price_change: float | None = None
    average_price: float | None = None
    reference_price_adjusted: float | None = None
    open_price_adjusted: float | None = None
    close_price_adjusted: float | None = None
    highest_price_adjusted: float | None = None
    lowest_price_adjusted: float | None = None
    average_price_adjusted: float | None = None
    price_change_adjusted: float | None = None
    percent_price_change_adjusted: float | None = None
    total_match_volume: float | None = None
    total_match_value: float | None = None
    total_deal_volume: float | None = None
    total_deal_value: float | None = None
    total_buy_trade: float | None = None
    total_buy_trade_volume: float | None = None
    total_sell_trade: float | None = None
    total_sell_trade_volume: float | None = None
    total_buy_unmatched_volume: float | None = None
    total_sell_unmatched_volume: float | None = None
    foreign_buy_volume_total: float | None = None
    foreign_buy_value_total: float | None = None
    foreign_sell_volume_total: float | None = None
    foreign_sell_value_total: float | None = None
    foreign_net_volume_total: float | None = None
    foreign_net_value_total: float | None = None
    foreign_owned_percentage: float | None = None


class FinancialMetric(BaseModel):
    """Dictionary entry mapping a Vietcap financial statement field_code to its label."""

    section: str
    field_code: str
    title_vi: str | None = None
    title_en: str | None = None
    level: int | None = None
    parent: str | None = None


class FundamentalRecord(BaseModel):
    """Quarterly or annual financial statement and ratio record."""

    symbol: str
    period_type: Literal["Q", "Y"]
    year: int = Field(ge=2021)
    quarter: int = Field(default=0, ge=0, le=4)
    report_date: date | None = None
    revenue: float | None = None
    net_income: float | None = None
    total_assets: float | None = None
    total_equity: float | None = None
    total_debt: float | None = None
    cfo: float | None = None
    eps: float | None = None
    pe: float | None = None
    pb: float | None = None
    roe: float | None = None
    roa: float | None = None
    debt_to_equity: float | None = None
    gross_margin: float | None = None
    net_margin: float | None = None
    raw_json: dict[str, Any] | None = None


class InstitutionalFund(BaseModel):
    """Metadata and latest NAV snapshot for an institutional mutual/ETF fund."""

    fund_code: str
    organ_code: str | None = None
    fund_name: str | None = None
    fund_name_en: str | None = None
    fund_type: str | None = None
    fund_structure: str | None = None
    management_company: str | None = None
    nav_per_unit: float | None = None
    total_nav: float | None = None
    as_of_date: date | None = None
    raw_json: dict[str, Any] | None = None


class FundHoldingRecord(BaseModel):
    """Stock holding position reported by an institutional fund."""

    fund_code: str
    symbol: str
    report_date: date
    weight_pct: float | None = None
    shares_held: float | None = None
    market_value: float | None = None
    change_shares: float | None = None
    change_weight_pct: float | None = None
    market_price: float | None = None
    icb_code: str | None = None
    raw_json: dict[str, Any] | None = None


class CorporateEvent(BaseModel):
    """Corporate action event (dividend, bonus, split, rights issue) for a listed ticker."""

    symbol: str
    event_code: str
    event_name: str | None = None
    ex_date: date
    record_date: date | None = None
    execution_date: date | None = None
    cash_dividend_per_share: float = 0.0
    stock_ratio: float = 0.0
    issue_price: float | None = None
    raw_json: dict[str, Any] | None = None


class MarketDataProvider(ABC):
    """Abstract interface for fetching Vietnamese equity market data."""

    @abstractmethod
    def get_index_members(self, index_name: str) -> list[TickerInfo]:
        """Return constituent tickers for an index (e.g. VNINDEX, VN30, VN100)."""

    @abstractmethod
    def get_daily_prices(
        self,
        symbol: str,
        start_date: date,
        end_date: date | None = None,
    ) -> list[DailyPrice]:
        """Return daily OHLCV bars for ``symbol`` between ``start_date`` and ``end_date``."""

    @abstractmethod
    def get_fundamentals(
        self,
        symbol: str,
        start_year: int = 2021,
    ) -> list[FundamentalRecord]:
        """Return quarterly and annual fundamental records from ``start_year`` onward."""

    def get_institutional_funds(self, *, equity_only: bool = True) -> list[InstitutionalFund]:
        """Return institutional funds (equity/ETF funds by default, excluding bond funds)."""
        raise NotImplementedError

    def get_fund_holdings(
        self,
        fund_code: str | None = None,
        organ_code: str | None = None,
        as_of_date: date | None = None,
    ) -> list[FundHoldingRecord]:
        """Return stock holdings for an institutional fund (or all funds if supported)."""
        raise NotImplementedError

    def get_fund_holdings_history(
        self,
        fund_code: str | None = None,
        organ_code: str | None = None,
        from_month: str = "2021-01",
        to_month: str | None = None,
    ) -> list[FundHoldingRecord]:
        """Return historical monthly top-10 stock holdings for an institutional fund."""
        raise NotImplementedError

    def get_corporate_events(
        self,
        symbol: str,
        from_date: date | None = None,
        to_date: date | None = None,
        event_codes: tuple[str, ...] = ("DIV", "ISS"),
    ) -> list[CorporateEvent]:
        """Return corporate events (dividends, issues, splits) for ``symbol``."""
        return []
