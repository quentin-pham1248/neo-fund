"""Technical, fundamental, market regime, and volume profile analyzers."""

from __future__ import annotations

import logging
import math
from dataclasses import dataclass, field
from datetime import date, datetime
from typing import Any, Iterable, Literal, Sequence

import pandas as pd

from fund.db.repository import FundRepository

logger = logging.getLogger(__name__)

SignalLabel = Literal["BULLISH", "NEUTRAL", "BEARISH"]
RegimeLabel = Literal["RISK_ON", "NEUTRAL", "RISK_OFF"]

REGIME_MAX_MARGIN: dict[RegimeLabel, float] = {
    "RISK_ON": 0.40,
    "NEUTRAL": 0.0,
    "RISK_OFF": 0.0,
}

BULLISH_VSA_SIGNALS = frozenset({"STOPPING_VOLUME", "NO_SUPPLY", "EFFORT_TO_RISE_SOS"})
BEARISH_VSA_SIGNALS = frozenset({"UPTHRUST_UT", "EFFORT_WITHOUT_RESULT", "NO_DEMAND"})


@dataclass(slots=True)
class SignalResult:
    """Computed technical + fundamental signal for a single ticker."""

    symbol: str
    signal_date: date
    signal: SignalLabel
    score: float
    last_close: float
    ma20: float | None = None
    ma50: float | None = None
    ma200: float | None = None
    rsi14: float | None = None
    volume_ratio: float | None = None
    high_52w: float | None = None
    low_52w: float | None = None
    pe: float | None = None
    pb: float | None = None
    roe: float | None = None
    rationale: str = ""
    metadata: dict[str, Any] | None = None

    def to_db_dict(self) -> dict[str, Any]:
        """Convert to a dict matching public.agent_signals columns."""
        return {
            "symbol": self.symbol,
            "signal_date": self.signal_date.isoformat(),
            "signal": self.signal,
            "score": round(self.score, 2),
            "ma20": _round_opt(self.ma20, 4),
            "ma50": _round_opt(self.ma50, 4),
            "ma200": _round_opt(self.ma200, 4),
            "rsi14": _round_opt(self.rsi14, 4),
            "volume_ratio": _round_opt(self.volume_ratio, 4),
            "high_52w": _round_opt(self.high_52w, 4),
            "low_52w": _round_opt(self.low_52w, 4),
            "pe": _round_opt(self.pe, 4),
            "pb": _round_opt(self.pb, 4),
            "roe": _round_opt(self.roe, 6),
            "rationale": self.rationale,
            "metadata": self.metadata or {"last_close": self.last_close},
        }


def _round_opt(value: float | None, digits: int) -> float | None:
    if value is None or pd.isna(value):
        return None
    return round(float(value), digits)


def _parse_date(value: Any) -> date:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    return date.fromisoformat(str(value)[:10])


def _get_field(item: Any, key: str, default: Any = None) -> Any:
    if isinstance(item, dict):
        return item.get(key, default)
    return getattr(item, key, default)


def compute_rsi14(closes: pd.Series) -> float | None:
    """Compute Wilder's 14-period RSI from a close price series."""
    if len(closes) < 15:
        return None
    delta = closes.diff()
    gains = delta.clip(lower=0.0)
    losses = (-delta).clip(lower=0.0)
    avg_gain = gains.ewm(alpha=1.0 / 14.0, min_periods=14, adjust=False).mean()
    avg_loss = losses.ewm(alpha=1.0 / 14.0, min_periods=14, adjust=False).mean()
    last_gain = float(avg_gain.iloc[-1])
    last_loss = float(avg_loss.iloc[-1])
    if last_loss == 0.0:
        return 100.0 if last_gain > 0.0 else 50.0
    rs = last_gain / last_loss
    return 100.0 - (100.0 / (1.0 + rs))


def _pick_latest_fundamental(fundamentals: Sequence[Any]) -> Any | None:
    if not fundamentals:
        return None
    return max(
        fundamentals,
        key=lambda f: (
            int(_get_field(f, "year", 0) or 0),
            int(_get_field(f, "quarter", 0) or 0),
            1 if _get_field(f, "period_type", "Y") == "Q" else 0,
        ),
    )


