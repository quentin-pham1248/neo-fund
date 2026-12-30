"""Pure Price & Volume (P&V) quantitative stock behavior profiler.

Computes a 5-pillar behavioral fingerprint for each stock across dual windows
(baseline=250d, recent=20d), orthogonalized market/sector factor regressions,
within-peer-group percentile ranks, behavioral cluster classification, and
regime-shift alerts.
"""

from __future__ import annotations

import json
import logging
import math
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Any, Literal, Mapping, Sequence

import numpy as np
import pandas as pd

from fund.agents.analyzer import (
    MarketRegimeCalculator,
    _get_field,
    _parse_date,
    _round_opt,
)

logger = logging.getLogger(__name__)

BehavioralCluster = Literal[
    "INSTITUTIONAL_INDEX",
    "TIGHT_SUPPLY_CONTROLLED",
    "SPECULATIVE_RETAIL",
    "LOW_LIQUIDITY",
]

VolatilityTag = Literal[
    "DEFENSIVE",
    "MODERATE_BETA",
    "HIGH_BETA_SPECULATIVE",
]

DEFAULT_PEER_GROUPS_PATH = Path(__file__).resolve().parents[3] / "config" / "peer_groups.json"

RANKED_METRICS: tuple[str, ...] = (
    "adtv_baseline",
    "adtv_recent",
    "amihud_baseline",
    "amihud_recent",
    "cv_log_vol_baseline",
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
)


def _to_float_or_none(value: Any) -> float | None:
    if value is None:
        return None
    try:
        f = float(value)
    except (TypeError, ValueError):
        return None
    if math.isnan(f) or math.isinf(f):
        return None
    return f


def _safe_round_opt(value: float | None, digits: int) -> float | None:
    if value is None:
        return None
    if isinstance(value, float) and (math.isnan(value) or math.isinf(value)):
        return None
    return _round_opt(value, digits)


def load_peer_groups(
    config_path: Path | str | None = None,
) -> tuple[dict[str, list[str]], set[str]]:
    """Load peer groups and excluded symbols from config/peer_groups.json."""
    path = Path(config_path) if config_path is not None else DEFAULT_PEER_GROUPS_PATH
    with path.open("r", encoding="utf-8") as fh:
        raw = json.load(fh)

    raw_groups = raw.get("peer_groups", {})
    peer_groups: dict[str, list[str]] = {
        str(group).upper(): [str(sym).strip().upper() for sym in syms if str(sym).strip()]
        for group, syms in raw_groups.items()
    }
    excluded = {
        str(sym).strip().upper()
        for sym in raw.get("excluded_symbols", [])
        if str(sym).strip()
    }
    return peer_groups, excluded


def resolve_peer_group(
    symbol: str,
    peer_groups: Mapping[str, Sequence[str]],
    excluded_symbols: set[str],
) -> str | None:
    """Return the peer group for `symbol`, or None if excluded or out-of-scope."""
    sym = symbol.strip().upper()
    if sym in excluded_symbols:
        return None
    for group_name, members in peer_groups.items():
        if sym in members:
            return group_name
    return None


def _prices_to_profile_df(
    prices: Sequence[Any],
    as_of_date: date | None = None,
) -> pd.DataFrame:
    """Normalize OHLCV records into a sorted DataFrame preserving match & limit fields.

    Prefers ``total_match_volume`` / ``total_match_value`` (excluding put-through
    deals) when present, falling back to ``volume`` / ``value``.
    """
    columns = [
        "trade_date",
        "open",
        "high",
        "low",
        "close",
        "raw_close",
        "volume",
        "dollar_vol",
        "ceiling_price",
        "floor_price",
        "reference_price",
    ]
    rows: list[dict[str, Any]] = []
    for p in prices:
        dt_raw = _get_field(p, "trade_date")
        if dt_raw is None:
            continue
        dt = _parse_date(dt_raw)
        if as_of_date is not None and dt > as_of_date:
            continue

        close_adj = _to_float_or_none(_get_field(p, "close_price_adjusted"))
        adj_close = _to_float_or_none(_get_field(p, "adj_close"))
        raw_close = _to_float_or_none(_get_field(p, "close"))
        close_f = close_adj if close_adj is not None else (adj_close if adj_close is not None else raw_close)
        if close_f is None:
            continue

        open_adj = _to_float_or_none(_get_field(p, "open_price_adjusted"))
        open_raw = open_adj if open_adj is not None else _to_float_or_none(_get_field(p, "open"))
        high_adj = _to_float_or_none(_get_field(p, "highest_price_adjusted"))
        high_raw = high_adj if high_adj is not None else _to_float_or_none(_get_field(p, "high"))
        low_adj = _to_float_or_none(_get_field(p, "lowest_price_adjusted"))
        low_raw = low_adj if low_adj is not None else _to_float_or_none(_get_field(p, "low"))

        # Prefer order-book match volume/value (excludes put-through deals).
        match_vol_raw = _get_field(p, "total_match_volume")
        vol_fallback_raw = _get_field(p, "volume")
        if match_vol_raw is not None:
            vol_f = _to_float_or_none(match_vol_raw)
            vol_val = vol_f if vol_f is not None else np.nan
        elif vol_fallback_raw is not None:
            vol_f = _to_float_or_none(vol_fallback_raw)
            vol_val = vol_f if vol_f is not None else np.nan
        else:
            vol_val = 0.0

        # Distinguish explicitly supplied 0 / NaN dollar value from missing key.
        if isinstance(p, Mapping):
            has_match_val_key = "total_match_value" in p and p["total_match_value"] is not None
            has_val_key = "value" in p and p["value"] is not None
        else:
            has_match_val_key = getattr(p, "total_match_value", None) is not None
            has_val_key = getattr(p, "value", None) is not None

        if has_match_val_key:
            dv_f = _to_float_or_none(_get_field(p, "total_match_value"))
            dollar_vol = dv_f if dv_f is not None else np.nan
        elif has_val_key:
            dv_f = _to_float_or_none(_get_field(p, "value"))
            dollar_vol = dv_f if dv_f is not None else np.nan
        else:
            eff_close = raw_close if raw_close is not None else close_f
            dollar_vol = eff_close * vol_val if not math.isnan(vol_val) else np.nan

        rows.append(
            {
                "trade_date": dt,
                "open": open_raw if open_raw is not None else close_f,
                "high": high_raw if high_raw is not None else close_f,
                "low": low_raw if low_raw is not None else close_f,
                "close": close_f,
                "raw_close": raw_close if raw_close is not None else close_f,
                "volume": vol_val,
                "dollar_vol": dollar_vol,
                "ceiling_price": _to_float_or_none(_get_field(p, "ceiling_price")),
                "floor_price": _to_float_or_none(_get_field(p, "floor_price")),
                "reference_price": _to_float_or_none(_get_field(p, "reference_price")),
            }
        )

    if not rows:
        return pd.DataFrame(columns=columns)

    df = (
        pd.DataFrame(rows)
        .sort_values("trade_date")
        .drop_duplicates("trade_date", keep="last")
        .reset_index(drop=True)
    )
    return df


