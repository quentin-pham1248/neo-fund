"""Unit tests for MockMarketDataProvider and VietcapProvider."""

from __future__ import annotations

import json
from datetime import date, datetime, timezone

import httpx
import pytest

from fund.providers import (
    DailyPrice,
    FundamentalRecord,
    MarketDataProvider,
    MockMarketDataProvider,
    TickerInfo,
    VietcapProvider,
)


class TestMockMarketDataProvider:
    def test_implements_abc(self) -> None:
        provider = MockMarketDataProvider()
        assert isinstance(provider, MarketDataProvider)

    def test_get_index_members(self) -> None:
        provider = MockMarketDataProvider()
        vn30 = provider.get_index_members("VN30")
        vn100 = provider.get_index_members("VN100")
        vnindex = provider.get_index_members("VNINDEX")

        assert len(vn30) > 0
        assert all(isinstance(t, TickerInfo) and t.is_vn30 for t in vn30)
        assert len(vn100) >= len(vn30)
        assert all(t.is_vn100 for t in vn100)
        assert any(t.symbol == "VNINDEX" and t.is_benchmark for t in vnindex)

        with pytest.raises(ValueError, match="Unsupported index_name"):
            provider.get_index_members("INVALID")

    def test_get_daily_prices(self) -> None:
        provider = MockMarketDataProvider()
        prices = provider.get_daily_prices("IDC", date(2021, 1, 1), date(2021, 2, 15))
        assert len(prices) > 25
        assert all(isinstance(p, DailyPrice) for p in prices)
        assert prices[0].symbol == "IDC"
        assert prices[0].trade_date >= date(2021, 1, 1)
        assert prices[-1].trade_date <= date(2021, 2, 15)
        assert all(p.low <= p.close <= p.high for p in prices if p.low and p.high)
        assert all(p.volume > 0 for p in prices)

        assert provider.get_daily_prices("IDC", date(2024, 5, 10), date(2024, 5, 1)) == []

    def test_get_fundamentals(self) -> None:
        provider = MockMarketDataProvider()
        records = provider.get_fundamentals("FPT", start_year=2021)
        assert len(records) > 0
        assert all(isinstance(r, FundamentalRecord) for r in records)
        assert all(r.year >= 2021 for r in records)

        annual = [r for r in records if r.period_type == "Y"]
        quarterly = [r for r in records if r.period_type == "Q"]
        assert len(annual) > 0
        assert len(quarterly) > 0
        assert all(r.quarter == 0 for r in annual)
        assert all(1 <= r.quarter <= 4 for r in quarterly)


def _ts(d: date) -> str:
    return str(int(datetime(d.year, d.month, d.day, tzinfo=timezone.utc).timestamp()))


