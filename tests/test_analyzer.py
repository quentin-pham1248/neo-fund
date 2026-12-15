"""Unit tests for fund.agents.analyzer."""

from datetime import date, timedelta

from fund.agents.analyzer import analyze_ticker
from fund.providers import MockMarketDataProvider


def _make_series(start_price: float, step: float, days: int = 260, volume: int = 500_000) -> list[dict]:
    start = date(2025, 1, 1)
    rows = []
    for i in range(days):
        close = max(1_000.0, start_price + step * i)
        rows.append(
            {
                "trade_date": (start + timedelta(days=i)).isoformat(),
                "open": close * 0.99,
                "high": close * 1.01,
                "low": close * 0.98,
                "close": close,
                "volume": volume * 2 if i == days - 1 else volume,
            }
        )
    return rows


def test_analyze_ticker_bullish_uptrend() -> None:
    prices = _make_series(start_price=30_000.0, step=150.0, days=260)
    fundamentals = [
        {"period_type": "Q", "year": 2025, "quarter": 4, "pe": 11.0, "pb": 1.6, "roe": 0.22}
    ]
    res = analyze_ticker("IDC", prices, fundamentals)
    assert res is not None
    assert res.symbol == "IDC"
    assert res.ma20 is not None
    assert res.ma50 is not None
    assert res.ma200 is not None
    assert res.last_close > res.ma20 > res.ma50 > res.ma200
    assert res.rsi14 is not None
    assert res.volume_ratio is not None and res.volume_ratio > 1.5
    assert 65.0 <= res.score <= 100.0
    assert res.signal == "BULLISH"


def test_analyze_ticker_bearish_downtrend() -> None:
    prices = _make_series(start_price=80_000.0, step=-200.0, days=260)
    fundamentals = [
        {"period_type": "Q", "year": 2025, "quarter": 4, "pe": 45.0, "pb": 5.0, "roe": 0.02}
    ]
    res = analyze_ticker("BAD", prices, fundamentals)
    assert res is not None
    assert 0.0 <= res.score <= 35.0
    assert res.signal == "BEARISH"


def test_analyze_ticker_short_history_handles_none_indicators() -> None:
    prices = _make_series(start_price=40_000.0, step=100.0, days=10)
    res = analyze_ticker("NEW", prices, [])
    assert res is not None
    assert res.ma20 is None
    assert res.ma50 is None
    assert res.ma200 is None
    assert res.rsi14 is None
    assert res.signal == "NEUTRAL"


def test_analyze_ticker_with_mock_provider() -> None:
    provider = MockMarketDataProvider()
    prices = provider.get_daily_prices("IDC", date(2025, 1, 1), date(2026, 3, 1))
    fundamentals = provider.get_fundamentals("IDC", start_year=2024)
    res = analyze_ticker("IDC", prices, fundamentals)
    assert res is not None
    assert 0.0 <= res.score <= 100.0
    assert res.signal in ("BULLISH", "NEUTRAL", "BEARISH")
    db_dict = res.to_db_dict()
    assert db_dict["symbol"] == "IDC"
    assert db_dict["score"] == res.score