# ---------------------------------------------------------------------------
# Pure Quantitative Pillar Helpers
# ---------------------------------------------------------------------------


def compute_adtv(dollar_vols: pd.Series) -> float | None:
    """Average daily traded value, ignoring NaN values."""
    valid = pd.to_numeric(dollar_vols, errors="coerce").dropna()
    if valid.empty:
        return None
    val = float(valid.mean())
    return None if math.isnan(val) or math.isinf(val) else val


def compute_cv_log_vol(volumes: pd.Series) -> float | None:
    """Coefficient of variation of log(volume + 1)."""
    valid = pd.to_numeric(volumes, errors="coerce").dropna()
    valid = valid[valid >= 0.0]
    if len(valid) < 2:
        return None
    log_v = np.log1p(valid.to_numpy(dtype=float))
    mean = float(np.mean(log_v))
    if mean <= 0.0:
        return None
    std = float(np.std(log_v, ddof=1))
    val = std / mean
    return None if math.isnan(val) or math.isinf(val) else val


def compute_vol_autocorr_1_5(volumes: pd.Series) -> float | None:
    """Mean lag 1..5 autocorrelation of log(volume + 1)."""
    valid = pd.to_numeric(volumes, errors="coerce").dropna()
    valid = valid[valid >= 0.0]
    if len(valid) < 10:
        return None
    log_v = pd.Series(np.log1p(valid.to_numpy(dtype=float)))
    if float(log_v.std(ddof=1)) < 1e-12:
        return None
    corrs: list[float] = []
    for lag in range(1, 6):
        if len(log_v) <= lag + 2:
            continue
        c = log_v.autocorr(lag=lag)
        if c is not None and not pd.isna(c) and not math.isinf(float(c)):
            corrs.append(float(c))
    if not corrs:
        return None
    return float(np.mean(corrs))


def compute_spike_concentration(volumes: pd.Series, top_pct: float = 0.05) -> float | None:
    """Share of total volume occurring in the top `top_pct` highest-volume days."""
    valid = pd.to_numeric(volumes, errors="coerce").dropna()
    valid = valid[valid >= 0.0]
    if valid.empty:
        return None
    total = float(valid.sum())
    if total <= 0.0:
        return None
    k = max(1, math.ceil(len(valid) * top_pct))
    top_sum = float(np.sort(valid.to_numpy(dtype=float))[-k:].sum())
    return top_sum / total


def compute_limit_up_down_ratio(
    df: pd.DataFrame,
    proxy_threshold: float = 0.065,
) -> tuple[float | None, dict[str, Any]]:
    """Fraction of sessions closing at exact ceiling/floor price (or return proxy)."""
    if df.empty:
        return None, {"method": "none", "limit_up_days": 0, "limit_down_days": 0, "valid_days": 0}

    ceil_s = pd.to_numeric(df["ceiling_price"], errors="coerce")
    floor_s = pd.to_numeric(df["floor_price"], errors="coerce")
    raw_close = pd.to_numeric(df["raw_close"], errors="coerce")
    has_exact = ceil_s.notna() & floor_s.notna() & raw_close.notna() & (ceil_s > 0.0) & (floor_s > 0.0)

    if int(has_exact.sum()) > 0:
        c = raw_close[has_exact].to_numpy(dtype=float)
        hi = ceil_s[has_exact].to_numpy(dtype=float)
        lo = floor_s[has_exact].to_numpy(dtype=float)
        eps_hi = np.maximum(1e-6 * hi, 1e-6)
        eps_lo = np.maximum(1e-6 * lo, 1e-6)
        limit_up = c >= (hi - eps_hi)
        limit_down = c <= (lo + eps_lo)
        up_days = int(np.sum(limit_up))
        down_days = int(np.sum(limit_down))
        valid_days = int(len(c))
        ratio = (up_days + down_days) / valid_days
        return float(ratio), {
            "method": "ceiling_floor",
            "limit_up_days": up_days,
            "limit_down_days": down_days,
            "valid_days": valid_days,
        }

    returns = pd.to_numeric(df["close"], errors="coerce").pct_change().dropna()
    if returns.empty:
        return None, {"method": "return_proxy", "limit_up_days": 0, "limit_down_days": 0, "valid_days": 0}
    r = returns.to_numpy(dtype=float)
    up_days = int(np.sum(r >= proxy_threshold))
    down_days = int(np.sum(r <= -proxy_threshold))
    valid_days = int(len(r))
    return float((up_days + down_days) / valid_days), {
        "method": "return_proxy",
        "limit_up_days": up_days,
        "limit_down_days": down_days,
        "valid_days": valid_days,
    }