def _prices_to_dataframe(
    prices: Sequence[Any],
    as_of_date: date | None = None,
) -> pd.DataFrame:
    """Normalize OHLCV records (dicts or objects) into a sorted DataFrame."""
    rows: list[dict[str, Any]] = []
    for p in prices:
        dt = _parse_date(_get_field(p, "trade_date"))
        if as_of_date is not None and dt > as_of_date:
            continue
        close_adj = _get_field(p, "close_price_adjusted")
        adj_close = _get_field(p, "adj_close")
        close_val = (
            close_adj
            if close_adj is not None
            else (adj_close if adj_close is not None else _get_field(p, "close"))
        )
        if close_val is None:
            continue
        close_f = float(close_val)
        open_adj = _get_field(p, "open_price_adjusted")
        open_raw = open_adj if open_adj is not None else _get_field(p, "open")
        high_adj = _get_field(p, "highest_price_adjusted")
        high_raw = high_adj if high_adj is not None else _get_field(p, "high")
        low_adj = _get_field(p, "lowest_price_adjusted")
        low_raw = low_adj if low_adj is not None else _get_field(p, "low")
        vol_raw = _get_field(p, "volume")
        rows.append(
            {
                "trade_date": dt,
                "open": float(open_raw) if open_raw is not None else close_f,
                "high": float(high_raw) if high_raw is not None else close_f,
                "low": float(low_raw) if low_raw is not None else close_f,
                "close": close_f,
                "volume": float(vol_raw) if vol_raw is not None else 0.0,
            }
        )

    if not rows:
        return pd.DataFrame(columns=["trade_date", "open", "high", "low", "close", "volume"])

    return (
        pd.DataFrame(rows)
        .sort_values("trade_date")
        .drop_duplicates("trade_date", keep="last")
        .reset_index(drop=True)
    )


def analyze_ticker(
    symbol: str,
    prices: Sequence[Any],
    fundamentals: Sequence[Any] = (),
    as_of_date: date | None = None,
) -> SignalResult | None:
    """Compute technical + fundamental indicators and composite 0-100 signal."""
    if not prices:
        return None

    df = _prices_to_dataframe(prices, as_of_date=as_of_date)
    if df.empty:
        return None
    closes = df["close"].astype(float)
    volumes = df["volume"].astype(float)

    last_date: date = df["trade_date"].iloc[-1]
    last_close = float(closes.iloc[-1])

    ma20 = float(closes.rolling(20).mean().iloc[-1]) if len(closes) >= 20 else None
    ma50 = float(closes.rolling(50).mean().iloc[-1]) if len(closes) >= 50 else None
    ma200 = float(closes.rolling(200).mean().iloc[-1]) if len(closes) >= 200 else None
    rsi14 = compute_rsi14(closes)

    volume_ratio: float | None = None
    if len(volumes) >= 20:
        avg_vol20 = float(volumes.tail(20).mean())
        if avg_vol20 > 0:
            volume_ratio = float(volumes.iloc[-1]) / avg_vol20

    window_52w = df.tail(252)
    high_52w = float(window_52w["high"].max()) if not window_52w.empty else None
    low_52w = float(window_52w["low"].min()) if not window_52w.empty else None

    latest_fund = _pick_latest_fundamental(fundamentals)
    pe = float(_get_field(latest_fund, "pe")) if latest_fund and _get_field(latest_fund, "pe") is not None else None
    pb = float(_get_field(latest_fund, "pb")) if latest_fund and _get_field(latest_fund, "pb") is not None else None
    roe = float(_get_field(latest_fund, "roe")) if latest_fund and _get_field(latest_fund, "roe") is not None else None

    score = 50.0
    reasons: list[str] = []

    # Trend component
    if ma20 is not None:
        if last_close > ma20:
            score += 6.0
            reasons.append("Above MA20")
        else:
            score -= 6.0
            reasons.append("Below MA20")
    if ma50 is not None:
        if last_close > ma50:
            score += 7.0
            reasons.append("Above MA50")
        else:
            score -= 7.0
            reasons.append("Below MA50")
    if ma200 is not None:
        if last_close > ma200:
            score += 7.0
            reasons.append("Above MA200")
        else:
            score -= 7.0
            reasons.append("Below MA200")

    # RSI-14 momentum component
    if rsi14 is not None:
        if 50.0 <= rsi14 <= 70.0:
            score += 8.0
            reasons.append(f"RSI14={rsi14:.1f} bullish")
        elif rsi14 < 30.0:
            score += 10.0
            reasons.append(f"RSI14={rsi14:.1f} oversold")
        elif rsi14 < 45.0:
            score -= 4.0
            reasons.append(f"RSI14={rsi14:.1f} weak")
        elif rsi14 > 75.0:
            score -= 6.0
            reasons.append(f"RSI14={rsi14:.1f} overbought")

    # Volume confirmation
    if volume_ratio is not None:
        is_uptrend = ma20 is None or last_close >= ma20
        if volume_ratio >= 1.5:
            score += 6.0 if is_uptrend else -4.0
            reasons.append(f"VolRatio={volume_ratio:.2f}x")
        elif volume_ratio >= 1.1:
            score += 3.0 if is_uptrend else -2.0

    # 52-week range position
    if high_52w is not None and low_52w is not None and high_52w > low_52w:
        pos = (last_close - low_52w) / (high_52w - low_52w)
        if pos >= 0.8:
            score += 5.0
            reasons.append("Near 52w high")
        elif pos <= 0.2:
            score -= 5.0
            reasons.append("Near 52w low")

    # Fundamental quality & valuation
    if pe is not None:
        if 0 < pe <= 15.0:
            score += 5.0
            reasons.append(f"PE={pe:.1f}")
        elif 15.0 < pe <= 22.0:
            score += 2.0
        elif pe > 30.0 or pe < 0:
            score -= 5.0
            reasons.append(f"PE={pe:.1f} stretched")

    if pb is not None:
        if 0 < pb <= 2.0:
            score += 4.0
        elif pb > 4.0:
            score -= 4.0

    if roe is not None:
        roe_dec = roe / 100.0 if abs(roe) > 1.5 else roe
        if roe_dec >= 0.15:
            score += 6.0
            reasons.append(f"ROE={roe_dec * 100:.1f}%")
        elif roe_dec >= 0.10:
            score += 2.0
        elif roe_dec < 0.05:
            score -= 5.0

    score = max(0.0, min(100.0, round(score, 2)))
    if score >= 65.0:
        signal: SignalLabel = "BULLISH"
    elif score <= 35.0:
        signal = "BEARISH"
    else:
        signal = "NEUTRAL"

    return SignalResult(
        symbol=symbol.upper(),
        signal_date=last_date,
        signal=signal,
        score=score,
        last_close=last_close,
        ma20=ma20,
        ma50=ma50,
        ma200=ma200,
        rsi14=rsi14,
        volume_ratio=volume_ratio,
        high_52w=high_52w,
        low_52w=low_52w,
        pe=pe,
        pb=pb,
        roe=roe,
        rationale="; ".join(reasons) if reasons else "Baseline neutral",
        metadata={"last_close": last_close, "bars": len(df)},
    )


