"""Tests for institutional equity fund & holdings collection."""

from __future__ import annotations

from datetime import date

import httpx

from fund.agents.fund_collector import InstitutionalFundCollector
from fund.cli import _InMemoryRepository
from fund.providers.mock_provider import MockMarketDataProvider
from fund.providers.vietcap_provider import VietcapProvider


def test_vietcap_provider_filters_bond_funds_and_parses_holdings() -> None:
    captured_auth: list[str | None] = []

    def handler(request: httpx.Request) -> httpx.Response:
        captured_auth.append(request.headers.get("Authorization"))
        if request.url.path.endswith("/v1/funds"):
            return httpx.Response(
                200,
                json={
                    "successful": True,
                    "data": [
                        {
                            "organCode": "2250946",
                            "ticker": "ABBF",
                            "organNameVi": "Quỹ Đầu tư TP An Bình",
                            "organNameEn": "An Binh Bond Fund",
                            "tag": "ABBF",
                        },
                        {
                            "organCode": "2806672",
                            "ticker": "ABEF",
                            "organNameVi": "Quỹ Đầu tư Cổ phiếu An Bình Thịnh Vượng",
                            "organNameEn": "An Binh Prosperity Stock Investment Fund",
                            "tag": "ABEF",
                        },
                        {
                            "organCode": "9999999",
                            "ticker": "BONDX",
                            "organNameVi": "Quỹ Đầu tư Trái phiếu X",
                            "fundStructure": "Bond",
                        },
                    ],
                },
            )
        if request.url.path.endswith("/v1/funds/2806672/holding"):
            return httpx.Response(
                200,
                json={
                    "successful": True,
                    "data": [
                        {
                            "assetTicker": "FPT",
                            "endDate": "2026-12-15",
                            "marketPrice": 135000.0,
                            "assetIcbCodeLv2": "9500",
                            "quantity": 100000,
                            "marketValue": 13500000000.0,
                            "percentHolding": 8.5,
                            "changeVolume": 5000,
                            "changePercent": 0.4,
                        }
                    ],
                },
            )
        return httpx.Response(404, json={"successful": False})

    client = httpx.Client(transport=httpx.MockTransport(handler))
    provider = VietcapProvider(
        rate_limit_sec=0.0,
        client=client,
        access_token="test-jwt-token",
    )
    provider.set_access_token("test-jwt-token")

    equity_funds = provider.get_institutional_funds(equity_only=True)
    assert [f.fund_code for f in equity_funds] == ["ABEF"]
    assert equity_funds[0].organ_code == "2806672"

    holdings = provider.get_fund_holdings(fund_code="ABEF", organ_code="2806672")
    assert len(holdings) == 1
    assert holdings[0].symbol == "FPT"
    assert holdings[0].report_date == date(2026, 12, 15)
    assert holdings[0].weight_pct == 8.5
    assert holdings[0].shares_held == 100000.0
    assert holdings[0].market_value == 13500000000.0
    assert holdings[0].icb_code == "9500"
    assert all(auth == "Bearer test-jwt-token" for auth in captured_auth)


def test_mock_provider_and_collector_sync_equity_funds_only() -> None:
    provider = MockMarketDataProvider()
    repo = _InMemoryRepository()
    collector = InstitutionalFundCollector(provider=provider, repository=repo)

    result = collector.sync_funds(as_of_date=date(2026, 12, 15), history=False)
    assert result.errors == []
    assert result.funds_synced == 3
    assert result.holdings_synced == 9
    assert "ABBF" not in repo.institutional_funds
    assert set(repo.institutional_funds.keys()) == {"VESAF", "DCDS", "FUEVFVND"}

    fpt_holdings = repo.get_fund_holdings(symbol="FPT")
    assert len(fpt_holdings) == 3

    hist_repo = _InMemoryRepository()
    hist_collector = InstitutionalFundCollector(provider=provider, repository=hist_repo)
    hist_result = hist_collector.sync_funds(as_of_date=date(2026, 12, 15), history=True)
    assert hist_result.errors == []
    assert hist_result.funds_synced == 3
    assert hist_result.holdings_synced == 18

    filtered_repo = _InMemoryRepository()
    filtered_collector = InstitutionalFundCollector(provider=provider, repository=filtered_repo)
    filtered_result = filtered_collector.sync_funds(fund_codes=["VESAF"], history=False)
    assert filtered_result.funds_synced == 1
    assert filtered_result.holdings_synced == 3


def test_vietcap_provider_parses_holdings_history_and_skips_other() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        if "/v1/funds/2806672/holding/history" in str(request.url):
            assert request.url.params.get("fromMonth") == "2024-09"
            assert request.url.params.get("toMonth") == "2026-12"
            assert request.url.params.get("type") == "1"
            return httpx.Response(
                200,
                json={
                    "successful": True,
                    "data": {
                        "assetTickers": ["ABB", "TCB"],
                        "data": [
                            {
                                "date": "2026-11-30",
                                "holdings": {
                                    "ABB": {
                                        "quantity": 145215,
                                        "portfolioWeight": 0.0689,
                                        "marketValue": 2613870000.0,
                                    },
                                    "Khác": {
                                        "quantity": 754900,
                                        "portfolioWeight": 0.25,
                                        "marketValue": 1000000000.0,
                                    },
                                },
                            },
                            {
                                "date": "2026-10-31",
                                "holdings": {
                                    "TCB": {
                                        "quantity": 104250,
                                        "portfolioWeight": 0.0559,
                                        "marketValue": 2121487500.0,
                                    }
                                },
                            },
                        ],
                    },
                },
            )
        return httpx.Response(404, json={"successful": False})

    client = httpx.Client(transport=httpx.MockTransport(handler))
    provider = VietcapProvider(
        rate_limit_sec=0.0,
        client=client,
        access_token="Bearer test-jwt-token",
    )
    records = provider.get_fund_holdings_history(
        fund_code="ABEF",
        organ_code="2806672",
        from_month="2024-09",
        to_month="2026-12",
    )
    assert len(records) == 2
    assert {r.symbol for r in records} == {"ABB", "TCB"}
    abb = next(r for r in records if r.symbol == "ABB")
    assert abb.report_date == date(2026, 11, 30)
    assert abb.weight_pct == 6.89
    assert abb.shares_held == 145215.0
    assert abb.market_value == 2613870000.0