def _compute_atr_series(df: pd.DataFrame, window: int = 14) -> pd.Series:
    prev_close = df["close"].shift(1)
    tr1 = df["high"] - df["low"]
    tr2 = (df["high"] - prev_close).abs()
    tr3 = (df["low"] - prev_close).abs()
    tr = pd.concat([tr1, tr2, tr3], axis=1).max(axis=1)
    return tr.rolling(window, min_periods=min(5, window)).mean()


def compute_shadow_ratio(df: pd.DataFrame, atr_window: int = 14) -> float | None:
    """Median ATR-normalized total wick (upper + lower shadow) ratio."""
    if len(df) < 5:
        return None
    atr = _compute_atr_series(df, window=atr_window)
    body_high = np.maximum(df["open"].to_numpy(dtype=float), df["close"].to_numpy(dtype=float))
    body_low = np.minimum(df["open"].to_numpy(dtype=float), df["close"].to_numpy(dtype=float))
    upper_wick = np.maximum(0.0, df["high"].to_numpy(dtype=float) - body_high)
    lower_wick = np.maximum(0.0, body_low - df["low"].to_numpy(dtype=float))
    total_wick = upper_wick + lower_wick

    atr_arr = atr.to_numpy(dtype=float)
    valid = np.isfinite(atr_arr) & (atr_arr > 0.0) & np.isfinite(total_wick)
    if not np.any(valid):
        return None
    return float(np.median(total_wick[valid] / atr_arr[valid]))


def compute_gap_frequency(
    df: pd.DataFrame,
    atr_window: int = 14,
    gap_atr_threshold: float = 0.5,
) -> tuple[float | None, float | None]:
    """Return (fraction of days with |open - prev_close| > threshold * ATR, mean gap/ATR)."""
    if len(df) < 6:
        return None, None
    atr = _compute_atr_series(df, window=atr_window)
    prev_close = df["close"].shift(1)
    gap = (df["open"] - prev_close).abs()

    valid = atr.notna() & (atr > 0.0) & gap.notna()
    if int(valid.sum()) == 0:
        return None, None
    norm_gap = (gap[valid] / atr[valid]).to_numpy(dtype=float)
    freq = float(np.mean(norm_gap > gap_atr_threshold))
    mean_gap = float(np.mean(norm_gap))
    return freq, mean_gap


def compute_amihud(closes: pd.Series, dollar_vols: pd.Series) -> float | None:
    """Median Amihud illiquidity: median(|R_t| / dollar_vol_t) over dollar_vol_t > 0."""
    c = pd.to_numeric(closes, errors="coerce")
    dv = pd.to_numeric(dollar_vols, errors="coerce")
    ret = c.pct_change().abs()

    valid = ret.notna() & dv.notna() & np.isfinite(ret) & np.isfinite(dv) & (dv > 0.0)
    if int(valid.sum()) == 0:
        return None
    ratios = (ret[valid] / dv[valid]).to_numpy(dtype=float)
    ratios = ratios[np.isfinite(ratios)]
    if len(ratios) == 0:
        return None
    return float(np.median(ratios))


def compute_up_down_vol_ratio(closes: pd.Series, volumes: pd.Series) -> float | None:
    """Median volume on up days (R_t > 0) divided by median volume on down days (R_t < 0)."""
    ret = pd.to_numeric(closes, errors="coerce").pct_change()
    vol = pd.to_numeric(volumes, errors="coerce")
    valid = ret.notna() & vol.notna() & (vol >= 0.0)
    up_vols = vol[valid & (ret > 0.0)]
    down_vols = vol[valid & (ret < 0.0)]
    if up_vols.empty or down_vols.empty:
        return None
    med_up = float(up_vols.median())
    med_down = float(down_vols.median())
    if med_down <= 0.0:
        return None
    return med_up / med_down


def compute_vol_comovement(
    stock_df: pd.DataFrame,
    index_df: pd.DataFrame,
) -> float | None:
    """Correlation of ADTV-normalized volume between stock and market index."""
    if stock_df.empty or index_df.empty:
        return None
    merged = pd.merge(
        stock_df[["trade_date", "volume"]].rename(columns={"volume": "s_vol"}),
        index_df[["trade_date", "volume"]].rename(columns={"volume": "i_vol"}),
        on="trade_date",
        how="inner",
    ).dropna()
    if len(merged) < 10:
        return None

    s_vol = pd.to_numeric(merged["s_vol"], errors="coerce")
    i_vol = pd.to_numeric(merged["i_vol"], errors="coerce")
    valid = s_vol.notna() & i_vol.notna() & (s_vol >= 0.0) & (i_vol >= 0.0)
    s_arr = s_vol[valid].to_numpy(dtype=float)
    i_arr = i_vol[valid].to_numpy(dtype=float)
    if len(s_arr) < 10:
        return None
    s_mean = float(np.mean(s_arr))
    i_mean = float(np.mean(i_arr))
    if s_mean <= 0.0 or i_mean <= 0.0:
        return None
    s_norm = s_arr / s_mean
    i_norm = i_arr / i_mean
    if float(np.std(s_norm, ddof=1)) == 0.0 or float(np.std(i_norm, ddof=1)) == 0.0:
        return None
    corr = float(np.corrcoef(s_norm, i_norm)[0, 1])
    return None if math.isnan(corr) or math.isinf(corr) else corr


