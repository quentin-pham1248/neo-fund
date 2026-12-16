"""Unit tests for fund.agents.analyzer."""

from datetime import date, timedelta

import pandas as pd

from fund.agents.analyzer import (
    MarketRegimeCalculator,
    VolumeProfileCalculator,
    analyze_ticker,
    count_distribution_days,
    detect_vsa_signals,
)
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


def _make_ohlcv_bars(
    closes: list[float],
    volumes: list[float] | None = None,
    start: date = date(2025, 1, 1),
    spread_pct: float = 0.015,
) -> list[dict]:
    rows = []
    for i, c in enumerate(closes):
        vol = volumes[i] if volumes is not None else 1_000_000.0
        rows.append(
            {
                "trade_date": (start + timedelta(days=i)).isoformat(),
                "open": c * (1.0 - spread_pct * 0.2),
                "high": c * (1.0 + spread_pct),
                "low": c * (1.0 - spread_pct),
                "close": c,
                "volume": vol,
            }
        )
    return rows


def test_count_distribution_days_threshold() -> None:
    # 5 sessions: day 1 drops 0.3% on higher vol (dist), day 2 drops 0.1% (not >0.2%),
    # day 3 drops 0.5% on lower vol (not dist), day 4 drops 0.5% on higher vol (dist)
    closes = [1000.0, 997.0, 996.0, 991.0, 986.0]
    volumes = [100.0, 120.0, 150.0, 110.0, 130.0]
    df = pd.DataFrame(_make_ohlcv_bars(closes, volumes))
    assert count_distribution_days(df, window=25) == 2


def test_detect_vsa_signals_all_patterns() -> None:
    base_closes = [100.0] * 20
    base_vols = [1000.0] * 20
    bars = _make_ohlcv_bars(base_closes, base_vols, spread_pct=0.02)

    # 1. STOPPING_VOLUME: drops below prev low, closes in upper half, volume >= 1.5x MA20
    bars.append(
        {
            "trade_date": (date(2025, 1, 1) + timedelta(days=20)).isoformat(),
            "open": 99.0,
            "high": 100.0,
            "low": 94.0,
            "close": 99.0,  # close_pos = (99-94)/6 = 0.833 >= 0.5
            "volume": 2000.0,
        }
    )
    res_sv = detect_vsa_signals(pd.DataFrame(bars), lookback_bars=1)
    assert "STOPPING_VOLUME" in res_sv["bullish"]

    # 2. EFFORT_TO_RISE_SOS: wide up bar, close > 70% range, vol >= 1.3x MA20
    bars.append(
        {
            "trade_date": (date(2025, 1, 1) + timedelta(days=21)).isoformat(),
            "open": 99.0,
            "high": 106.0,
            "low": 98.5,
            "close": 105.5,  # close_pos = 7/7.5 = 0.933 > 0.70
            "volume": 1800.0,
        }
    )
    res_sos = detect_vsa_signals(pd.DataFrame(bars), lookback_bars=1)
    assert "EFFORT_TO_RISE_SOS" in res_sos["bullish"]

    # 3. UPTHRUST_UT: breaks above prior 5-bar high (106), closes in lower half, high vol
    bars.append(
        {
            "trade_date": (date(2025, 1, 1) + timedelta(days=22)).isoformat(),
            "open": 105.5,
            "high": 109.0,
            "low": 103.0,
            "close": 104.0,  # close_pos = 1/6 = 0.167 <= 0.50
            "volume": 1900.0,
        }
    )
    res_ut = detect_vsa_signals(pd.DataFrame(bars), lookback_bars=1)
    assert "UPTHRUST_UT" in res_ut["bearish"]

    # 4. EFFORT_WITHOUT_RESULT: high volume (>= 1.5x) with narrow spread and tiny move
    bars.append(
        {
            "trade_date": (date(2025, 1, 1) + timedelta(days=23)).isoformat(),
            "open": 104.0,
            "high": 104.6,
            "low": 103.8,
            "close": 104.1,
            "volume": 2200.0,
        }
    )
    res_ewr = detect_vsa_signals(pd.DataFrame(bars), lookback_bars=1)
    assert "EFFORT_WITHOUT_RESULT" in res_ewr["bearish"]

    # 5. NO_SUPPLY: slight down bar, narrow spread, vol < previous 2 sessions
    bars.append(
        {
            "trade_date": (date(2025, 1, 1) + timedelta(days=24)).isoformat(),
            "open": 104.0,
            "high": 104.2,
            "low": 103.5,
            "close": 103.8,
            "volume": 600.0,
        }
    )
    res_ns = detect_vsa_signals(pd.DataFrame(bars), lookback_bars=1)
    assert "NO_SUPPLY" in res_ns["bullish"]

    # 6. NO_DEMAND: weak up bar, narrow spread, vol < previous 2 sessions
    bars.append(
        {
            "trade_date": (date(2025, 1, 1) + timedelta(days=25)).isoformat(),
            "open": 103.8,
            "high": 104.3,
            "low": 103.7,
            "close": 104.1,
            "volume": 400.0,
        }
    )
    res_nd = detect_vsa_signals(pd.DataFrame(bars), lookback_bars=1)
    assert "NO_DEMAND" in res_nd["bearish"]


