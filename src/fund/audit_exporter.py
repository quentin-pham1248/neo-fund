"""Privacy-preserving, hash-chained audit data exporter for Neo-Fund.

Exports unitized performance, percentage-only holdings, and normalized trade
impacts to JSON files suitable for a public static dashboard (GitHub Pages).
NO absolute VND capital, account balances, or share quantities are ever emitted.
"""

from __future__ import annotations

import hashlib
import json
import math
import random
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from fund.agents.nav_calculator import compute_portfolio_state, compute_trade_amounts
from fund.db.repository import FundRepository

BASE_NAV: float = 10000.0
GENESIS_HASH: str = "0" * 64

FORBIDDEN_PRIVACY_KEYS: frozenset[str] = frozenset(
    {
        "total_nav",
        "equity_value",
        "cash_balance",
        "market_value",
        "quantity",
        "total_cost",
        "avg_cost",
        "realized_pnl",
        "unrealized_pnl",
        "net_cash_flow",
        "margin_debt",
        "total_assets",
        "amount",
        "total_amount",
        "fee",
        "tax",
    }
)


def _canonical_json(payload: dict[str, Any]) -> str:
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def compute_row_hash(prev_hash: str, row: dict[str, Any]) -> str:
    """Compute SHA-256 hex digest for a daily performance row linked to prev_hash."""
    hashable = {k: v for k, v in row.items() if k != "hash"}
    hashable["prev_hash"] = prev_hash
    digest = hashlib.sha256(_canonical_json(hashable).encode("utf-8")).hexdigest()
    return digest