class MarketAnalyzer:
    """Runs technical + fundamental analysis across the tracked universe."""

    def __init__(self, repository: FundRepository) -> None:
        self.repository = repository

    def analyze_universe(
        self,
        as_of_date: date | None = None,
        symbols: Iterable[str] | None = None,
        persist: bool = True,
    ) -> list[SignalResult]:
        """Analyze non-benchmark tickers in DB and optionally persist signals."""
        if symbols is not None:
            target_symbols = sorted({s.strip().upper() for s in symbols if s.strip()})
        else:
            tickers = self.repository.get_tickers()
            target_symbols = [
                str(t["symbol"]).upper()
                for t in tickers
                if not t.get("is_benchmark", False)
            ]

        results: list[SignalResult] = []
        for sym in target_symbols:
            try:
                prices = self.repository.get_prices(sym, end_date=as_of_date)
                fundamentals = self.repository.get_fundamentals(sym, start_year=2021)
                sig = analyze_ticker(sym, prices, fundamentals, as_of_date=as_of_date)
                if sig is None:
                    continue
                if persist:
                    self.repository.insert_signal(sig.to_db_dict())
                results.append(sig)
            except Exception as exc:
                logger.warning("Analysis failed for %s: %s", sym, exc)

        results.sort(key=lambda r: r.score, reverse=True)
        return results


# ---------------------------------------------------------------------------
# Layer 1 Quantitative Calculators (Pure Python — No LLM)
# ---------------------------------------------------------------------------


def _sma(series: pd.Series, window: int) -> float | None:
    """Return the latest simple moving average or None if insufficient bars."""
    if len(series) < window or window <= 0:
        return None
    val = float(series.rolling(window).mean().iloc[-1])
    return None if math.isnan(val) else val


def _resample_weekly(df: pd.DataFrame) -> pd.DataFrame:
    """Resample daily OHLCV DataFrame to weekly (Friday close) bars."""
    if df.empty:
        return df.copy()
    wdf = df.copy()
    wdf["dt"] = pd.to_datetime(wdf["trade_date"])
    weekly = (
        wdf.set_index("dt")
        .resample("W-FRI")
        .agg(
            {
                "trade_date": "last",
                "open": "first",
                "high": "max",
                "low": "min",
                "close": "last",
                "volume": "sum",
            }
        )
        .dropna(subset=["close"])
        .reset_index(drop=True)
    )
    return weekly


def _iso_week_id(dt: date) -> str:
    """Format a date as ISO week identifier YYYY-Www."""
    iso_year, iso_week, _ = dt.isocalendar()
    return f"{iso_year}-W{iso_week:02d}"


