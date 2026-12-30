"""Unit tests for fund.agents.profiler (Pure P&V StockProfiler)."""

from __future__ import annotations

import math
from datetime import date, timedelta

import numpy as np
import pandas as pd
import pytest

from fund.agents.profiler import (
    StockProfiler,
    classify_behavioral_cluster,
    classify_volatility_tag,
    compute_amihud,
    compute_factor_regression,
    compute_limit_up_down_ratio,
    detect_regime_shift,
    load_peer_groups,
    resolve_peer_group,
)


def _make_bars(
    closes: list[float],
    volumes: list[float] | None = None,
    values: list[float] | None = None,
    start: date = date(2025, 1, 1),
    spread_pct: float = 0.015,
    extra_per_day: dict[int, dict] | None = None,
) -> list[dict]:
    rows: list[dict] = []
    for i, c in enumerate(closes):
        vol = volumes[i] if volumes is not None else 1_000_000.0
        val = values[i] if values is not None else c * vol
        row = {
            "trade_date": (start + timedelta(days=i)).isoformat(),
            "open": c * (1.0 - spread_pct * 0.2),
            "high": c * (1.0 + spread_pct),
            "low": c * (1.0 - spread_pct),
            "close": c,
            "volume": vol,
            "value": val,
        }
        if extra_per_day and i in extra_per_day:
            row.update(extra_per_day[i])
        rows.append(row)
    return rows


# ---------------------------------------------------------------------------
# 1. Amihud edge cases (dollar_vol = 0 / NaN)
# ---------------------------------------------------------------------------


def test_compute_amihud_skips_zero_and_nan_dollar_vol() -> None:
    closes = pd.Series([100.0, 102.0, 104.04, 101.9592, 103.0])
    # Day 1: dv=0 (skip), Day 2: dv=NaN (skip), Day 3: valid, Day 4: valid
    dollar_vols = pd.Series([1e9, 0.0, np.nan, 1e8, 2e8])

    res = compute_amihud(closes, dollar_vols)
    assert res is not None
    # Day 3 return = |101.9592 - 104.04| / 104.04 = 0.02 -> 0.02 / 1e8 = 2e-10
    # Day 4 return = |103.0 - 101.9592| / 101.9592 = ~0.010208 -> / 2e8 = ~5.104e-11
    expected_r3 = abs(101.9592 - 104.04) / 104.04 / 1e8
    expected_r4 = abs(103.0 - 101.9592) / 101.9592 / 2e8
    assert res == pytest.approx(np.median([expected_r3, expected_r4]), rel=1e-6)


def test_compute_amihud_all_zero_or_nan_returns_none() -> None:
    closes = pd.Series([100.0, 105.0, 110.0, 108.0])
    assert compute_amihud(closes, pd.Series([0.0, 0.0, np.nan, -100.0])) is None


# ---------------------------------------------------------------------------
# 2. Exact limit_up_down_ratio using ceiling_price / floor_price
# ---------------------------------------------------------------------------


def test_compute_limit_up_down_ratio_exact_ceiling_floor() -> None:
    df = pd.DataFrame(
        [
            {"raw_close": 100.0, "close": 100.0, "ceiling_price": 107.0, "floor_price": 93.0},
            {"raw_close": 107.0, "close": 107.0, "ceiling_price": 107.0, "floor_price": 93.0},  # limit up
            {"raw_close": 93.0, "close": 93.0, "ceiling_price": 107.0, "floor_price": 93.0},   # limit down
            {"raw_close": 102.0, "close": 102.0, "ceiling_price": 107.0, "floor_price": 93.0},
        ]
    )
    ratio, meta = compute_limit_up_down_ratio(df)
    assert meta["method"] == "ceiling_floor"
    assert meta["limit_up_days"] == 1
    assert meta["limit_down_days"] == 1
    assert meta["valid_days"] == 4
    assert ratio == pytest.approx(0.5)


def test_compute_limit_up_down_ratio_fallback_proxy() -> None:
    df = pd.DataFrame(
        [
            {"raw_close": 100.0, "close": 100.0, "ceiling_price": None, "floor_price": None},
            {"raw_close": 107.0, "close": 107.0, "ceiling_price": None, "floor_price": None},  # +7.0%
            {"raw_close": 107.0, "close": 107.0, "ceiling_price": None, "floor_price": None},  # 0.0%
            {"raw_close": 99.5, "close": 99.5, "ceiling_price": None, "floor_price": None},    # -7.009%
            {"raw_close": 100.0, "close": 100.0, "ceiling_price": None, "floor_price": None},  # +0.5%
        ]
    )
    ratio, meta = compute_limit_up_down_ratio(df)
    assert meta["method"] == "return_proxy"
    assert meta["limit_up_days"] == 1
    assert meta["limit_down_days"] == 1
    assert ratio == pytest.approx(2.0 / 4.0)


