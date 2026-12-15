"""Technical and fundamental market analyzer producing 0-100 composite signals."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from datetime import date, datetime
from typing import Any, Iterable, Literal, Sequence

import pandas as pd

from fund.db.repository import FundRepository

logger = logging.getLogger(__name__)

SignalLabel = Literal["BULLISH", "NEUTRAL", "BEARISH"]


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


def analyze_ticker(
    symbol: str,
    prices: Sequence[Any],
    fundamentals: Sequence[Any] = (),
    as_of_date: date | None = None,
) -> SignalResult | None:
    """Compute technical + fundamental indicators and composite 0-100 signal."""
    if not prices:
        return None

    rows: list[dict[str, Any]] = []
    for p in prices:
        dt = _parse_date(_get_field(p, "trade_date"))
        if as_of_date is not None and dt > as_of_date:
            continue
        close_val = _get_field(p, "close")
        if close_val is None:
            continue
        rows.append(
            {
                "trade_date": dt,
                "high": float(_get_field(p, "high") or close_val),
                "low": float(_get_field(p, "low") or close_val),
                "close": float(close_val),
                "volume": float(_get_field(p, "volume") or 0.0),
            }
        )

    if not rows:
        return None

    df = pd.DataFrame(rows).sort_values("trade_date").drop_duplicates("trade_date", keep="last")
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