def count_distribution_days(
    df: pd.DataFrame,
    window: int = 25,
    drop_threshold: float = -0.002,
) -> int:
    """Count distribution days in the last `window` sessions.

    A distribution day occurs when daily close drops > 0.2% (return < -0.002)
    on volume strictly higher than the previous session's volume.
    """
    if len(df) < 2 or window <= 0:
        return 0
    recent = df.tail(window + 1).reset_index(drop=True)
    count = 0
    for i in range(1, len(recent)):
        prev_close = float(recent["close"].iloc[i - 1])
        curr_close = float(recent["close"].iloc[i])
        prev_vol = float(recent["volume"].iloc[i - 1])
        curr_vol = float(recent["volume"].iloc[i])
        if prev_close <= 0.0 or prev_vol <= 0.0:
            continue
        pct_change = (curr_close - prev_close) / prev_close
        if pct_change < drop_threshold and curr_vol > prev_vol:
            count += 1
    return count


def detect_vsa_signals(
    df: pd.DataFrame,
    lookback_bars: int = 5,
    timeframe: str = "1D",
) -> dict[str, Any]:
    """Detect Wyckoff/VSA candlestick signals over the most recent `lookback_bars`.

    Signals detected:
    - Bullish: STOPPING_VOLUME, NO_SUPPLY, EFFORT_TO_RISE_SOS
    - Bearish: UPTHRUST_UT, EFFORT_WITHOUT_RESULT, NO_DEMAND
    """
    if len(df) < 3:
        return {"bullish": [], "bearish": [], "events": [], "latest_bar": None}

    work = df.copy().reset_index(drop=True)
    work["spread"] = (work["high"] - work["low"]).clip(lower=0.0)
    work["vol_ma20"] = work["volume"].rolling(20, min_periods=5).mean()
    work["spread_ma20"] = work["spread"].rolling(20, min_periods=5).mean()
    work["prior_high5"] = work["high"].shift(1).rolling(5, min_periods=1).max()

    start_idx = max(2, len(work) - max(1, lookback_bars))
    events: list[dict[str, Any]] = []
    bullish_seen: list[str] = []
    bearish_seen: list[str] = []

    for i in range(start_idx, len(work)):
        row = work.iloc[i]
        prev1 = work.iloc[i - 1]
        prev2 = work.iloc[i - 2]

        curr_close = float(row["close"])
        prev_close = float(prev1["close"])
        curr_high = float(row["high"])
        curr_low = float(row["low"])
        curr_vol = float(row["volume"])
        prev1_vol = float(prev1["volume"])
        prev2_vol = float(prev2["volume"])
        spread = float(row["spread"])

        vol_ma20 = float(row["vol_ma20"]) if not pd.isna(row["vol_ma20"]) else float(
            work["volume"].iloc[: i + 1].mean()
        )
        spread_ma20 = float(row["spread_ma20"]) if not pd.isna(row["spread_ma20"]) else float(
            work["spread"].iloc[: i + 1].mean()
        )
        prior_high5 = float(row["prior_high5"]) if not pd.isna(row["prior_high5"]) else float(prev1["high"])

        close_pos = (curr_close - curr_low) / spread if spread > 0.0 else 0.5
        vol_ratio = curr_vol / vol_ma20 if vol_ma20 > 0.0 else 1.0
        spread_ratio = spread / spread_ma20 if spread_ma20 > 0.0 else 1.0
        pct_change = (curr_close - prev_close) / prev_close if prev_close > 0.0 else 0.0

        bar_date = _parse_date(row["trade_date"]).isoformat()
        bar_signals: list[str] = []

        # 1. Stopping Volume: deep drop / down bar, closes in upper half, very high volume
        if (curr_close < prev_close or curr_low < float(prev1["low"])) and close_pos >= 0.50 and vol_ratio >= 1.50:
            bar_signals.append("STOPPING_VOLUME")

        # 2. No Supply: slight dip / flat, narrow spread, volume < previous 2 sessions
        if curr_close <= prev_close and spread_ratio <= 0.85 and close_pos <= 0.65:
            if curr_vol < prev1_vol and curr_vol < prev2_vol:
                bar_signals.append("NO_SUPPLY")

        # 3. Effort to Rise (SOS): wide up bar, close > 70% range, volume >= 1.3x MA20
        if curr_close > prev_close and spread_ratio >= 1.0 and close_pos > 0.70 and vol_ratio >= 1.30:
            bar_signals.append("EFFORT_TO_RISE_SOS")

        # 4. Upthrust (UT): breaks above prior 5-bar high then closes in lower half on high volume
        if curr_high > prior_high5 and close_pos <= 0.50 and (vol_ratio >= 1.30 or curr_vol > prev1_vol):
            bar_signals.append("UPTHRUST_UT")

        # 5. Effort without Result: very high volume (>= 1.5x MA20) but narrow spread or tiny net move
        if vol_ratio >= 1.50 and (spread_ratio <= 0.75 or abs(pct_change) < 0.003):
            if "STOPPING_VOLUME" not in bar_signals:
                bar_signals.append("EFFORT_WITHOUT_RESULT")

        # 6. No Demand: weak bounce/up bar, narrow spread, volume < previous 2 sessions
        if curr_close > prev_close and spread_ratio <= 0.85:
            if curr_vol < prev1_vol and curr_vol < prev2_vol:
                bar_signals.append("NO_DEMAND")

        for sig in bar_signals:
            events.append({"signal": sig, "date": bar_date, "timeframe": timeframe})
            if sig in BULLISH_VSA_SIGNALS and sig not in bullish_seen:
                bullish_seen.append(sig)
            elif sig in BEARISH_VSA_SIGNALS and sig not in bearish_seen:
                bearish_seen.append(sig)

    last = work.iloc[-1]
    last_spread = float(last["spread"])
    last_close_pos = (float(last["close"]) - float(last["low"])) / last_spread if last_spread > 0.0 else 0.5
    last_vol_ma20 = float(last["vol_ma20"]) if not pd.isna(last["vol_ma20"]) else 0.0
    last_vol_ratio = float(last["volume"]) / last_vol_ma20 if last_vol_ma20 > 0.0 else None

    return {
        "bullish": bullish_seen,
        "bearish": bearish_seen,
        "events": events,
        "latest_bar": {
            "date": _parse_date(last["trade_date"]).isoformat(),
            "close_pos": round(last_close_pos, 4),
            "vol_ratio": round(last_vol_ratio, 4) if last_vol_ratio is not None else None,
        },
    }