def test_market_regime_calculator_risk_on() -> None:
    # 355 calendar days (>50 weeks, still in ISO year 2025) so weekly MA50w is populated
    vnindex = _make_series(start_price=1100.0, step=1.2, days=355, volume=800_000)
    # Keep final bar volume steady so a +0.085% move on 2x volume does not trigger EFFORT_WITHOUT_RESULT
    vnindex[-1]["volume"] = 800_000
    vn30 = _make_series(start_price=1150.0, step=1.3, days=355, volume=400_000)
    universe = {
        "AAA": _make_series(start_price=20_000.0, step=50.0, days=70),
        "BBB": _make_series(start_price=30_000.0, step=60.0, days=70),
        "CCC": _make_series(start_price=50_000.0, step=-30.0, days=70),
    }

    calc = MarketRegimeCalculator()
    res = calc.calculate(vnindex, vn30_prices=vn30, universe_prices=universe)
    assert res is not None
    assert res.regime == "RISK_ON"
    assert res.max_margin_allowed == 0.40
    assert res.breadth_pct_above_ma50 is not None
    assert round(res.breadth_pct_above_ma50, 2) == 66.67
    assert res.distribution_days == 0
    assert res.ma20 is not None and res.ma50 is not None and res.ma200 is not None
    assert res.ma10w is not None and res.ma20w is not None and res.ma50w is not None
    assert res.vn30_close is not None

    db_dict = res.to_db_dict()
    assert db_dict["regime"] == "RISK_ON"
    assert db_dict["max_margin_allowed"] == 0.40
    assert db_dict["week_id"].startswith("2025-W")


def test_market_regime_calculator_risk_off_and_neutral() -> None:
    # Downtrend -> VNINDEX < MA50 -> RISK_OFF
    vnindex_down = _make_series(start_price=1350.0, step=-1.5, days=220, volume=900_000)
    calc = MarketRegimeCalculator()
    res_off = calc.calculate(vnindex_down, breadth_pct_above_ma50=25.0)
    assert res_off is not None
    assert res_off.regime == "RISK_OFF"
    assert res_off.max_margin_allowed == 0.0

    # Uptrend above MA50 & MA20, but breadth 40% (30-50%) -> NEUTRAL
    vnindex_up = _make_series(start_price=1100.0, step=1.0, days=120, volume=800_000)
    res_neutral = calc.calculate(vnindex_up, breadth_pct_above_ma50=40.0)
    assert res_neutral is not None
    assert res_neutral.regime == "NEUTRAL"
    assert res_neutral.max_margin_allowed == 0.0


def test_volume_profile_calculator_poc_vah_val_and_zones() -> None:
    # Build 200 bars: 120 bars clustered around 50.0 with high volume (POC & HVN),
    # 20 bars transitioning through 55-60 with low volume (LVN),
    # 60 bars around 65.0 with moderate volume.
    bars: list[dict] = []
    start = date(2025, 1, 1)
    for i in range(120):
        c = 50.0 + (i % 3) * 0.2
        bars.append(
            {
                "trade_date": (start + timedelta(days=i)).isoformat(),
                "open": c - 0.3,
                "high": c + 0.5,
                "low": c - 0.5,
                "close": c,
                "volume": 2_000_000.0,
            }
        )
    for i in range(120, 140):
        c = 52.0 + (i - 120) * 0.65
        bars.append(
            {
                "trade_date": (start + timedelta(days=i)).isoformat(),
                "open": c - 0.2,
                "high": c + 0.3,
                "low": c - 0.3,
                "close": c,
                "volume": 100_000.0,
            }
        )
    for i in range(140, 200):
        c = 65.0 + (i % 3) * 0.2
        bars.append(
            {
                "trade_date": (start + timedelta(days=i)).isoformat(),
                "open": c - 0.3,
                "high": c + 0.5,
                "low": c - 0.5,
                "close": c,
                "volume": 800_000.0,
            }
        )

    vp_calc = VolumeProfileCalculator(num_bins=40, default_lookback_days=250)
    res = vp_calc.calculate("FPT", bars, lookback_days=200)
    assert res is not None
    assert res.symbol == "FPT"
    assert res.bars_used == 200
    assert res.val <= res.poc <= res.vah
    assert 49.0 <= res.poc <= 51.5
    assert len(res.hvn_zones) >= 1
    assert len(res.lvn_zones) >= 1
    assert all("low" in z and "high" in z and "volume" in z for z in res.hvn_zones)

    # Lookback slicing check (last 60 bars only -> around 65.0)
    res_60 = vp_calc.calculate("FPT", bars, lookback_days=60)
    assert res_60 is not None
    assert res_60.bars_used == 60
    assert res_60.poc >= 64.0

    db_dict = res.to_db_dict()
    assert db_dict["symbol"] == "FPT"
    assert db_dict["lookback_days"] == 200
    assert db_dict["poc"] == res.poc