class TestVietcapProvider:
    def _make_mock_provider(self, handler) -> VietcapProvider:
        transport = httpx.MockTransport(handler)
        client = httpx.Client(transport=transport)
        return VietcapProvider(rate_limit_sec=0.0, backoff_base=0.0, client=client)

    def test_get_index_members_and_all_symbols(self) -> None:
        def handler(request: httpx.Request) -> httpx.Response:
            path = request.url.path
            if path.endswith("/symbols/getByGroup"):
                group = request.url.params.get("group")
                if group == "VN30":
                    return httpx.Response(200, json=[{"symbol": "FPT"}, {"symbol": "MBB"}])
                if group == "VN100":
                    return httpx.Response(
                        200,
                        json=[{"symbol": "FPT"}, {"symbol": "MBB"}, {"symbol": "KBC"}],
                    )
            if path.endswith("/symbols/getAll"):
                return httpx.Response(
                    200,
                    json=[
                        {
                            "symbol": "FPT",
                            "type": "STOCK",
                            "board": "HOSE",
                            "enOrganName": "FPT Corporation",
                        },
                        {
                            "symbol": "MBB",
                            "type": "STOCK",
                            "board": "HOSE",
                            "enOrganName": "MB Bank",
                        },
                        {
                            "symbol": "KBC",
                            "type": "STOCK",
                            "board": "HOSE",
                            "enOrganName": "Kinh Bac",
                        },
                        {
                            "symbol": "IDC",
                            "type": "STOCK",
                            "board": "HNX",
                            "enOrganName": "IDICO Corporation",
                        },
                    ],
                )
            return httpx.Response(404)

        provider = self._make_mock_provider(handler)
        vn30 = provider.get_index_members("VN30")
        assert [t.symbol for t in vn30] == ["FPT", "MBB"]
        assert all(t.is_vn30 and t.is_vn100 for t in vn30)
        assert vn30[0].name == "FPT Corporation"
        assert vn30[0].exchange == "HOSE"

        vn100 = provider.get_index_members("VN100")
        assert [t.symbol for t in vn100] == ["FPT", "KBC", "MBB"]
        kbc = next(t for t in vn100 if t.symbol == "KBC")
        assert not kbc.is_vn30 and kbc.is_vn100

        vnindex = provider.get_index_members("VNINDEX")
        symbols = [t.symbol for t in vnindex]
        assert "VNINDEX" in symbols
        assert "FPT" in symbols
        assert "IDC" not in symbols  # HNX stock excluded from HOSE VNINDEX

    def test_get_daily_prices_parsing_and_filtering(self) -> None:
        def handler(request: httpx.Request) -> httpx.Response:
            assert request.url.path.endswith("/chart/OHLCChart/gap-chart")
            body = json.loads(request.content.decode("utf-8"))
            assert body["symbols"] == ["IDC"]
            assert body["timeFrame"] == "ONE_DAY"
            return httpx.Response(
                200,
                json=[
                    {
                        "symbol": "IDC",
                        "t": [
                            _ts(date(2024, 1, 2)),
                            _ts(date(2024, 1, 3)),
                            _ts(date(2024, 1, 4)),
                        ],
                        "o": [50000, 50500, 51000],
                        "h": [51000, 51200, 52000],
                        "l": [49500, 50000, 50800],
                        "c": [50500, 51000, 51800],
                        "v": [100000, 120000, 150000],
                        "accumulatedValue": [5.05e9, 6.12e9, 7.77e9],
                    }
                ],
            )

        provider = self._make_mock_provider(handler)
        prices = provider.get_daily_prices("IDC", date(2024, 1, 3), date(2024, 1, 4))
        assert len(prices) == 2
        assert prices[0].trade_date == date(2024, 1, 3)
        assert prices[0].close == 51000.0
        assert prices[0].volume == 120000
        assert prices[1].trade_date == date(2024, 1, 4)
        assert prices[1].value == 7.77e9

    def test_get_fundamentals_merges_statements_and_stats(self) -> None:
        def handler(request: httpx.Request) -> httpx.Response:
            path = request.url.path
            if path.endswith("/financial-statement"):
                return httpx.Response(
                    200,
                    json={
                        "successful": True,
                        "data": {
                            "years": [
                                {
                                    "yearReport": 2020,
                                    "lengthReport": 5,
                                    "isa3": 100.0,
                                    "isa22": 10.0,
                                },
                                {
                                    "yearReport": 2024,
                                    "lengthReport": 5,
                                    "isa3": 8500000000000.0,
                                    "isa22": 1900000000000.0,
                                    "isa23": 5000.0,
                                },
                            ],
                            "quarters": [
                                {
                                    "yearReport": 2024,
                                    "lengthReport": 4,
                                    "isa3": 2100000000000.0,
                                    "isa22": 500000000000.0,
                                    "isa23": 1200.0,
                                }
                            ],
                        },
                    },
                )
            if path.endswith("/statistics-financial"):
                return httpx.Response(
                    200,
                    json={
                        "successful": True,
                        "data": [
                            {
                                "yearReport": 2024,
                                "quarter": 4,
                                "pe": 9.1,
                                "pb": 2.2,
                                "roe": 0.25,
                                "roa": 0.08,
                                "debtToEquity": 1.4,
                                "grossMargin": 0.35,
                                "afterTaxProfitMargin": 0.23,
                            },
                            {
                                "yearReport": 2024,
                                "quarter": 5,
                                "pe": 8.9,
                                "pb": 2.1,
                                "roe": 0.26,
                                "roa": 0.085,
                                "debtToEquity": 1.35,
                                "grossMargin": 0.36,
                                "afterTaxProfitMargin": 0.24,
                            },
                        ],
                    },
                )
            return httpx.Response(404)

        provider = self._make_mock_provider(handler)
        records = provider.get_fundamentals("IDC", start_year=2021)
        assert len(records) == 2

        q4 = next(r for r in records if r.period_type == "Q")
        assert q4.year == 2024 and q4.quarter == 4
        assert q4.revenue == 2100000000000.0
        assert q4.net_income == 500000000000.0
        assert q4.eps == 1200.0
        assert q4.pe == 9.1
        assert q4.roe == 0.25

        yr = next(r for r in records if r.period_type == "Y")
        assert yr.year == 2024 and yr.quarter == 0
        assert yr.pe == 8.9
        assert yr.debt_to_equity == 1.35

    def test_retries_on_503_and_raises_on_404(self) -> None:
        calls = {"count": 0}

        def handler(request: httpx.Request) -> httpx.Response:
            calls["count"] += 1
            if request.url.path.endswith("/missing"):
                return httpx.Response(404, json={"error": "not found"})
            if calls["count"] < 3:
                return httpx.Response(503, json={"error": "busy"})
            return httpx.Response(200, json={"data": {"ticker": "IDC"}})

        provider = self._make_mock_provider(handler)
        profile = provider.get_company_profile("IDC")
        assert profile["ticker"] == "IDC"
        assert calls["count"] == 3

        with pytest.raises(httpx.HTTPStatusError):
            provider._request_json("GET", "https://iq.vietcap.com.vn/missing")