def compute_factor_regression(
    stock_returns: pd.Series,
    index_returns: pd.Series,
    sector_returns: pd.Series | None = None,
    min_obs: int = 20,
) -> dict[str, float | None]:
    """Run orthogonalized factor regression and capture metrics.

    When `sector_returns` is provided, residualizes sector returns on market
    index returns first to avoid multicollinearity:
        r_sec = a_s + gamma * r_idx + r_sec_ortho
        r_stock = alpha + beta_idx * r_idx + beta_sec_ortho * r_sec_ortho + eps
    """
    empty = {
        "beta_idx": None,
        "beta_sec_ortho": None,
        "up_capture": None,
        "down_capture": None,
        "residual_std": None,
        "residual_last": None,
    }
    if stock_returns.empty or index_returns.empty:
        return empty

    data = pd.DataFrame({"s": stock_returns, "idx": index_returns})
    has_sector = sector_returns is not None and not sector_returns.empty
    if has_sector:
        data["sec"] = sector_returns
    data = data.replace([np.inf, -np.inf], np.nan).dropna()
    if len(data) < min_obs:
        return empty

    s_arr = data["s"].to_numpy(dtype=float)
    idx_arr = data["idx"].to_numpy(dtype=float)
    var_idx = float(np.var(idx_arr, ddof=1))
    if var_idx <= 0.0:
        return empty

    beta_sec_ortho: float | None = None
    if has_sector and "sec" in data.columns:
        sec_arr = data["sec"].to_numpy(dtype=float)
        # Step 1: Orthogonalize sector return against index return.
        x_idx = np.column_stack([np.ones(len(idx_arr)), idx_arr])
        coef_sec, _, _, _ = np.linalg.lstsq(x_idx, sec_arr, rcond=None)
        sec_ortho = sec_arr - (x_idx @ coef_sec)

        if float(np.var(sec_ortho, ddof=1)) > 1e-16:
            # Step 2: Regress stock return on [1, r_idx, r_sec_ortho].
            x_full = np.column_stack([np.ones(len(idx_arr)), idx_arr, sec_ortho])
            coef_full, _, _, _ = np.linalg.lstsq(x_full, s_arr, rcond=None)
            beta_idx = float(coef_full[1])
            beta_sec_ortho = float(coef_full[2])
            residuals = s_arr - (x_full @ coef_full)
        else:
            coef_1f, _, _, _ = np.linalg.lstsq(x_idx, s_arr, rcond=None)
            beta_idx = float(coef_1f[1])
            beta_sec_ortho = 0.0
            residuals = s_arr - (x_idx @ coef_1f)
    else:
        x_idx = np.column_stack([np.ones(len(idx_arr)), idx_arr])
        coef_1f, _, _, _ = np.linalg.lstsq(x_idx, s_arr, rcond=None)
        beta_idx = float(coef_1f[1])
        residuals = s_arr - (x_idx @ coef_1f)

    residual_std = float(np.std(residuals, ddof=1)) if len(residuals) > 1 else 0.0
    residual_last = float(residuals[-1])

    up_mask = idx_arr > 0.0
    down_mask = idx_arr < 0.0
    up_capture: float | None = None
    down_capture: float | None = None
    if int(np.sum(up_mask)) >= 3:
        mean_idx_up = float(np.mean(idx_arr[up_mask]))
        if mean_idx_up > 0.0:
            up_capture = float(np.mean(s_arr[up_mask]) / mean_idx_up)
    if int(np.sum(down_mask)) >= 3:
        mean_idx_down = float(np.mean(idx_arr[down_mask]))
        if mean_idx_down < 0.0:
            down_capture = float(np.mean(s_arr[down_mask]) / mean_idx_down)

    return {
        "beta_idx": beta_idx,
        "beta_sec_ortho": beta_sec_ortho,
        "up_capture": up_capture,
        "down_capture": down_capture,
        "residual_std": residual_std,
        "residual_last": residual_last,
    }