@dataclass(slots=True)
class MarketRegimeResult:
    """Weekly market regime classification and quantitative diagnostics."""

    week_id: str
    as_of_date: date
    regime: RegimeLabel
    vnindex_close: float
    vn30_close: float | None = None
    distribution_days: int = 0
    breadth_pct_above_ma50: float | None = None
    vsa_signals: dict[str, Any] = field(default_factory=dict)
    max_margin_allowed: float = 0.0
    notes: str = ""
    ma20: float | None = None
    ma50: float | None = None
    ma200: float | None = None
    ma10w: float | None = None
    ma20w: float | None = None
    ma50w: float | None = None
    vn30_ma20: float | None = None
    vn30_ma50: float | None = None
    vn30_ma200: float | None = None

    def to_db_dict(self) -> dict[str, Any]:
        """Convert to a dict matching public.market_regime_weekly columns."""
        return {
            "week_id": self.week_id,
            "as_of_date": self.as_of_date.isoformat(),
            "regime": self.regime,
            "vnindex_close": round(self.vnindex_close, 4),
            "vn30_close": _round_opt(self.vn30_close, 4),
            "distribution_days": int(self.distribution_days),
            "breadth_pct_above_ma50": _round_opt(self.breadth_pct_above_ma50, 2),
            "vsa_signals": self.vsa_signals,
            "max_margin_allowed": round(self.max_margin_allowed, 4),
            "notes": self.notes,
        }