def test_volume_profile_calculator_empty_returns_none() -> None:
    vp_calc = VolumeProfileCalculator()
    assert vp_calc.calculate("FPT", []) is None


def test_analyze_ticker_uses_adjusted_prices_no_false_bearish_on_split() -> None:
    start = date(2025, 1, 1)
    prices: list[dict] = []
    # 60-day steady uptrend in adjusted terms (20.0 -> 25.9),
    # with a 2:1 split on day 50 so unadjusted prices drop 50% from ~50.0 to 25.0.
    for i in range(60):
        adj_c = 20.0 + 0.1 * i
        factor = 2.0 if i < 50 else 1.0
        prices.append(
            {
                "trade_date": (start + timedelta(days=i)).isoformat(),
                "open": adj_c * 0.99 * factor,
                "high": adj_c * 1.01 * factor,
                "low": adj_c * 0.98 * factor,
                "close": adj_c * factor,
                "open_price_adjusted": adj_c * 0.99,
                "highest_price_adjusted": adj_c * 1.01,
                "lowest_price_adjusted": adj_c * 0.98,
                "close_price_adjusted": adj_c,
                "volume": 500_000,
            }
        )

    res = analyze_ticker("FPT", prices)
    assert res is not None
    assert res.last_close == 25.9
    assert res.ma20 is not None and res.ma50 is not None
    assert res.last_close > res.ma20 > res.ma50
    assert res.high_52w is not None and res.high_52w < 27.0
    assert res.signal != "BEARISH"
    assert res.score > 50.0
    assert "Below MA20" not in res.rationale
    assert "Below MA50" not in res.rationale

    # Without adjusted columns, the 50% unadjusted drop on split date causes a false BEARISH signal
    unadjusted_only = [
        {k: v for k, v in p.items() if not k.endswith("_adjusted")}
        for p in prices
    ]
    res_unadj = analyze_ticker("FPT", unadjusted_only)
    assert res_unadj is not None
    assert res_unadj.score < 50.0
    assert "Below MA20" in res_unadj.rationale
    assert "Below MA50" in res_unadj.rationale


def test_analyze_ticker_falls_back_to_adj_close() -> None:
    start = date(2025, 1, 1)
    prices: list[dict] = []
    for i in range(60):
        adj_c = 30.0 + 0.15 * i
        factor = 1.5 if i < 55 else 1.0
        prices.append(
            {
                "trade_date": (start + timedelta(days=i)).isoformat(),
                "open": adj_c * factor,
                "high": adj_c * 1.01 * factor,
                "low": adj_c * 0.99 * factor,
                "close": adj_c * factor,
                "adj_close": adj_c,
                "volume": 300_000,
            }
        )

    res = analyze_ticker("MBB", prices)
    assert res is not None
    assert res.last_close == 30.0 + 0.15 * 59
    assert res.ma20 is not None and res.last_close > res.ma20
    assert res.signal != "BEARISH"


def test_volume_profile_calculator_uses_adjusted_prices() -> None:
    start = date(2025, 1, 1)
    bars: list[dict] = []
    # First 40 bars: unadjusted around 100.0 (pre-2:1 split), adjusted around 50.0.
    # Last 20 bars: both unadjusted and adjusted around 50.0.
    for i in range(60):
        adj_c = 50.0 + (i % 3) * 0.2
        factor = 2.0 if i < 40 else 1.0
        bars.append(
            {
                "trade_date": (start + timedelta(days=i)).isoformat(),
                "open": (adj_c - 0.3) * factor,
                "high": (adj_c + 0.5) * factor,
                "low": (adj_c - 0.5) * factor,
                "close": adj_c * factor,
                "open_price_adjusted": adj_c - 0.3,
                "highest_price_adjusted": adj_c + 0.5,
                "lowest_price_adjusted": adj_c - 0.5,
                "close_price_adjusted": adj_c,
                "volume": 1_000_000.0,
            }
        )

    vp_calc = VolumeProfileCalculator(num_bins=20, default_lookback_days=250)
    res = vp_calc.calculate("FPT", bars, lookback_days=60)
    assert res is not None
    assert 49.0 <= res.val <= res.poc <= res.vah <= 51.5