def classify_behavioral_cluster(
    *,
    adtv_baseline: float | None,
    cv_log_vol_baseline: float | None,
    vol_autocorr_1_5: float | None,
    spike_concentration: float | None,
    limit_up_down_ratio: float | None,
    vol_comovement_idx: float | None,
    beta_idx: float | None,
    low_liquidity_adtv: float = 5_000_000_000.0,
    percentile_ranks: Mapping[str, float] | None = None,
) -> BehavioralCluster:
    """Classify a stock's behavioral profile into one of 4 deterministic clusters.

    When peer-group ``percentile_ranks`` are provided (for the 4 scoped peer
    groups), ``TIGHT_SUPPLY_CONTROLLED`` requires elevated relative price impact
    (``amihud_baseline`` >= 70th pct) or low relative liquidity (``adtv_baseline``
    <= 25th pct with low beta or high persistence), preventing large liquid stocks
    from being mislabeled solely due to slightly lower beta or vol co-movement.
    """
    if adtv_baseline is not None and adtv_baseline < low_liquidity_adtv:
        return "LOW_LIQUIDITY"

    if (spike_concentration is not None and spike_concentration >= 0.25) or (
        limit_up_down_ratio is not None and limit_up_down_ratio >= 0.08
    ):
        return "SPECULATIVE_RETAIL"

    if percentile_ranks:
        amihud_pct = percentile_ranks.get("amihud_baseline")
        adtv_pct = percentile_ranks.get("adtv_baseline")
        if amihud_pct is not None and adtv_pct is not None:
            if amihud_pct >= 70.0 or (
                adtv_pct <= 25.0
                and (
                    (beta_idx is not None and abs(beta_idx) < 0.65)
                    or (vol_autocorr_1_5 is not None and vol_autocorr_1_5 >= 0.35)
                )
            ):
                return "TIGHT_SUPPLY_CONTROLLED"
            if adtv_pct >= 50.0 and amihud_pct <= 50.0:
                return "INSTITUTIONAL_INDEX"
            if beta_idx is not None and beta_idx >= 0.60:
                return "INSTITUTIONAL_INDEX"
            if amihud_pct >= 60.0 or (beta_idx is not None and abs(beta_idx) < 0.50):
                return "TIGHT_SUPPLY_CONTROLLED"
            return "INSTITUTIONAL_INDEX"

    if (beta_idx is not None and beta_idx >= 0.70) and (
        vol_comovement_idx is None or vol_comovement_idx >= 0.30
    ):
        return "INSTITUTIONAL_INDEX"

    if (
        (vol_autocorr_1_5 is not None and vol_autocorr_1_5 >= 0.35)
        or (cv_log_vol_baseline is not None and cv_log_vol_baseline < 0.05)
        or (beta_idx is not None and abs(beta_idx) < 0.50)
    ):
        return "TIGHT_SUPPLY_CONTROLLED"

    if beta_idx is not None and beta_idx >= 0.60:
        return "INSTITUTIONAL_INDEX"
    return "TIGHT_SUPPLY_CONTROLLED"


def classify_volatility_tag(
    *,
    beta_idx: float | None,
    down_capture: float | None,
    limit_up_down_ratio: float | None,
    high_beta_threshold: float = 1.15,
    high_down_capture_threshold: float = 1.20,
    high_limit_ratio_threshold: float = 0.04,
    defensive_beta_threshold: float = 0.70,
    defensive_down_capture_threshold: float = 0.70,
    defensive_limit_ratio_threshold: float = 0.03,
) -> VolatilityTag:
    """Classify a stock's orthogonal volatility/cyclical sensitivity axis.

    Decoupled from liquidity/supply structure (``behavioral_cluster``) so a deep
    liquid high-beta stock (e.g., ``VIX``) can be represented as
    ``INSTITUTIONAL_INDEX`` + ``HIGH_BETA_SPECULATIVE``.
    """
    if (
        (beta_idx is not None and beta_idx >= high_beta_threshold)
        or (down_capture is not None and down_capture >= high_down_capture_threshold)
        or (limit_up_down_ratio is not None and limit_up_down_ratio >= high_limit_ratio_threshold)
    ):
        return "HIGH_BETA_SPECULATIVE"

    if (
        beta_idx is not None
        and abs(beta_idx) < defensive_beta_threshold
        and (down_capture is None or down_capture < defensive_down_capture_threshold)
        and (limit_up_down_ratio is None or limit_up_down_ratio < defensive_limit_ratio_threshold)
    ):
        return "DEFENSIVE"

    return "MODERATE_BETA"


def detect_regime_shift(
    *,
    adtv_baseline: float | None,
    adtv_recent: float | None,
    amihud_baseline: float | None,
    amihud_recent: float | None,
    cv_log_vol_baseline: float | None,
    cv_log_vol_recent: float | None,
    realized_vol_baseline: float | None = None,
    realized_vol_recent: float | None = None,
    adtv_high_ratio: float = 2.0,
    adtv_low_ratio: float = 0.4,
    amihud_high_ratio: float = 2.5,
    amihud_low_ratio: float = 0.3,
    cv_high_ratio: float = 1.8,
    cv_low_ratio: float = 0.4,
    rv_high_ratio: float = 1.8,
    rv_low_ratio: float = 0.5,
) -> tuple[bool, list[str]]:
    """Detect significant divergence between recent (20d) and baseline (250d) behavior."""
    triggers: list[str] = []

    if adtv_baseline is not None and adtv_recent is not None and adtv_baseline > 0.0:
        ratio = adtv_recent / adtv_baseline
        if ratio >= adtv_high_ratio:
            triggers.append(f"adtv_surge:{ratio:.2f}x")
        elif ratio <= adtv_low_ratio:
            triggers.append(f"adtv_dryup:{ratio:.2f}x")

    if amihud_baseline is not None and amihud_recent is not None and amihud_baseline > 0.0:
        ratio = amihud_recent / amihud_baseline
        if ratio >= amihud_high_ratio:
            triggers.append(f"amihud_spike:{ratio:.2f}x")
        elif ratio <= amihud_low_ratio:
            triggers.append(f"amihud_drop:{ratio:.2f}x")

    if cv_log_vol_baseline is not None and cv_log_vol_recent is not None and cv_log_vol_baseline > 0.0:
        ratio = cv_log_vol_recent / cv_log_vol_baseline
        if ratio >= cv_high_ratio:
            triggers.append(f"cv_log_vol_spike:{ratio:.2f}x")
        elif ratio <= cv_low_ratio:
            triggers.append(f"cv_log_vol_drop:{ratio:.2f}x")

    if (
        realized_vol_baseline is not None
        and realized_vol_recent is not None
        and realized_vol_baseline > 0.0
    ):
        ratio = realized_vol_recent / realized_vol_baseline
        if ratio >= rv_high_ratio:
            triggers.append(f"realized_vol_spike:{ratio:.2f}x")
        elif ratio <= rv_low_ratio:
            triggers.append(f"realized_vol_compression:{ratio:.2f}x")

    return bool(triggers), triggers