class MarketRegimeCalculator:
    """Pure-Python weekly Market Regime calculator for VNINDEX / VN30."""

    def __init__(self, distribution_window: int = 25, vsa_lookback_bars: int = 5) -> None:
        self.distribution_window = distribution_window
        self.vsa_lookback_bars = vsa_lookback_bars

    @staticmethod
    def compute_breadth_above_ma50(
        universe_prices: dict[str, Sequence[Any]],
        as_of_date: date | None = None,
    ) -> float | None:
        """Compute % of universe stocks trading above their 50-day SMA."""
        if not universe_prices:
            return None
        eligible = 0
        above = 0
        for prices in universe_prices.values():
            df = _prices_to_dataframe(prices, as_of_date=as_of_date)
            if len(df) < 50:
                continue
            ma50 = _sma(df["close"], 50)
            if ma50 is None:
                continue
            eligible += 1
            if float(df["close"].iloc[-1]) > ma50:
                above += 1
        if eligible == 0:
            return None
        return round((above / eligible) * 100.0, 2)

    def calculate(
        self,
        vnindex_prices: Sequence[Any],
        vn30_prices: Sequence[Any] = (),
        universe_prices: dict[str, Sequence[Any]] | None = None,
        breadth_pct_above_ma50: float | None = None,
        as_of_date: date | None = None,
    ) -> MarketRegimeResult | None:
        """Compute weekly Market Regime (RISK_ON / NEUTRAL / RISK_OFF)."""
        idx_df = _prices_to_dataframe(vnindex_prices, as_of_date=as_of_date)
        if idx_df.empty:
            return None

        last_date: date = _parse_date(idx_df["trade_date"].iloc[-1])
        vnindex_close = float(idx_df["close"].iloc[-1])
        ma20 = _sma(idx_df["close"], 20)
        ma50 = _sma(idx_df["close"], 50)
        ma200 = _sma(idx_df["close"], 200)

        weekly_df = _resample_weekly(idx_df)
        ma10w = _sma(weekly_df["close"], 10)
        ma20w = _sma(weekly_df["close"], 20)
        ma50w = _sma(weekly_df["close"], 50)

        vn30_df = _prices_to_dataframe(vn30_prices, as_of_date=as_of_date) if vn30_prices else pd.DataFrame()
        vn30_close = float(vn30_df["close"].iloc[-1]) if not vn30_df.empty else None
        vn30_ma20 = _sma(vn30_df["close"], 20) if not vn30_df.empty else None
        vn30_ma50 = _sma(vn30_df["close"], 50) if not vn30_df.empty else None
        vn30_ma200 = _sma(vn30_df["close"], 200) if not vn30_df.empty else None

        dist_days = count_distribution_days(idx_df, window=self.distribution_window)
        vsa_daily = detect_vsa_signals(idx_df, lookback_bars=self.vsa_lookback_bars, timeframe="1D")
        vsa_weekly = detect_vsa_signals(weekly_df, lookback_bars=1, timeframe="1W")

        combined_bullish = list(dict.fromkeys(vsa_daily["bullish"] + vsa_weekly["bullish"]))
        combined_bearish = list(dict.fromkeys(vsa_daily["bearish"] + vsa_weekly["bearish"]))
        vsa_signals = {
            "bullish": combined_bullish,
            "bearish": combined_bearish,
            "events": vsa_daily["events"] + vsa_weekly["events"],
            "latest_bar": vsa_daily["latest_bar"],
        }

        breadth = breadth_pct_above_ma50
        if breadth is None and universe_prices is not None:
            breadth = self.compute_breadth_above_ma50(universe_prices, as_of_date=last_date)

        regime, notes = self._classify_regime(
            vnindex_close=vnindex_close,
            ma20=ma20,
            ma50=ma50,
            ma200=ma200,
            dist_days=dist_days,
            breadth=breadth,
            bullish_vsa=combined_bullish,
            bearish_vsa=combined_bearish,
        )

        return MarketRegimeResult(
            week_id=_iso_week_id(last_date),
            as_of_date=last_date,
            regime=regime,
            vnindex_close=vnindex_close,
            vn30_close=vn30_close,
            distribution_days=dist_days,
            breadth_pct_above_ma50=breadth,
            vsa_signals=vsa_signals,
            max_margin_allowed=REGIME_MAX_MARGIN[regime],
            notes=notes,
            ma20=ma20,
            ma50=ma50,
            ma200=ma200,
            ma10w=ma10w,
            ma20w=ma20w,
            ma50w=ma50w,
            vn30_ma20=vn30_ma20,
            vn30_ma50=vn30_ma50,
            vn30_ma200=vn30_ma200,
        )

    @staticmethod
    def _classify_regime(
        *,
        vnindex_close: float,
        ma20: float | None,
        ma50: float | None,
        ma200: float | None,
        dist_days: int,
        breadth: float | None,
        bullish_vsa: list[str],
        bearish_vsa: list[str],
    ) -> tuple[RegimeLabel, str]:
        reasons: list[str] = []

        below_ma50 = ma50 is not None and vnindex_close < ma50
        below_ma200 = ma200 is not None and vnindex_close < ma200
        below_ma20 = ma20 is not None and vnindex_close < ma20
        weak_breadth = breadth is not None and breadth < 30.0
        strong_breadth = breadth is None or breadth > 50.0

        # RISK_OFF triggers
        if below_ma50:
            reasons.append("VNINDEX < MA50")
        if below_ma200:
            reasons.append("VNINDEX < MA200")
        if dist_days >= 5:
            reasons.append(f"DistributionDays={dist_days} (>=5)")
        if weak_breadth:
            reasons.append(f"Breadth={breadth:.1f}% (<30%)")

        if below_ma50 or below_ma200 or dist_days >= 5 or weak_breadth:
            return "RISK_OFF", "; ".join(reasons)

        if dist_days >= 4 and bearish_vsa and below_ma20:
            reasons.append(f"DistributionDays={dist_days}, below MA20 with VSA warnings {bearish_vsa}")
            return "RISK_OFF", "; ".join(reasons)

        # RISK_ON triggers
        above_ma20 = ma20 is None or vnindex_close > ma20
        above_ma50 = ma50 is None or vnindex_close > ma50
        has_unconfirmed_bear_vsa = bool(bearish_vsa) and not bool(bullish_vsa)

        if above_ma20 and above_ma50 and strong_breadth and dist_days <= 3 and not has_unconfirmed_bear_vsa:
            reasons.append("VNINDEX > MA20 & MA50")
            if breadth is not None:
                reasons.append(f"Breadth={breadth:.1f}%")
            reasons.append(f"DistributionDays={dist_days}")
            if bullish_vsa:
                reasons.append(f"VSA+={','.join(bullish_vsa)}")
            return "RISK_ON", "; ".join(reasons)

        # Otherwise NEUTRAL
        if below_ma20:
            reasons.append("VNINDEX < MA20")
        if breadth is not None and 30.0 <= breadth <= 50.0:
            reasons.append(f"Breadth={breadth:.1f}% (30-50%)")
        if dist_days == 4:
            reasons.append("DistributionDays=4")
        if has_unconfirmed_bear_vsa:
            reasons.append(f"VSA-={','.join(bearish_vsa)}")
        if not reasons:
            reasons.append("Sideways / awaiting confirmation")
        return "NEUTRAL", "; ".join(reasons)


