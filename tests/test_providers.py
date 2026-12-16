"""Unit tests for MockMarketDataProvider and VietcapProvider."""

from __future__ import annotations

import json
from datetime import date, datetime, timezone

import httpx
import pytest

from fund.agents.collector import DataCollector
from fund.config import Settings
from fund.providers import (
    DailyPrice,
    FundamentalRecord,
    MarketDataProvider,
    MockMarketDataProvider,
    TickerInfo,
    VietcapProvider,
)
from fund.providers.base import CorporateEvent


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

    def test_get_corporate_events(self) -> None:
        provider = MockMarketDataProvider()
        events = provider.get_corporate_events("FPT")
        assert len(events) == 2
        assert all(isinstance(e, CorporateEvent) for e in events)
        assert {e.event_code for e in events} == {"DIV", "ISS"}
        div = next(e for e in events if e.event_code == "DIV")
        assert div.cash_dividend_per_share == 1500.0
        iss = next(e for e in events if e.event_code == "ISS")
        assert iss.stock_ratio == pytest.approx(0.1)
        assert iss.issue_price == 10000.0

        div_only = provider.get_corporate_events("FPT", event_codes=("DIV",))
        assert [e.event_code for e in div_only] == ["DIV"]

        windowed = provider.get_corporate_events(
            "FPT",
            from_date=date(2026, 7, 1),
            to_date=date(2026, 12, 31),
        )
        assert [e.event_code for e in windowed] == ["ISS"]
        assert provider.get_corporate_events("VNINDEX") == []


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

    def test_get_corporate_events_parsing_and_params(self) -> None:
        captured_params: dict[str, str] = {}

        def handler(request: httpx.Request) -> httpx.Response:
            assert request.url.path.endswith("/events")
            captured_params.update(dict(request.url.params))
            return httpx.Response(
                200,
                json={
                    "data": {
                        "content": [
                            {
                                "ticker": "FPT",
                                "eventCode": "DIV",
                                "eventName": "Cash dividend 2026",
                                "exRightDate": "2026-06-15T00:00:00",
                                "recordDate": "20260616",
                                "executionDate": "2026-07-10",
                                "cashDividend": 2000,
                            },
                            {
                                "ticker": "FPT",
                                "eventCode": "ISS",
                                "eventName": "Stock dividend 10:2",
                                "exDate": "2026-09-10",
                                "recordDate": "2026-09-11",
                                "issueDate": "2026-10-15",
                                "stockRatio": "10:2",
                                "issuePrice": 10000,
                            },
                            {
                                "ticker": "FPT",
                                "eventCode": "ISS",
                                "eventName": "Bonus 15%",
                                "exDate": "2026-11-05",
                                "bonusRatio": "15%",
                            },
                        ]
                    }
                },
            )

        provider = self._make_mock_provider(handler)
        events = provider.get_corporate_events(
            "fpt",
            from_date=date(2026, 1, 1),
            to_date=date(2026, 12, 31),
            event_codes=("DIV", "ISS"),
        )
        assert captured_params["ticker"] == "FPT"
        assert captured_params["fromDate"] == "20260101"
        assert captured_params["toDate"] == "20261231"
        assert captured_params["eventCode"] == "DIV,ISS"
        assert "page" in captured_params
        assert "size" in captured_params

        assert len(events) == 3
        assert events[0].ex_date == date(2026, 6, 15)
        assert events[0].record_date == date(2026, 6, 16)
        assert events[0].execution_date == date(2026, 7, 10)
        assert events[0].cash_dividend_per_share == 2000.0
        assert events[1].execution_date == date(2026, 10, 15)
        assert events[1].stock_ratio == pytest.approx(0.2)
        assert events[1].issue_price == 10000.0
        assert events[2].stock_ratio == pytest.approx(0.15)

    @pytest.mark.parametrize(
        "payload",
        [
            None,
            "unexpected-string",
            {"data": "bad-shape"},
            {"data": {"content": ["not-a-dict", {"ticker": "FPT"}]}},
        ],
    )
    def test_get_corporate_events_unexpected_payload_shapes(self, payload: object) -> None:
        def handler(request: httpx.Request) -> httpx.Response:
            return httpx.Response(200, json=payload)

        provider = self._make_mock_provider(handler)
        assert provider.get_corporate_events("FPT") == []

    def test_get_corporate_events_vietcap_iq_live_shape_and_pagination(self) -> None:
        pages_requested: list[str] = []

        def handler(request: httpx.Request) -> httpx.Response:
            params = dict(request.url.params)
            assert "fromDate" in params
            assert "toDate" in params
            page = params.get("page", "0")
            pages_requested.append(page)
            if page == "0":
                return httpx.Response(
                    200,
                    json={
                        "data": {
                            "totalPages": 2,
                            "content": [
                                {
                                    "ticker": "FPT",
                                    "eventCode": "DIV",
                                    "eventNameVi": "Trả cổ tức bằng tiền mặt",
                                    "eventTitleVi": "Trả cổ tức bằng tiền mặt - Đợt 1 2026 - 1,000 VND",
                                    "exrightDate": "2026-11-27T00:00:00",
                                    "recordDate": "2026-11-30T00:00:00",
                                    "payoutDate": "2026-12-10T00:00:00",
                                    "valuePerShare": 1000.0,
                                    "exerciseRatio": 0.1,
                                }
                            ],
                        }
                    },
                )
            return httpx.Response(
                200,
                json={
                    "data": {
                        "totalPages": 2,
                        "content": [
                            {
                                "ticker": "FPT",
                                "eventCode": "ISS",
                                "eventNameVi": "Phát hành cổ phiếu",
                                "eventTitleVi": "Phát hành cổ phiếu - Cổ phiếu thưởng tỉ lệ 10.0%",
                                "exrightDate": "2026-09-21T00:00:00",
                                "recordDate": "2026-09-22T00:00:00",
                                "listingDate": "2026-11-12T00:00:00",
                                "exerciseRatio": 0.1,
                            }
                        ],
                    }
                },
            )

        provider = self._make_mock_provider(handler)
        events = provider.get_corporate_events("FPT")
        assert pages_requested == ["0", "1"]
        assert len(events) == 2

        div_ev, iss_ev = events
        assert div_ev.event_code == "DIV"
        assert div_ev.event_name == "Trả cổ tức bằng tiền mặt - Đợt 1 2026 - 1,000 VND"
        assert div_ev.ex_date == date(2026, 11, 27)
        assert div_ev.record_date == date(2026, 11, 30)
        assert div_ev.execution_date == date(2026, 12, 10)
        assert div_ev.cash_dividend_per_share == 1000.0
        assert div_ev.stock_ratio == 0.0

        assert iss_ev.event_code == "ISS"
        assert iss_ev.ex_date == date(2026, 9, 21)
        assert iss_ev.execution_date == date(2026, 11, 12)
        assert iss_ev.cash_dividend_per_share == 0.0
        assert iss_ev.stock_ratio == pytest.approx(0.1)