# ---------------------------------------------------------------------------
# Result Dataclass & Orchestrator
# ---------------------------------------------------------------------------


@dataclass(slots=True)
class StockProfileResult:
    """Daily Pure P&V behavioral profile for a single stock."""

    symbol: str
    profile_date: date
    peer_group: str | None = None
    market_regime: str | None = None
    behavioral_cluster: BehavioralCluster | None = None
    volatility_tag: VolatilityTag | None = None
    regime_shift_alert: bool = False
    baseline_window: int = 250
    recent_window: int = 20
    adtv_baseline: float | None = None
    adtv_recent: float | None = None
    amihud_baseline: float | None = None
    amihud_recent: float | None = None
    cv_log_vol_baseline: float | None = None
    cv_log_vol_recent: float | None = None
    vol_autocorr_1_5: float | None = None
    spike_concentration: float | None = None
    limit_up_down_ratio: float | None = None
    shadow_ratio: float | None = None
    gap_frequency: float | None = None
    up_down_vol_ratio: float | None = None
    vol_comovement_idx: float | None = None
    rs_sector: float | None = None
    liquidity_share: float | None = None
    beta_idx: float | None = None
    beta_sec_ortho: float | None = None
    up_capture: float | None = None
    down_capture: float | None = None
    residual_std: float | None = None
    residual_last: float | None = None
    percentile_ranks: dict[str, float] = field(default_factory=dict)
    metadata: dict[str, Any] = field(default_factory=dict)

    def to_db_dict(self) -> dict[str, Any]:
        """Convert to a dict matching public.stock_profiles_daily columns."""
        return {
            "symbol": self.symbol,
            "profile_date": self.profile_date.isoformat(),
            "peer_group": self.peer_group,
            "market_regime": self.market_regime,
            "behavioral_cluster": self.behavioral_cluster,
            "regime_shift_alert": bool(self.regime_shift_alert),
            "baseline_window": int(self.baseline_window),
            "recent_window": int(self.recent_window),
            "adtv_baseline": _safe_round_opt(self.adtv_baseline, 2),
            "adtv_recent": _safe_round_opt(self.adtv_recent, 2),
            "amihud_baseline": _safe_round_opt(self.amihud_baseline, 10),
            "amihud_recent": _safe_round_opt(self.amihud_recent, 10),
            "cv_log_vol_baseline": _safe_round_opt(self.cv_log_vol_baseline, 6),
            "cv_log_vol_recent": _safe_round_opt(self.cv_log_vol_recent, 6),
            "vol_autocorr_1_5": _safe_round_opt(self.vol_autocorr_1_5, 6),
            "spike_concentration": _safe_round_opt(self.spike_concentration, 6),
            "limit_up_down_ratio": _safe_round_opt(self.limit_up_down_ratio, 6),
            "shadow_ratio": _safe_round_opt(self.shadow_ratio, 6),
            "gap_frequency": _safe_round_opt(self.gap_frequency, 6),
            "up_down_vol_ratio": _safe_round_opt(self.up_down_vol_ratio, 6),
            "vol_comovement_idx": _safe_round_opt(self.vol_comovement_idx, 6),
            "rs_sector": _safe_round_opt(self.rs_sector, 6),
            "liquidity_share": _safe_round_opt(self.liquidity_share, 6),
            "beta_idx": _safe_round_opt(self.beta_idx, 6),
            "beta_sec_ortho": _safe_round_opt(self.beta_sec_ortho, 6),
            "up_capture": _safe_round_opt(self.up_capture, 6),
            "down_capture": _safe_round_opt(self.down_capture, 6),
            "residual_std": _safe_round_opt(self.residual_std, 6),
            "residual_last": _safe_round_opt(self.residual_last, 6),
            "percentile_ranks": self.percentile_ranks,
            "metadata": self.metadata,
        }