# ---------------------------------------------------------------------------
# 3. Peer group filtering & out-of-scope handling
# ---------------------------------------------------------------------------


def test_peer_group_membership_and_exclusions() -> None:
    peer_groups, excluded = load_peer_groups()
    assert set(peer_groups.keys()) == {
        "BANKING",
        "SECURITIES",
        "REAL_ESTATE_RESIDENTIAL",
        "REAL_ESTATE_INDUSTRIAL",
    }

    # EVF must NOT be in SECURITIES and must be excluded.
    assert "EVF" not in peer_groups["SECURITIES"]
    assert resolve_peer_group("EVF", peer_groups, excluded) is None

    # All excluded symbols resolve to None.
    for sym in ("EVF", "HDG", "TCH", "VRE", "VIC", "VPL"):
        assert sym in excluded
        assert resolve_peer_group(sym, peer_groups, excluded) is None

    # REAL_ESTATE_INDUSTRIAL must contain all 6 approved tickers.
    assert set(peer_groups["REAL_ESTATE_INDUSTRIAL"]) == {
        "KBC",
        "SIP",
        "IDC",
        "GVR",
        "PHR",
        "VGC",
    }
    for sym in ("KBC", "SIP", "IDC", "GVR", "PHR", "VGC"):
        assert resolve_peer_group(sym, peer_groups, excluded) == "REAL_ESTATE_INDUSTRIAL"

    # Out-of-scope ticker resolves to None.
    assert resolve_peer_group("FPT", peer_groups, excluded) is None


def test_out_of_scope_and_excluded_tickers_still_get_intrinsic_features() -> None:
    rng = np.random.default_rng(42)
    n = 100
    idx_rets = rng.normal(0.0005, 0.01, n)
    idx_closes = list(1200.0 * np.cumprod(1.0 + idx_rets))
    idx_bars = _make_bars(idx_closes, volumes=[50_000_000.0] * n)

    stock_bars = _make_bars(
        list(50_000.0 * np.cumprod(1.0 + 0.9 * idx_rets + rng.normal(0, 0.005, n))),
        volumes=[500_000.0] * n,
    )
    evf_bars = _make_bars(
        list(15_000.0 * np.cumprod(1.0 + 1.1 * idx_rets + rng.normal(0, 0.008, n))),
        volumes=[1_000_000.0] * n,
    )

    profiler = StockProfiler(baseline_window=250, recent_window=20, min_baseline_window=60)
    results = {r.symbol: r for r in profiler.profile_universe({"FPT": stock_bars, "EVF": evf_bars}, idx_bars)}

    for sym in ("FPT", "EVF"):
        r = results[sym]
        assert r.peer_group is None
        assert r.rs_sector is None
        assert r.liquidity_share is None
        assert r.beta_sec_ortho is None
        assert r.percentile_ranks == {}
        # Intrinsic P&V features are computed.
        assert r.adtv_baseline is not None and r.adtv_baseline > 0
        assert r.amihud_baseline is not None and r.amihud_baseline > 0
        assert r.beta_idx is not None
        assert r.behavioral_cluster in (
            "INSTITUTIONAL_INDEX",
            "TIGHT_SUPPLY_CONTROLLED",
            "SPECULATIVE_RETAIL",
            "LOW_LIQUIDITY",
        )


def test_prefers_total_match_volume_and_value_over_total() -> None:
    n = 70
    bars = []
    for i in range(n):
        c = 20_000.0 + i * 50.0
        bars.append(
            {
                "trade_date": (date(2025, 1, 1) + timedelta(days=i)).isoformat(),
                "open": c * 0.99,
                "high": c * 1.01,
                "low": c * 0.98,
                "close": c,
                "volume": 5_000_000.0,            # inflated with put-through
                "value": 100_000_000_000.0,       # inflated with put-through
                "total_match_volume": 500_000.0,  # clean order-book
                "total_match_value": 10_000_000_000.0,
            }
        )
    profiler = StockProfiler(min_baseline_window=60)
    res = profiler.profile_symbol("VCB", bars)
    assert res is not None
    assert res.adtv_baseline == pytest.approx(10_000_000_000.0, rel=1e-6)


# ---------------------------------------------------------------------------
# 4. Orthogonalized residual regression
# ---------------------------------------------------------------------------