def build_hash_chain(series: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Attach prev_hash and SHA-256 hash to each row in chronological order."""
    chained: list[dict[str, Any]] = []
    prev_hash = GENESIS_HASH
    for raw_row in series:
        row = dict(raw_row)
        row.pop("hash", None)
        row["prev_hash"] = prev_hash
        row_hash = compute_row_hash(prev_hash, row)
        row["hash"] = row_hash
        chained.append(row)
        prev_hash = row_hash
    return chained


def verify_hash_chain(series: list[dict[str, Any]]) -> tuple[bool, str]:
    """Independently verify prev_hash linkage and SHA-256 digests for a series."""
    if not series:
        return False, "Performance series is empty."

    expected_prev = GENESIS_HASH
    for idx, row in enumerate(series):
        actual_prev = row.get("prev_hash")
        if actual_prev != expected_prev:
            return (
                False,
                f"Row {idx} ({row.get('date')}): prev_hash mismatch "
                f"(expected {expected_prev[:12]}..., got {str(actual_prev)[:12]}...).",
            )
        recomputed = compute_row_hash(expected_prev, row)
        actual_hash = row.get("hash")
        if actual_hash != recomputed:
            return (
                False,
                f"Row {idx} ({row.get('date')}): hash mismatch "
                f"(expected {recomputed[:12]}..., got {str(actual_hash)[:12]}...).",
            )
        expected_prev = actual_hash
    return True, f"Verified {len(series)} days; latest hash {expected_prev}."


def _compute_drawdown_pct(values: list[float]) -> list[float]:
    """Compute running peak-to-trough drawdown in percent (<= 0.0)."""
    peak = -math.inf
    drawdowns: list[float] = []
    for val in values:
        if val > peak:
            peak = val
        if peak > 0:
            drawdowns.append(round(((val - peak) / peak) * 100.0, 2))
        else:
            drawdowns.append(0.0)
    return drawdowns


def _write_json(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _parse_iso_date(value: Any) -> date:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    return date.fromisoformat(str(value)[:10])


def export_from_supabase(
    output_dir: Path,
    repo: FundRepository | None = None,
) -> dict[str, Any]:
    """Export anonymized, hash-chained audit JSONs from live Supabase tables."""
    repository = repo or FundRepository()

    daily_nav_rows = repository.get_daily_nav()
    if not daily_nav_rows:
        raise ValueError("portfolio_daily_nav is empty; cannot export live audit data.")

    sleeve_nav_rows = repository.get_sleeve_daily_nav()
    trades = repository.get_trades()
    cash_txs = repository.get_cash_transactions()
    tickers = repository.get_tickers()
    sector_map: dict[str, str] = {
        str(t["symbol"]).upper(): str(t.get("sector") or t.get("industry") or "Other")
        for t in tickers
    }

    # Index sleeve TWR by (nav_date, sleeve)
    sleeve_twr: dict[tuple[str, str], float] = {}
    for row in sleeve_nav_rows:
        d_str = str(row["nav_date"])[:10]
        slv = str(row.get("sleeve") or "").upper()
        sleeve_twr[(d_str, slv)] = float(row.get("twr_cumulative") or 0.0) * 100.0

    # Fallback benchmark closes from daily_prices when missing in portfolio_daily_nav
    start_dt = _parse_iso_date(daily_nav_rows[0]["nav_date"])
    end_dt = _parse_iso_date(daily_nav_rows[-1]["nav_date"])
    vni_price_map: dict[str, float] = {}
    etf_price_map: dict[str, float] = {}
    try:
        for pr in repository.get_prices("VNINDEX", start_date=start_dt - timedelta(days=10), end_date=end_dt):
            if pr.get("close") is not None:
                vni_price_map[str(pr["trade_date"])[:10]] = float(pr["close"])
    except Exception:
        pass
    try:
        for pr in repository.get_prices("FUEVFVND", start_date=start_dt - timedelta(days=10), end_date=end_dt):
            if pr.get("close") is not None:
                etf_price_map[str(pr["trade_date"])[:10]] = float(pr["close"])
    except Exception:
        pass

    def _lookup_close(price_map: dict[str, float], target_date: str) -> float | None:
        if target_date in price_map:
            return price_map[target_date]
        prior = [d for d in price_map if d <= target_date]
        return price_map[max(prior)] if prior else None

    # Build cumulative benchmark returns from daily_nav_rows
    vni_levels: list[float] = []
    etf_levels: list[float] = []
    nav_levels: list[float] = []
    raw_series: list[dict[str, Any]] = []

    vni_base: float | None = None
    etf_base: float | None = None
    for row in daily_nav_rows:
        d_str = str(row["nav_date"])[:10]
        twr_cum = float(row.get("twr_cumulative") or 0.0)
        nav_per_unit = round(BASE_NAV * (1.0 + twr_cum), 4)
        twr_pct = round(twr_cum * 100.0, 2)

        core_twr_pct = round(sleeve_twr.get((d_str, "CORE"), twr_pct), 2)
        sat_twr_pct = round(sleeve_twr.get((d_str, "SATELLITE"), twr_pct), 2)

        vni_close = (
            float(row["vnindex_close"])
            if row.get("vnindex_close") is not None
            else _lookup_close(vni_price_map, d_str)
        )
        if vni_close is not None and vni_base is None and vni_close > 0:
            vni_base = vni_close
        vni_pct = round(((vni_close / vni_base) - 1.0) * 100.0, 2) if (vni_close and vni_base) else 0.0

        etf_close = (
            float(row["fuevfvnd_close"])
            if row.get("fuevfvnd_close") is not None
            else _lookup_close(etf_price_map, d_str)
        )
        if etf_close is not None and etf_base is None and etf_close > 0:
            etf_base = etf_close
        etf_pct = round(((etf_close / etf_base) - 1.0) * 100.0, 2) if (etf_close and etf_base) else 0.0

        nav_levels.append(nav_per_unit)
        vni_levels.append(100.0 + vni_pct)
        etf_levels.append(100.0 + etf_pct)

        raw_series.append(
            {
                "date": d_str,
                "nav_per_unit": nav_per_unit,
                "twr_pct": twr_pct,
                "core_twr_pct": core_twr_pct,
                "satellite_twr_pct": sat_twr_pct,
                "vnindex_pct": vni_pct,
                "fuevfvnd_pct": etf_pct,
            }
        )

    nav_dd = _compute_drawdown_pct(nav_levels)
    vni_dd = _compute_drawdown_pct(vni_levels)
    etf_dd = _compute_drawdown_pct(etf_levels)

    for idx, item in enumerate(raw_series):
        item["drawdown_pct"] = nav_dd[idx]
        item["vnindex_drawdown_pct"] = vni_dd[idx]
        item["fuevfvnd_drawdown_pct"] = etf_dd[idx]

    chained_series = build_hash_chain(raw_series)
    latest_date_str = chained_series[-1]["date"]
    as_of_date = _parse_iso_date(latest_date_str)

    # Fetch latest prices & previous closes for held symbols
    held_symbols = sorted({str(t["symbol"]).upper() for t in trades})
    prices_by_symbol: dict[str, float] = {}
    day_change_by_symbol: dict[str, float] = {}
    for sym in held_symbols:
        px_rows = repository.get_prices(sym, end_date=as_of_date)
        if px_rows:
            last_close = float(px_rows[-1].get("close") or 0.0)
            prices_by_symbol[sym] = last_close
            if len(px_rows) >= 2:
                prev_close = float(px_rows[-2].get("close") or 0.0)
                if prev_close > 0:
                    day_change_by_symbol[sym] = round(((last_close - prev_close) / prev_close) * 100.0, 2)
                else:
                    day_change_by_symbol[sym] = 0.0
            else:
                day_change_by_symbol[sym] = 0.0

    # Compute exact holdings state as of latest NAV date
    snapshot = compute_portfolio_state(
        as_of_date=as_of_date,
        cash_transactions=cash_txs,
        trades=trades,
        prices_by_symbol=prices_by_symbol,
    )
    total_nav = snapshot.total_nav if snapshot.total_nav > 0 else 1.0

    holdings_items: list[dict[str, Any]] = []
    core_mv = 0.0
    sat_mv = 0.0
    for h in snapshot.holdings:
        weight_pct = round((h.market_value / total_nav) * 100.0, 2)
        if h.sleeve == "CORE":
            core_mv += h.market_value
        else:
            sat_mv += h.market_value
        holdings_items.append(
            {
                "symbol": h.symbol,
                "sleeve": h.sleeve,
                "sector": sector_map.get(h.symbol, "Other"),
                "weight_pct": weight_pct,
                "close_price": round(h.last_close, 2),
                "pnl_pct": round(h.unrealized_pnl_pct, 2),
                "day_change_pct": day_change_by_symbol.get(h.symbol, 0.0),
            }
        )

    cash_pct = round(max(0.0, 100.0 - sum(item["weight_pct"] for item in holdings_items)), 2)
    core_pct = round((core_mv / total_nav) * 100.0, 2)
    sat_pct = round((sat_mv / total_nav) * 100.0, 2)

    # Map NAV by date for normalizing trade impacts
    nav_by_date: dict[str, float] = {
        str(row["nav_date"])[:10]: float(row.get("total_nav") or 0.0)
        for row in daily_nav_rows
    }
    fallback_nav = total_nav

    trade_items: list[dict[str, Any]] = []
    for tr in sorted(trades, key=lambda r: (str(r["trade_date"]), r.get("id", 0)), reverse=True):
        t_date = str(tr["trade_date"])[:10]
        sym = str(tr["symbol"]).upper()
        side = str(tr["side"]).upper()
        sleeve = str(tr.get("sleeve") or "SATELLITE").upper()
        qty = float(tr["quantity"])
        price = float(tr["price"])
        fee_val = float(tr["fee"]) if tr.get("fee") is not None else None
        tax_val = float(tr["tax"]) if tr.get("tax") is not None else None
        fee, tax, total_amt = compute_trade_amounts(
            side=side,  # type: ignore[arg-type]
            quantity=qty,
            price=price,
            fee=fee_val,
            tax=tax_val,
        )
        ref_nav = nav_by_date.get(t_date) or fallback_nav
        nav_impact_pct = round((total_amt / ref_nav) * 100.0, 2) if ref_nav > 0 else 0.0
        gross = qty * price
        fee_tax_pct = round(((fee + tax) / gross) * 100.0, 4) if gross > 0 else 0.0
        trade_items.append(
            {
                "date": t_date,
                "symbol": sym,
                "action": side,
                "sleeve": sleeve,
                "price": round(price, 2),
                "nav_impact_pct": nav_impact_pct,
                "fee_tax_pct": fee_tax_pct,
            }
        )

    generated_at = datetime.now(timezone.utc).isoformat()
    performance_payload: dict[str, Any] = {
        "metadata": {
            "generated_at": generated_at,
            "base_nav": BASE_NAV,
            "verified_days": len(chained_series),
            "latest_hash": chained_series[-1]["hash"],
            "source": "supabase",
        },
        "series": chained_series,
    }
    holdings_payload: dict[str, Any] = {
        "as_of": latest_date_str,
        "cash_pct": cash_pct,
        "sleeves": {
            "core_pct": core_pct,
            "satellite_pct": sat_pct,
        },
        "items": holdings_items,
    }
    trades_payload: dict[str, Any] = {
        "items": trade_items,
    }

    _write_json(output_dir / "performance.json", performance_payload)
    _write_json(output_dir / "holdings.json", holdings_payload)
    _write_json(output_dir / "trades.json", trades_payload)

    return {
        "mode": "supabase",
        "days": len(chained_series),
        "holdings": len(holdings_items),
        "trades": len(trade_items),
        "latest_hash": chained_series[-1]["hash"],
    }


def export_mock(output_dir: Path, days: int = 90) -> dict[str, Any]:
    """Generate deterministic mock audit JSONs matching the public dashboard schema."""
    rng = random.Random(42)
    end_dt = date.today()
    trading_days: list[date] = []
    cur = end_dt
    while len(trading_days) < days:
        if cur.weekday() < 5:
            trading_days.append(cur)
        cur -= timedelta(days=1)
    trading_days.reverse()

    core_idx = 1.0
    sat_idx = 1.0
    vni_idx = 1.0
    etf_idx = 1.0

    raw_series: list[dict[str, Any]] = []
    nav_levels: list[float] = []
    vni_levels: list[float] = []
    etf_levels: list[float] = []

    for i, d in enumerate(trading_days):
        if i == 0:
            core_r = sat_r = vni_r = etf_r = 0.0
        else:
            vni_r = rng.gauss(0.0005, 0.009)
            etf_r = vni_r * 1.05 + rng.gauss(0.0002, 0.004)
            core_r = vni_r * 1.08 + rng.gauss(0.0004, 0.0035)
            sat_r = vni_r * 1.15 + rng.gauss(0.0007, 0.0065)

        core_idx *= 1.0 + core_r
        sat_idx *= 1.0 + sat_r
        vni_idx *= 1.0 + vni_r
        etf_idx *= 1.0 + etf_r

        total_idx = 0.40 * core_idx + 0.60 * sat_idx
        nav_per_unit = round(BASE_NAV * total_idx, 4)

        nav_levels.append(nav_per_unit)
        vni_levels.append(vni_idx)
        etf_levels.append(etf_idx)

        raw_series.append(
            {
                "date": d.isoformat(),
                "nav_per_unit": nav_per_unit,
                "twr_pct": round((total_idx - 1.0) * 100.0, 2),
                "core_twr_pct": round((core_idx - 1.0) * 100.0, 2),
                "satellite_twr_pct": round((sat_idx - 1.0) * 100.0, 2),
                "vnindex_pct": round((vni_idx - 1.0) * 100.0, 2),
                "fuevfvnd_pct": round((etf_idx - 1.0) * 100.0, 2),
            }
        )

    nav_dd = _compute_drawdown_pct(nav_levels)
    vni_dd = _compute_drawdown_pct(vni_levels)
    etf_dd = _compute_drawdown_pct(etf_levels)

    for idx, item in enumerate(raw_series):
        item["drawdown_pct"] = nav_dd[idx]
        item["vnindex_drawdown_pct"] = vni_dd[idx]
        item["fuevfvnd_drawdown_pct"] = etf_dd[idx]

    chained_series = build_hash_chain(raw_series)
    latest_date_str = chained_series[-1]["date"]

    holdings_items: list[dict[str, Any]] = [
        {"symbol": "FPT", "sleeve": "CORE", "sector": "Technology", "weight_pct": 12.50, "close_price": 134500.0, "pnl_pct": 18.42, "day_change_pct": 1.13},
        {"symbol": "MBB", "sleeve": "CORE", "sector": "Banking", "weight_pct": 9.80, "close_price": 24800.0, "pnl_pct": 11.20, "day_change_pct": 0.40},
        {"symbol": "VCB", "sleeve": "CORE", "sector": "Banking", "weight_pct": 9.50, "close_price": 92500.0, "pnl_pct": 6.85, "day_change_pct": -0.22},
        {"symbol": "HPG", "sleeve": "CORE", "sector": "Materials", "weight_pct": 8.20, "close_price": 28400.0, "pnl_pct": 9.15, "day_change_pct": 0.71},
        {"symbol": "TCB", "sleeve": "SATELLITE", "sector": "Banking", "weight_pct": 9.40, "close_price": 23900.0, "pnl_pct": 14.30, "day_change_pct": 0.84},
        {"symbol": "MWG", "sleeve": "SATELLITE", "sector": "Retail", "weight_pct": 8.80, "close_price": 61200.0, "pnl_pct": 16.75, "day_change_pct": 1.49},
        {"symbol": "REE", "sleeve": "SATELLITE", "sector": "Utilities", "weight_pct": 8.10, "close_price": 68900.0, "pnl_pct": 7.60, "day_change_pct": -0.43},
        {"symbol": "GMD", "sleeve": "SATELLITE", "sector": "Logistics", "weight_pct": 7.90, "close_price": 76500.0, "pnl_pct": 12.10, "day_change_pct": 0.92},
        {"symbol": "SSI", "sleeve": "SATELLITE", "sector": "Financials", "weight_pct": 7.20, "close_price": 32100.0, "pnl_pct": 4.55, "day_change_pct": -0.62},
        {"symbol": "VNM", "sleeve": "SATELLITE", "sector": "Consumer", "weight_pct": 6.40, "close_price": 69800.0, "pnl_pct": -2.15, "day_change_pct": 0.14},
    ]
    total_weight = sum(i["weight_pct"] for i in holdings_items)
    cash_pct = round(100.0 - total_weight, 2)
    core_pct = round(sum(i["weight_pct"] for i in holdings_items if i["sleeve"] == "CORE"), 2)
    sat_pct = round(sum(i["weight_pct"] for i in holdings_items if i["sleeve"] == "SATELLITE"), 2)

    trade_items: list[dict[str, Any]] = [
        {"date": trading_days[-2].isoformat(), "symbol": "MWG", "action": "BUY", "sleeve": "SATELLITE", "price": 60300.0, "nav_impact_pct": 2.40, "fee_tax_pct": 0.15},
        {"date": trading_days[-6].isoformat(), "symbol": "SSI", "action": "SELL", "sleeve": "SATELLITE", "price": 32600.0, "nav_impact_pct": 1.85, "fee_tax_pct": 0.25},
        {"date": trading_days[-11].isoformat(), "symbol": "FPT", "action": "BUY", "sleeve": "CORE", "price": 129800.0, "nav_impact_pct": 3.10, "fee_tax_pct": 0.15},
        {"date": trading_days[-18].isoformat(), "symbol": "TCB", "action": "BUY", "sleeve": "SATELLITE", "price": 22700.0, "nav_impact_pct": 2.95, "fee_tax_pct": 0.15},
        {"date": trading_days[-25].isoformat(), "symbol": "HPG", "action": "BUY", "sleeve": "CORE", "price": 27100.0, "nav_impact_pct": 4.20, "fee_tax_pct": 0.15},
        {"date": trading_days[-34].isoformat(), "symbol": "GMD", "action": "BUY", "sleeve": "SATELLITE", "price": 71800.0, "nav_impact_pct": 3.50, "fee_tax_pct": 0.15},
    ]

    generated_at = datetime.now(timezone.utc).isoformat()
    performance_payload: dict[str, Any] = {
        "metadata": {
            "generated_at": generated_at,
            "base_nav": BASE_NAV,
            "verified_days": len(chained_series),
            "latest_hash": chained_series[-1]["hash"],
            "source": "mock",
        },
        "series": chained_series,
    }
    holdings_payload: dict[str, Any] = {
        "as_of": latest_date_str,
        "cash_pct": cash_pct,
        "sleeves": {
            "core_pct": core_pct,
            "satellite_pct": sat_pct,
        },
        "items": holdings_items,
    }
    trades_payload: dict[str, Any] = {
        "items": trade_items,
    }

    _write_json(output_dir / "performance.json", performance_payload)
    _write_json(output_dir / "holdings.json", holdings_payload)
    _write_json(output_dir / "trades.json", trades_payload)

    return {
        "mode": "mock",
        "days": len(chained_series),
        "holdings": len(holdings_items),
        "trades": len(trade_items),
        "latest_hash": chained_series[-1]["hash"],
    }