@dataclass(slots=True)
class VolumeProfileResult:
    """Volume Profile summary (POC, VAH, VAL, HVN/LVN zones) for a symbol."""

    symbol: str
    as_of_date: date
    lookback_days: int
    poc: float
    vah: float
    val: float
    hvn_zones: list[dict[str, float]] = field(default_factory=list)
    lvn_zones: list[dict[str, float]] = field(default_factory=list)
    total_volume: float = 0.0
    bars_used: int = 0

    def to_db_dict(self) -> dict[str, Any]:
        """Convert to a dict matching public.stock_volume_profile columns."""
        return {
            "symbol": self.symbol,
            "as_of_date": self.as_of_date.isoformat(),
            "lookback_days": int(self.lookback_days),
            "poc": round(self.poc, 4),
            "vah": round(self.vah, 4),
            "val": round(self.val, 4),
            "hvn_zones": self.hvn_zones,
            "lvn_zones": self.lvn_zones,
        }


class VolumeProfileCalculator:
    """Pure-Python Volume Profile calculator (POC, 70% VAH/VAL, HVN/LVN zones)."""

    def __init__(
        self,
        num_bins: int = 50,
        value_area_pct: float = 0.70,
        default_lookback_days: int = 250,
    ) -> None:
        if num_bins < 2:
            raise ValueError("num_bins must be >= 2")
        if not (0.0 < value_area_pct <= 1.0):
            raise ValueError("value_area_pct must be in (0, 1]")
        self.num_bins = num_bins
        self.value_area_pct = value_area_pct
        self.default_lookback_days = default_lookback_days

    def calculate(
        self,
        symbol: str,
        prices: Sequence[Any],
        lookback_days: int | None = None,
        as_of_date: date | None = None,
    ) -> VolumeProfileResult | None:
        """Compute Volume Profile from OHLCV daily bars over `lookback_days`."""
        lb = lookback_days if lookback_days is not None else self.default_lookback_days
        if lb <= 0:
            raise ValueError("lookback_days must be positive")

        df = _prices_to_dataframe(prices, as_of_date=as_of_date)
        if df.empty:
            return None

        window_df = df.tail(lb).reset_index(drop=True)
        last_date: date = _parse_date(window_df["trade_date"].iloc[-1])

        min_low = float(window_df["low"].min())
        max_high = float(window_df["high"].max())
        total_vol = float(window_df["volume"].sum())

        if max_high <= min_low or total_vol <= 0.0:
            mid = float(window_df["close"].iloc[-1])
            return VolumeProfileResult(
                symbol=symbol.upper(),
                as_of_date=last_date,
                lookback_days=lb,
                poc=mid,
                vah=max_high,
                val=min_low,
                hvn_zones=[],
                lvn_zones=[],
                total_volume=total_vol,
                bars_used=len(window_df),
            )

        bin_width = (max_high - min_low) / self.num_bins
        bin_lows = [min_low + i * bin_width for i in range(self.num_bins)]
        bin_highs = [min_low + (i + 1) * bin_width for i in range(self.num_bins)]
        bin_mids = [(lo + hi) * 0.5 for lo, hi in zip(bin_lows, bin_highs)]
        bin_vols = [0.0] * self.num_bins

        for _, row in window_df.iterrows():
            vol = float(row["volume"])
            if vol <= 0.0:
                continue
            bar_lo = float(row["low"])
            bar_hi = float(row["high"])
            bar_range = bar_hi - bar_lo
            if bar_range <= 0.0:
                idx = min(self.num_bins - 1, max(0, int((float(row["close"]) - min_low) / bin_width)))
                bin_vols[idx] += vol
                continue

            start_bin = max(0, int((bar_lo - min_low) / bin_width))
            end_bin = min(self.num_bins - 1, int((bar_hi - min_low) / bin_width))
            for b in range(start_bin, end_bin + 1):
                overlap = min(bar_hi, bin_highs[b]) - max(bar_lo, bin_lows[b])
                if overlap > 0.0:
                    bin_vols[b] += vol * (overlap / bar_range)

        total_binned = sum(bin_vols)
        if total_binned <= 0.0:
            mid = float(window_df["close"].iloc[-1])
            return VolumeProfileResult(
                symbol=symbol.upper(),
                as_of_date=last_date,
                lookback_days=lb,
                poc=mid,
                vah=max_high,
                val=min_low,
                hvn_zones=[],
                lvn_zones=[],
                total_volume=0.0,
                bars_used=len(window_df),
            )

        poc_idx = max(range(self.num_bins), key=lambda i: bin_vols[i])
        poc = bin_mids[poc_idx]

        # 70% Value Area expansion around POC
        lo_idx = poc_idx
        hi_idx = poc_idx
        cum_vol = bin_vols[poc_idx]
        target_vol = total_binned * self.value_area_pct

        while cum_vol < target_vol and (lo_idx > 0 or hi_idx < self.num_bins - 1):
            left_vol = bin_vols[lo_idx - 1] if lo_idx > 0 else -1.0
            right_vol = bin_vols[hi_idx + 1] if hi_idx < self.num_bins - 1 else -1.0
            if right_vol >= left_vol:
                hi_idx += 1
                cum_vol += bin_vols[hi_idx]
            else:
                lo_idx -= 1
                cum_vol += bin_vols[lo_idx]

        val = bin_lows[lo_idx]
        vah = bin_highs[hi_idx]

        mean_vol = total_binned / self.num_bins
        variance = sum((v - mean_vol) ** 2 for v in bin_vols) / self.num_bins
        std_vol = math.sqrt(variance)

        hvn_threshold = mean_vol + 0.5 * std_vol if std_vol > 0.0 else mean_vol * 1.25
        lvn_threshold = mean_vol * 0.50

        hvn_zones = self._merge_zones(
            bin_lows, bin_highs, bin_vols, total_binned,
            predicate=lambda v: v >= hvn_threshold and v > 0.0,
        )
        lvn_zones = self._merge_zones(
            bin_lows, bin_highs, bin_vols, total_binned,
            predicate=lambda v: v <= lvn_threshold,
        )

        return VolumeProfileResult(
            symbol=symbol.upper(),
            as_of_date=last_date,
            lookback_days=lb,
            poc=round(poc, 4),
            vah=round(vah, 4),
            val=round(val, 4),
            hvn_zones=hvn_zones,
            lvn_zones=lvn_zones,
            total_volume=round(total_binned, 2),
            bars_used=len(window_df),
        )

    @staticmethod
    def _merge_zones(
        bin_lows: list[float],
        bin_highs: list[float],
        bin_vols: list[float],
        total_vol: float,
        predicate: Any,
    ) -> list[dict[str, float]]:
        """Merge adjacent bins matching `predicate` into contiguous price zones."""
        zones: list[dict[str, float]] = []
        cur_start: int | None = None
        cur_vol = 0.0

        for idx, vol in enumerate(bin_vols):
            if predicate(vol):
                if cur_start is None:
                    cur_start = idx
                    cur_vol = vol
                else:
                    cur_vol += vol
            else:
                if cur_start is not None:
                    zones.append(
                        {
                            "low": round(bin_lows[cur_start], 4),
                            "high": round(bin_highs[idx - 1], 4),
                            "volume": round(cur_vol, 2),
                            "pct_of_total": round((cur_vol / total_vol) * 100.0, 2) if total_vol > 0 else 0.0,
                        }
                    )
                    cur_start = None
                    cur_vol = 0.0

        if cur_start is not None:
            zones.append(
                {
                    "low": round(bin_lows[cur_start], 4),
                    "high": round(bin_highs[-1], 4),
                    "volume": round(cur_vol, 2),
                    "pct_of_total": round((cur_vol / total_vol) * 100.0, 2) if total_vol > 0 else 0.0,
                }
            )
        return zones