def test_orthogonalized_factor_regression_recovers_true_loadings() -> None:
    rng = np.random.default_rng(7)
    n = 250
    idx_ret = rng.normal(0.0004, 0.012, n)
    # Sector strongly correlated with index + independent sector shock.
    sec_shock = rng.normal(0.0, 0.008, n)
    sec_ret = 0.0001 + 1.15 * idx_ret + sec_shock
    # Stock driven by index (beta=0.8), orthogonalized sector (beta=1.3), and noise.
    idio = rng.normal(0.0, 0.004, n)
    stock_ret = 0.0002 + 0.80 * idx_ret + 1.30 * sec_shock + idio

    dates = [date(2025, 1, 1) + timedelta(days=i) for i in range(n)]
    reg = compute_factor_regression(
        stock_returns=pd.Series(stock_ret, index=dates),
        index_returns=pd.Series(idx_ret, index=dates),
        sector_returns=pd.Series(sec_ret, index=dates),
    )

    assert reg["beta_idx"] is not None
    assert reg["beta_sec_ortho"] is not None
    assert reg["residual_std"] is not None
    assert reg["residual_last"] is not None

    # First check exact orthogonalization identity: beta_idx equals univariate beta on idx.
    univariate_beta = float(np.cov(stock_ret, idx_ret, ddof=1)[0, 1] / np.var(idx_ret, ddof=1))
    assert reg["beta_idx"] == pytest.approx(univariate_beta, rel=1e-9)

    # Also close to true structural loadings (0.80, 1.30) and residual std (0.004).
    assert reg["beta_idx"] == pytest.approx(0.80, abs=0.15)
    assert reg["beta_sec_ortho"] == pytest.approx(1.30, abs=0.10)
    assert reg["residual_std"] == pytest.approx(0.004, abs=0.001)


# ---------------------------------------------------------------------------
# 5. Behavioral cluster & regime_shift_alert detection
# ---------------------------------------------------------------------------


def test_classify_behavioral_clusters() -> None:
    assert (
        classify_behavioral_cluster(
            adtv_baseline=1_000_000_000.0,
            cv_log_vol_baseline=0.10,
            vol_autocorr_1_5=0.10,
            spike_concentration=0.10,
            limit_up_down_ratio=0.01,
            vol_comovement_idx=0.20,
            beta_idx=0.50,
        )
        == "LOW_LIQUIDITY"
    )
    assert (
        classify_behavioral_cluster(
            adtv_baseline=50_000_000_000.0,
            cv_log_vol_baseline=0.20,
            vol_autocorr_1_5=0.15,
            spike_concentration=0.32,
            limit_up_down_ratio=0.10,
            vol_comovement_idx=0.25,
            beta_idx=1.10,
        )
        == "SPECULATIVE_RETAIL"
    )
    assert (
        classify_behavioral_cluster(
            adtv_baseline=120_000_000_000.0,
            cv_log_vol_baseline=0.08,
            vol_autocorr_1_5=0.25,
            spike_concentration=0.10,
            limit_up_down_ratio=0.01,
            vol_comovement_idx=0.65,
            beta_idx=1.05,
        )
        == "INSTITUTIONAL_INDEX"
    )
    assert (
        classify_behavioral_cluster(
            adtv_baseline=25_000_000_000.0,
            cv_log_vol_baseline=0.03,
            vol_autocorr_1_5=0.55,
            spike_concentration=0.09,
            limit_up_down_ratio=0.00,
            vol_comovement_idx=0.10,
            beta_idx=0.25,
        )
        == "TIGHT_SUPPLY_CONTROLLED"
    )


def test_classify_volatility_tag() -> None:
    assert (
        classify_volatility_tag(beta_idx=1.39, down_capture=1.64, limit_up_down_ratio=0.048)
        == "HIGH_BETA_SPECULATIVE"
    )
    assert (
        classify_volatility_tag(beta_idx=0.99, down_capture=1.06, limit_up_down_ratio=0.040)
        == "HIGH_BETA_SPECULATIVE"
    )
    assert (
        classify_volatility_tag(beta_idx=0.56, down_capture=0.45, limit_up_down_ratio=0.024)
        == "DEFENSIVE"
    )
    assert (
        classify_volatility_tag(beta_idx=0.89, down_capture=0.91, limit_up_down_ratio=0.016)
        == "MODERATE_BETA"
    )