class _FakeCollectorRepo:
    def __init__(self, events_by_symbol: dict[str, list[dict]] | None = None) -> None:
        self.upserted_tickers: list[dict] = []
        self.upserted_prices: list[dict] = []
        self.upserted_events: list[dict] = []
        self.events_by_symbol = events_by_symbol or {}

    def get_tickers(self, only_watchlist: bool = False) -> list[dict]:
        return [{"symbol": "FPT", "is_benchmark": False}]

    def upsert_tickers(self, rows: list[dict]) -> int:
        self.upserted_tickers.extend(rows)
        return len(rows)

    def get_prices(self, symbol: str) -> list[dict]:
        return [{"symbol": symbol, "trade_date": "2026-06-14"}]

    def upsert_prices(self, rows: list[dict]) -> int:
        self.upserted_prices.extend(rows)
        return len(rows)

    def upsert_fundamentals(self, rows: list[dict]) -> int:
        return len(rows)

    def upsert_corporate_events(self, rows: list[dict]) -> int:
        self.upserted_events.extend(rows)
        return len(rows)

    def get_corporate_events(
        self,
        symbol: str | None = None,
        start_date: date | None = None,
        end_date: date | None = None,
    ) -> list[dict]:
        return self.events_by_symbol.get((symbol or "").upper(), [])


class TestDataCollectorCorporateEvents:
    def test_sync_corporate_events_upserts(self) -> None:
        repo = _FakeCollectorRepo()
        collector = DataCollector(
            provider=MockMarketDataProvider(),
            repository=repo,  # type: ignore[arg-type]
            settings=Settings(backfill_start_date=date(2026, 1, 1)),
        )
        count = collector.sync_corporate_events(symbols=["FPT"])
        assert count == 2
        assert len(repo.upserted_events) == 2
        assert {e["event_code"] for e in repo.upserted_events} == {"DIV", "ISS"}

    def test_sync_daily_backfills_on_corporate_event(self) -> None:
        repo = _FakeCollectorRepo(
            events_by_symbol={"FPT": [{"symbol": "FPT", "ex_date": "2026-06-15"}]}
        )
        collector = DataCollector(
            provider=MockMarketDataProvider(),
            repository=repo,  # type: ignore[arg-type]
            settings=Settings(backfill_start_date=date(2026, 6, 1)),
        )
        result = collector.sync_daily(
            as_of_date=date(2026, 6, 16),
            symbols=["FPT"],
            include_fundamentals=False,
        )
        assert result.prices_synced > 5
        assert repo.upserted_prices[0]["trade_date"] == date(2026, 6, 1)