class StockProfiler:
    """Computes Pure P&V behavioral profiles across a universe of stocks."""

    def __init__(
        self,
        peer_groups_path: Path | str | None = None,
        baseline_window: int = 250,
        recent_window: int = 20,
        min_baseline_window: int = 60,
        low_liquidity_adtv: float = 5_000_000_000.0,
    ) -> None:
        self.peer_groups, self.excluded_symbols = load_peer_groups(peer_groups_path)
        self.baseline_window = int(baseline_window)
        self.recent_window = int(recent_window)
        self.min_baseline_window = int(min_baseline_window)
        self.low_liquidity_adtv = float(low_liquidity_adtv)
        self.regime_calculator = MarketRegimeCalculator()

    def get_peer_group(self, symbol: str) -> str | None:
        """Resolve a ticker's peer group (None if excluded or out-of-scope)."""
        return resolve_peer_group(symbol, self.peer_groups, self.excluded_symbols)

    def profile_universe(
        self,
        universe_prices: Mapping[str, Sequence[Any]],
        index_prices: Sequence[Any] = (),
        as_of_date: date | None = None,
        market_regime: str | None = None,
    ) -> list[StockProfileResult]:
        """Profile every eligible ticker in `universe_prices` and rank within peer groups."""
        normalized: dict[str, pd.DataFrame] = {}
        for raw_sym, prices in universe_prices.items():
            sym = str(raw_sym).strip().upper()
            if not sym or not prices:
                continue
            df = _prices_to_profile_df(prices, as_of_date=as_of_date)
            if len(df) >= self.min_baseline_window:
                normalized[sym] = df

        if not normalized:
            return []

        idx_df = _prices_to_profile_df(index_prices, as_of_date=as_of_date) if index_prices else pd.DataFrame()
        idx_returns = (
            idx_df.set_index("trade_date")["close"].pct_change().dropna()
            if not idx_df.empty
            else pd.Series(dtype=float)
        )

        # Compute market regime via MarketRegimeCalculator when not explicitly supplied.
        resolved_regime = market_regime
        if resolved_regime is None and not idx_df.empty:
            regime_res = self.regime_calculator.calculate(index_prices, as_of_date=as_of_date)
            if regime_res is not None:
                resolved_regime = regime_res.regime

        # Precompute baseline slices, return series, and total dollar volumes per ticker.
        base_dfs: dict[str, pd.DataFrame] = {}
        recent_dfs: dict[str, pd.DataFrame] = {}
        ret_series: dict[str, pd.Series] = {}
        total_dvol: dict[str, float] = {}
        group_members_present: dict[str, list[str]] = {}

        for sym, df in normalized.items():
            base_df = df.tail(self.baseline_window).reset_index(drop=True)
            rec_df = df.tail(self.recent_window).reset_index(drop=True)
            base_dfs[sym] = base_df
            recent_dfs[sym] = rec_df
            ret_series[sym] = base_df.set_index("trade_date")["close"].pct_change().dropna()

            dv_valid = pd.to_numeric(base_df["dollar_vol"], errors="coerce").dropna()
            dv_valid = dv_valid[dv_valid > 0.0]
            total_dvol[sym] = float(dv_valid.sum()) if not dv_valid.empty else 0.0

            pg = self.get_peer_group(sym)
            if pg is not None:
                group_members_present.setdefault(pg, []).append(sym)

        # Precompute equal-weight peer return matrix for each peer group.
        group_ret_frames: dict[str, pd.DataFrame] = {
            pg: pd.DataFrame({m: ret_series[m] for m in members})
            for pg, members in group_members_present.items()
        }
        group_total_dvol: dict[str, float] = {
            pg: sum(total_dvol[m] for m in members)
            for pg, members in group_members_present.items()
        }

        results: list[StockProfileResult] = []
        for sym in sorted(normalized.keys()):
            base_df = base_dfs[sym]
            rec_df = recent_dfs[sym]
            pg = self.get_peer_group(sym)
            profile_date = _parse_date(base_df["trade_date"].iloc[-1])

            # Pillar 1: Liquidity & Stability
            adtv_base = compute_adtv(base_df["dollar_vol"])
            adtv_rec = compute_adtv(rec_df["dollar_vol"])
            cv_base = compute_cv_log_vol(base_df["volume"])
            cv_rec = compute_cv_log_vol(rec_df["volume"])
            vol_autocorr = compute_vol_autocorr_1_5(base_df["volume"])
            spike_conc = compute_spike_concentration(base_df["volume"])

            # Pillar 2: Volatility & Price Morphology
            limit_ratio, limit_meta = compute_limit_up_down_ratio(base_df)
            shadow = compute_shadow_ratio(base_df)
            gap_freq, gap_mean_atr = compute_gap_frequency(base_df)
            amihud_base = compute_amihud(base_df["close"], base_df["dollar_vol"])
            amihud_rec = compute_amihud(rec_df["close"], rec_df["dollar_vol"])

            # Pillar 3: Price-Volume & Absorption
            up_down_vol = compute_up_down_vol_ratio(base_df["close"], base_df["volume"])

            # Pillar 4: Index Co-movement
            vol_comove = compute_vol_comovement(base_df, idx_df) if not idx_df.empty else None

            # Pillar 5: Relative Strength & Orthogonalized Residuals
            rs_sector: float | None = None
            liquidity_share: float | None = None
            sec_returns: pd.Series | None = None

            if pg is not None:
                members = group_members_present.get(pg, [])
                peers_excl = [m for m in members if m != sym]
                if peers_excl:
                    sec_returns = group_ret_frames[pg][peers_excl].mean(axis=1, skipna=True).dropna()
                elif members:
                    sec_returns = group_ret_frames[pg][members].mean(axis=1, skipna=True).dropna()

                if sec_returns is not None and not sec_returns.empty:
                    aligned_rs = pd.DataFrame({"s": ret_series[sym], "sec": sec_returns}).dropna()
                    if not aligned_rs.empty:
                        cum_s = float((1.0 + aligned_rs["s"]).prod())
                        cum_sec = float((1.0 + aligned_rs["sec"]).prod())
                        if cum_sec > 0.0:
                            rs_sector = (cum_s / cum_sec) - 1.0

                pg_dvol = group_total_dvol.get(pg, 0.0)
                if pg_dvol > 0.0:
                    liquidity_share = total_dvol[sym] / pg_dvol

            reg = compute_factor_regression(
                stock_returns=ret_series[sym],
                index_returns=idx_returns,
                sector_returns=sec_returns if pg is not None else None,
            )

            cluster = classify_behavioral_cluster(
                adtv_baseline=adtv_base,
                cv_log_vol_baseline=cv_base,
                vol_autocorr_1_5=vol_autocorr,
                spike_concentration=spike_conc,
                limit_up_down_ratio=limit_ratio,
                vol_comovement_idx=vol_comove,
                beta_idx=reg["beta_idx"],
                low_liquidity_adtv=self.low_liquidity_adtv,
            )

            vol_tag = classify_volatility_tag(
                beta_idx=reg["beta_idx"],
                down_capture=reg["down_capture"],
                limit_up_down_ratio=limit_ratio,
            )

            rets_b = ret_series[sym].dropna()
            rets_r = rets_b.tail(self.recent_window)
            rv_base = float(rets_b.std(ddof=1)) if len(rets_b) >= 2 else None
            rv_rec = float(rets_r.std(ddof=1)) if len(rets_r) >= 2 else None
            rv_ratio = (rv_rec / rv_base) if (rv_base and rv_base > 0.0 and rv_rec is not None) else None

            shift_alert, shift_triggers = detect_regime_shift(
                adtv_baseline=adtv_base,
                adtv_recent=adtv_rec,
                amihud_baseline=amihud_base,
                amihud_recent=amihud_rec,
                cv_log_vol_baseline=cv_base,
                cv_log_vol_recent=cv_rec,
                realized_vol_baseline=rv_base,
                realized_vol_recent=rv_rec,
            )

            results.append(
                StockProfileResult(
                    symbol=sym,
                    profile_date=profile_date,
                    peer_group=pg,
                    market_regime=resolved_regime,
                    behavioral_cluster=cluster,
                    volatility_tag=vol_tag,
                    regime_shift_alert=shift_alert,
                    baseline_window=self.baseline_window,
                    recent_window=self.recent_window,
                    adtv_baseline=adtv_base,
                    adtv_recent=adtv_rec,
                    amihud_baseline=amihud_base,
                    amihud_recent=amihud_rec,
                    cv_log_vol_baseline=cv_base,
                    cv_log_vol_recent=cv_rec,
                    vol_autocorr_1_5=vol_autocorr,
                    spike_concentration=spike_conc,
                    limit_up_down_ratio=limit_ratio,
                    shadow_ratio=shadow,
                    gap_frequency=gap_freq,
                    up_down_vol_ratio=up_down_vol,
                    vol_comovement_idx=vol_comove,
                    rs_sector=rs_sector,
                    liquidity_share=liquidity_share,
                    beta_idx=reg["beta_idx"],
                    beta_sec_ortho=reg["beta_sec_ortho"],
                    up_capture=reg["up_capture"],
                    down_capture=reg["down_capture"],
                    residual_std=reg["residual_std"],
                    residual_last=reg["residual_last"],
                    percentile_ranks={},
                    metadata={
                        "bars_baseline": len(base_df),
                        "bars_recent": len(rec_df),
                        "limit_stats": limit_meta,
                        "gap_mean_atr": _safe_round_opt(gap_mean_atr, 6),
                        "shift_triggers": shift_triggers,
                        "volatility_tag": vol_tag,
                        "realized_vol_ratio": _safe_round_opt(rv_ratio, 4),
                    },
                )
            )

        self._assign_percentile_ranks(results)
        for r in results:
            if r.percentile_ranks:
                r.behavioral_cluster = classify_behavioral_cluster(
                    adtv_baseline=r.adtv_baseline,
                    cv_log_vol_baseline=r.cv_log_vol_baseline,
                    vol_autocorr_1_5=r.vol_autocorr_1_5,
                    spike_concentration=r.spike_concentration,
                    limit_up_down_ratio=r.limit_up_down_ratio,
                    vol_comovement_idx=r.vol_comovement_idx,
                    beta_idx=r.beta_idx,
                    low_liquidity_adtv=self.low_liquidity_adtv,
                    percentile_ranks=r.percentile_ranks,
                )
        return results

    def profile_symbol(
        self,
        symbol: str,
        prices: Sequence[Any],
        index_prices: Sequence[Any] = (),
        peer_prices: Mapping[str, Sequence[Any]] | None = None,
        as_of_date: date | None = None,
        market_regime: str | None = None,
    ) -> StockProfileResult | None:
        """Convenience wrapper to profile a single ticker."""
        sym = symbol.strip().upper()
        universe: dict[str, Sequence[Any]] = {sym: prices}
        if peer_prices:
            for p_sym, p_rows in peer_prices.items():
                key = str(p_sym).strip().upper()
                if key != sym:
                    universe[key] = p_rows
        results = self.profile_universe(
            universe_prices=universe,
            index_prices=index_prices,
            as_of_date=as_of_date,
            market_regime=market_regime,
        )
        for res in results:
            if res.symbol == sym:
                return res
        return None

    @staticmethod
    def _assign_percentile_ranks(results: list[StockProfileResult]) -> None:
        """Assign 0..100 percentile ranks within each of the 4 peer groups."""
        by_group: dict[str, list[StockProfileResult]] = {}
        for r in results:
            if r.peer_group is not None:
                by_group.setdefault(r.peer_group, []).append(r)

        for group_results in by_group.values():
            for metric in RANKED_METRICS:
                vals: list[tuple[StockProfileResult, float]] = []
                for r in group_results:
                    v = getattr(r, metric)
                    if v is not None and not (isinstance(v, float) and (math.isnan(v) or math.isinf(v))):
                        vals.append((r, float(v)))
                if not vals:
                    continue
                n = len(vals)
                if n == 1:
                    vals[0][0].percentile_ranks[metric] = 100.0
                    continue
                series = pd.Series([v for _, v in vals])
                ranks = series.rank(method="average")
                pcts = ((ranks - 1.0) / (n - 1.0)) * 100.0
                for (r, _), pct in zip(vals, pcts):
                    r.percentile_ranks[metric] = round(float(pct), 2)