def test_detect_regime_shift_alert() -> None:
    alert_false, triggers_false = detect_regime_shift(
        adtv_baseline=10e9,
        adtv_recent=11e9,
        amihud_baseline=1e-10,
        amihud_recent=1.1e-10,
        cv_log_vol_baseline=0.08,
        cv_log_vol_recent=0.09,
    )
    assert alert_false is False
    assert triggers_false == []

    alert_true, triggers_true = detect_regime_shift(
        adtv_baseline=10e9,
        adtv_recent=25e9,      # 2.5x surge
        amihud_baseline=1e-10,
        amihud_recent=3.0e-10, # 3.0x spike
        cv_log_vol_baseline=0.08,
        cv_log_vol_recent=0.16, # 2.0x spike
        realized_vol_baseline=0.015,
        realized_vol_recent=0.030, # 2.0x spike
    )
    assert alert_true is True
    assert any("adtv_surge" in t for t in triggers_true)
    assert any("amihud_spike" in t for t in triggers_true)
    assert any("cv_log_vol_spike" in t for t in triggers_true)
    assert any("realized_vol_spike" in t for t in triggers_true)

    alert_comp, triggers_comp = detect_regime_shift(
        adtv_baseline=10e9,
        adtv_recent=10e9,
        amihud_baseline=1e-10,
        amihud_recent=1e-10,
        cv_log_vol_baseline=0.08,
        cv_log_vol_recent=0.08,
        realized_vol_baseline=0.020,
        realized_vol_recent=0.009, # 0.45x compression
    )
    assert alert_comp is True
    assert any("realized_vol_compression" in t for t in triggers_comp)


# ---------------------------------------------------------------------------
# 6. Full universe profiling, percentile ranks & DB serialization schema
# ---------------------------------------------------------------------------


def test_profile_universe_ranks_and_db_dict_schema() -> None:
    rng = np.random.default_rng(123)
    n = 120
    idx_rets = rng.normal(0.0005, 0.01, n)
    idx_bars = _make_bars(list(1200.0 * np.cumprod(1.0 + idx_rets)), volumes=[100_000_000.0] * n)

    universe = {
        "KBC": _make_bars(
            list(30_000.0 * np.cumprod(1.0 + 1.0 * idx_rets + rng.normal(0, 0.005, n))),
            volumes=[2_000_000.0] * n,
        ),
        "IDC": _make_bars(
            list(50_000.0 * np.cumprod(1.0 + 0.8 * idx_rets + rng.normal(0, 0.004, n))),
            volumes=[1_000_000.0] * n,
        ),
        "VGC": _make_bars(
            list(45_000.0 * np.cumprod(1.0 + 0.9 * idx_rets + rng.normal(0, 0.006, n))),
            volumes=[500_000.0] * n,
        ),
    }

    profiler = StockProfiler(baseline_window=250, recent_window=20, min_baseline_window=60)
    results = profiler.profile_universe(universe, index_prices=idx_bars)
    by_sym = {r.symbol: r for r in results}

    assert set(by_sym.keys()) == {"KBC", "IDC", "VGC"}
    for sym in ("KBC", "IDC", "VGC"):
        r = by_sym[sym]
        assert r.peer_group == "REAL_ESTATE_INDUSTRIAL"
        assert r.market_regime in ("RISK_ON", "NEUTRAL", "RISK_OFF")
        assert r.rs_sector is not None
        assert r.liquidity_share is not None and 0.0 < r.liquidity_share < 1.0
        assert r.beta_sec_ortho is not None
        assert 0.0 <= r.percentile_ranks["adtv_baseline"] <= 100.0

    # Liquidity shares in the peer group should sum to 1.0.
    total_share = sum(r.liquidity_share for r in results if r.liquidity_share is not None)
    assert total_share == pytest.approx(1.0, rel=1e-6)

    # DB dict must match public.stock_profiles_daily columns exactly.
    expected_cols = {
        "symbol",
        "profile_date",
        "peer_group",
        "market_regime",
        "behavioral_cluster",
        "regime_shift_alert",
        "baseline_window",
        "recent_window",
        "adtv_baseline",
        "adtv_recent",
        "amihud_baseline",
        "amihud_recent",
        "cv_log_vol_baseline",
        "cv_log_vol_recent",
        "vol_autocorr_1_5",
        "spike_concentration",
        "limit_up_down_ratio",
        "shadow_ratio",
        "gap_frequency",
        "up_down_vol_ratio",
        "vol_comovement_idx",
        "rs_sector",
        "liquidity_share",
        "beta_idx",
        "beta_sec_ortho",
        "up_capture",
        "down_capture",
        "residual_std",
        "residual_last",
        "percentile_ranks",
        "metadata",
    }
    db_dict = by_sym["KBC"].to_db_dict()
    assert set(db_dict.keys()) == expected_cols
    assert not isinstance(db_dict["adtv_baseline"], float) or math.isfinite(db_dict["adtv_baseline"])
