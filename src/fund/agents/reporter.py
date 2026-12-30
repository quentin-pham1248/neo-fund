"""Markdown daily and weekly report generator for vn-solo-fund."""

from __future__ import annotations

from datetime import date, timedelta
from pathlib import Path
from typing import Any, Mapping, Sequence

from fund.agents.analyzer import MarketRegimeResult, SignalResult, VolumeProfileResult
from fund.agents.nav_calculator import (
    BenchmarkComparison,
    DailyNavSnapshot,
    HoldingPosition,
    PortfolioAllocationCompliance,
)
from fund.config import Settings, get_settings
from fund.db.repository import FundRepository


def _fmt_vnd(value: float | None) -> str:
    if value is None:
        return "-"
    return f"{value:,.0f}"


def _fmt_pct(value: float | None, is_fraction: bool = True) -> str:
    if value is None:
        return "-"
    pct = value * 100.0 if is_fraction else value
    return f"{pct:+.2f}%"


def _fmt_num(value: float | None, digits: int = 2) -> str:
    if value is None:
        return "-"
    return f"{value:.{digits}f}"


def _get_field(obj: Any, *names: str, default: Any = None) -> Any:
    if obj is None:
        return default
    for name in names:
        if isinstance(obj, dict):
            if name in obj and obj[name] is not None:
                return obj[name]
        else:
            val = getattr(obj, name, None)
            if val is not None:
                return val
    return default


def _build_core_target_map(core_targets: Sequence[dict[str, Any]] | None) -> dict[str, float]:
    target_map: dict[str, float] = {}
    if not core_targets:
        return target_map
    for row in core_targets:
        sym = str(_get_field(row, "symbol", default="")).strip().upper()
        if not sym:
            continue
        raw_w = _get_field(row, "target_weight", "weight_pct", "weight", default=None)
        if raw_w is None:
            continue
        w = float(raw_w)
        # Convert fraction (e.g. 0.10) to percentage (10.0)
        target_map[sym] = w * 100.0 if w <= 1.0 else w
    return target_map


def _render_attribution_section(
    attribution: Any | None,
    sleeve_snapshots: dict[str, Any] | None,
    nav_snapshot: DailyNavSnapshot | None = None,
) -> list[str]:
    if attribution is None and not sleeve_snapshots:
        return []

    core_snap = (sleeve_snapshots or {}).get("CORE") if sleeve_snapshots else None
    sat_snap = (sleeve_snapshots or {}).get("SATELLITE") if sleeve_snapshots else None

    total_twr = _get_field(attribution, "total_twr", "fund_twr")
    if total_twr is None and nav_snapshot is not None:
        total_twr = nav_snapshot.twr_cumulative

    core_twr = _get_field(attribution, "core_twr")
    if core_twr is None and core_snap is not None:
        core_twr = _get_field(core_snap, "twr_cumulative")

    sat_twr = _get_field(attribution, "sat_twr", "satellite_twr")
    if sat_twr is None and sat_snap is not None:
        sat_twr = _get_field(sat_snap, "twr_cumulative")

    vnindex_ret = _get_field(
        attribution, "vnindex_return", "vnindex_cum", "benchmark_vnindex_return"
    )
    fuevfvnd_ret = _get_field(
        attribution, "fuevfvnd_return", "fuevfvnd_cum", "benchmark_fuevfvnd_return"
    )

    core_vs_vnindex = _get_field(attribution, "core_vs_vnindex")
    if core_vs_vnindex is None and core_twr is not None and vnindex_ret is not None:
        core_vs_vnindex = float(core_twr) - float(vnindex_ret)

    core_vs_fuevfvnd = _get_field(attribution, "core_vs_fuevfvnd")
    if core_vs_fuevfvnd is None and core_twr is not None and fuevfvnd_ret is not None:
        core_vs_fuevfvnd = float(core_twr) - float(fuevfvnd_ret)

    sat_value_add = _get_field(attribution, "satellite_value_add_twr", "satellite_value_add")
    if sat_value_add is None and total_twr is not None and core_twr is not None:
        sat_value_add = float(total_twr) - float(core_twr)

    lines = [
        "| Chỉ tiêu phân lớp | Giá trị |",
        "|---|---:|",
        f"| Total Fund TWR | {_fmt_pct(total_twr)} |",
        f"| Core TWR | {_fmt_pct(core_twr)} |",
        f"| Satellite TWR | {_fmt_pct(sat_twr)} |",
        f"| VNINDEX | {_fmt_pct(vnindex_ret)} |",
        f"| FUEVFVND (shadow benchmark) | {_fmt_pct(fuevfvnd_ret)} |",
        f"| Core vs VNINDEX | {_fmt_pct(core_vs_vnindex)} |",
        f"| Core vs FUEVFVND | {_fmt_pct(core_vs_fuevfvnd)} |",
        f"| Satellite Value-Add (`total_twr - core_twr`) | {_fmt_pct(sat_value_add)} |",
        "",
    ]

    if sleeve_snapshots:
        lines.extend(
            [
                "| Sleeve | NAV (VND) | Tỷ trọng quỹ | Lợi suất ngày | TWR tích lũy |",
                "|---|---:|---:|---:|---:|",
            ]
        )
        for sleeve_name in ("CORE", "SATELLITE"):
            snap = sleeve_snapshots.get(sleeve_name)
            if snap is None:
                continue
            s_nav = _get_field(snap, "total_nav")
            s_weight = _get_field(snap, "weight_in_fund_pct")
            s_daily = _get_field(snap, "daily_return")
            s_twr = _get_field(snap, "twr_cumulative")
            weight_str = f"{float(s_weight):.2f}%" if s_weight is not None else "-"
            lines.append(
                f"| {sleeve_name} | {_fmt_vnd(s_nav)} | {weight_str} | "
                f"{_fmt_pct(s_daily)} | {_fmt_pct(s_twr)} |"
            )
        lines.append("")

    return lines


def _render_holdings_table(
    holdings: Sequence[HoldingPosition],
    core_targets: Sequence[dict[str, Any]] | None = None,
) -> list[str]:
    if not holdings:
        return ["_Không có vị thế cổ phiếu đang nắm giữ._", ""]

    has_sleeve = any(
        str(getattr(h, "sleeve", "") or "").strip().upper() in {"CORE", "SATELLITE"}
        for h in holdings
    )
    if not has_sleeve:
        lines = [
            "| Mã | SL | Giá vốn TB | Giá hiện tại | Giá trị TT (VND) | Lãi/Lỗ chưa thực hiện | Tỷ trọng |",
            "|---|---:|---:|---:|---:|---:|---:|",
        ]
        for h in holdings:
            lines.append(
                f"| {h.symbol} | {h.quantity:,.0f} | {_fmt_vnd(h.avg_cost)} | "
                f"{_fmt_vnd(h.last_close)} | {_fmt_vnd(h.market_value)} | "
                f"{_fmt_vnd(h.unrealized_pnl)} ({h.unrealized_pnl_pct:+.2f}%) | {h.weight_pct:.2f}% |"
            )
        lines.append("")
        return lines

    core_holdings = [
        h for h in holdings if str(getattr(h, "sleeve", "") or "").strip().upper() == "CORE"
    ]
    sat_holdings = [
        h for h in holdings if str(getattr(h, "sleeve", "") or "").strip().upper() != "CORE"
    ]
    core_symbols = {h.symbol.strip().upper() for h in core_holdings if h.symbol}
    target_map = _build_core_target_map(core_targets)

    lines: list[str] = ["### (a) Danh mục CORE (so sánh lệch vs mục tiêu 10%/mã)", ""]
    if not core_holdings:
        lines.extend(["_Không có vị thế CORE đang nắm giữ._", ""])
    else:
        core_equity_total = sum(h.market_value for h in core_holdings)
        lines.extend(
            [
                "| Mã | SL | Giá vốn TB | Giá hiện tại | Giá trị TT (VND) | Lãi/Lỗ chưa thực hiện | % CORE | Mục tiêu | Lệch | % Quỹ |",
                "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
            ]
        )
        for h in core_holdings:
            sym = h.symbol.strip().upper()
            core_w = (h.market_value / core_equity_total * 100.0) if core_equity_total > 0 else 0.0
            target_w = target_map.get(sym, 10.0)
            drift_w = core_w - target_w
            lines.append(
                f"| {h.symbol} | {h.quantity:,.0f} | {_fmt_vnd(h.avg_cost)} | "
                f"{_fmt_vnd(h.last_close)} | {_fmt_vnd(h.market_value)} | "
                f"{_fmt_vnd(h.unrealized_pnl)} ({h.unrealized_pnl_pct:+.2f}%) | "
                f"{core_w:.2f}% | {target_w:.2f}% | {drift_w:+.2f}% | {h.weight_pct:.2f}% |"
            )
        lines.append("")

    lines.extend(["### (b) Danh mục SATELLITE", ""])
    if not sat_holdings:
        lines.extend(["_Không có vị thế SATELLITE đang nắm giữ._", ""])
    else:
        lines.extend(
            [
                "| Mã | SL | Giá vốn TB | Giá hiện tại | Giá trị TT (VND) | Lãi/Lỗ chưa thực hiện | Tỷ trọng quỹ | Trùng CORE |",
                "|---|---:|---:|---:|---:|---:|---:|---|",
            ]
        )
        for h in sat_holdings:
            sym = h.symbol.strip().upper()
            overlap_str = "Trùng CORE" if sym in core_symbols else "-"
            lines.append(
                f"| {h.symbol} | {h.quantity:,.0f} | {_fmt_vnd(h.avg_cost)} | "
                f"{_fmt_vnd(h.last_close)} | {_fmt_vnd(h.market_value)} | "
                f"{_fmt_vnd(h.unrealized_pnl)} ({h.unrealized_pnl_pct:+.2f}%) | "
                f"{h.weight_pct:.2f}% | {overlap_str} |"
            )
        lines.append("")

    # (c) Combined exposure per symbol
    combined: dict[str, dict[str, Any]] = {}
    for h in holdings:
        sym = h.symbol.strip().upper()
        sleeve = str(getattr(h, "sleeve", "") or "").strip().upper()
        entry = combined.setdefault(
            sym,
            {
                "symbol": h.symbol,
                "core_qty": 0.0,
                "sat_qty": 0.0,
                "total_qty": 0.0,
                "total_mv": 0.0,
                "total_pnl": 0.0,
                "total_weight_pct": 0.0,
                "sleeves": set(),
            },
        )
        if sleeve == "CORE":
            entry["core_qty"] += h.quantity
        else:
            entry["sat_qty"] += h.quantity
        entry["total_qty"] += h.quantity
        entry["total_mv"] += h.market_value
        entry["total_pnl"] += h.unrealized_pnl
        entry["total_weight_pct"] += h.weight_pct
        entry["sleeves"].add(sleeve or "SATELLITE")

    lines.extend(["### (c) Tổng hợp phơi nhiễm gộp theo mã", ""])
    lines.extend(
        [
            "| Mã | SL CORE | SL SAT | Tổng SL | Tổng GT TT (VND) | Tổng Lãi/Lỗ chưa TH | Tổng % Quỹ | Trùng 2 sleeve |",
            "|---|---:|---:|---:|---:|---:|---:|---|",
        ]
    )
    for entry in sorted(combined.values(), key=lambda x: x["total_weight_pct"], reverse=True):
        is_overlap = "Có" if len(entry["sleeves"]) > 1 else "-"
        lines.append(
            f"| {entry['symbol']} | {entry['core_qty']:,.0f} | {entry['sat_qty']:,.0f} | "
            f"{entry['total_qty']:,.0f} | {_fmt_vnd(entry['total_mv'])} | "
            f"{_fmt_vnd(entry['total_pnl'])} | {entry['total_weight_pct']:.2f}% | {is_overlap} |"
        )
    lines.append("")
    return lines


def _render_signals_table(signals: Sequence[dict[str, Any] | SignalResult], limit: int = 15) -> list[str]:
    if not signals:
        return ["_Chưa có tín hiệu phân tích._", ""]
    lines = [
        "| Mã | Tín hiệu | Điểm | RSI-14 | P/E | P/B | ROE | Nhận định |",
        "|---|---|---:|---:|---:|---:|---:|---|",
    ]
    for item in list(signals)[:limit]:
        if isinstance(item, SignalResult):
            sym = item.symbol
            sig = item.signal
            score = item.score
            rsi = item.rsi14
            pe = item.pe
            pb = item.pb
            roe = item.roe
            rationale = item.rationale
        else:
            sym = str(item.get("symbol", ""))
            sig = str(item.get("signal", ""))
            score = float(item.get("score", 0.0))
            rsi = item.get("rsi14")
            pe = item.get("pe")
            pb = item.get("pb")
            roe = item.get("roe")
            rationale = str(item.get("rationale") or "")

        roe_str = f"{float(roe) * 100:.1f}%" if roe is not None else "-"
        lines.append(
            f"| {sym} | {sig} | {score:.1f} | {_fmt_num(rsi, 1)} | "
            f"{_fmt_num(pe, 1)} | {_fmt_num(pb, 2)} | {roe_str} | {rationale} |"
        )
    lines.append("")
    return lines


def _render_market_regime_section(
    market_regime: MarketRegimeResult | dict[str, Any] | None,
) -> list[str]:
    if market_regime is None:
        return ["_Chưa có dữ liệu Market Regime._", ""]

    if isinstance(market_regime, MarketRegimeResult):
        week_id = market_regime.week_id
        as_of = market_regime.as_of_date.isoformat()
        regime = market_regime.regime
        vnindex = market_regime.vnindex_close
        vn30 = market_regime.vn30_close
        dist_days = market_regime.distribution_days
        breadth = market_regime.breadth_pct_above_ma50
        vsa = market_regime.vsa_signals or {}
        max_margin = market_regime.max_margin_allowed
        notes = market_regime.notes
        ma20 = market_regime.ma20
        ma50 = market_regime.ma50
        ma200 = market_regime.ma200
    else:
        week_id = str(market_regime.get("week_id", "-"))
        as_of = str(market_regime.get("as_of_date", "-"))
        regime = str(market_regime.get("regime", "-"))
        vnindex = market_regime.get("vnindex_close")
        vn30 = market_regime.get("vn30_close")
        dist_days = market_regime.get("distribution_days", 0)
        breadth = market_regime.get("breadth_pct_above_ma50")
        vsa = market_regime.get("vsa_signals") or {}
        max_margin = float(market_regime.get("max_margin_allowed") or 0.0)
        notes = str(market_regime.get("notes") or "")
        ma20 = market_regime.get("ma20")
        ma50 = market_regime.get("ma50")
        ma200 = market_regime.get("ma200")

    bullish_vsa = ", ".join(vsa.get("bullish") or []) or "Không"
    bearish_vsa = ", ".join(vsa.get("bearish") or []) or "Không"
    breadth_str = f"{float(breadth):.1f}%" if breadth is not None else "-"

    lines = [
        "| Chỉ tiêu | Giá trị |",
        "|---|---:|",
        f"| Tuần / Ngày | {week_id} ({as_of}) |",
        f"| Trạng thái (Regime) | **{regime}** |",
        f"| Margin tối đa cho phép | {max_margin * 100:.0f}% |",
        f"| VN-Index | {_fmt_num(vnindex, 2)} |",
        f"| VN30 | {_fmt_num(vn30, 2)} |",
        f"| Distribution Days (25 phiên) | {dist_days} |",
        f"| Breadth (% > MA50) | {breadth_str} |",
        f"| VSA/Wyckoff Tích cực | {bullish_vsa} |",
        f"| VSA/Wyckoff Thận trọng | {bearish_vsa} |",
    ]
    if ma20 is not None or ma50 is not None or ma200 is not None:
        lines.append(
            f"| VN-Index MA20 / MA50 / MA200 | {_fmt_num(ma20, 2)} / {_fmt_num(ma50, 2)} / {_fmt_num(ma200, 2)} |"
        )
    if notes:
        lines.append(f"| Nhận định | {notes} |")
    lines.append("")
    return lines


def _render_compliance_section(
    compliance: PortfolioAllocationCompliance | None,
) -> list[str]:
    if compliance is None:
        return ["_Chưa có dữ liệu kiểm tra tuân thủ danh mục._", ""]

    overall = "ĐẠT" if compliance.is_compliant else "VI PHẠM"
    rebalance = "CẦN TÁI CÂN BẰNG" if compliance.rebalance_needed else "Ổn định"
    bank_target = (
        "0%"
        if compliance.bank_target_max_pct == 0.0
        else f"{compliance.bank_target_min_pct:.0f}%–{compliance.bank_target_max_pct:.0f}%"
    )
    sat_label = compliance.max_single_satellite_symbol or "-"

    lines = [
        f"**Trạng thái:** {overall} | **Tái cân bằng:** {rebalance} | **Regime:** {compliance.market_regime}",
        "",
        "| Nhóm tài sản | Tỷ trọng thực tế | Mục tiêu / Giới hạn | Chênh lệch | Tuân thủ |",
        "|---|---:|---:|---:|---|",
        (
            f"| Core ({compliance.core_symbol}) | {compliance.core_pct:.2f}% | "
            f"{compliance.core_target_pct:.0f}% | {compliance.core_deviation_pct:+.2f}% | "
            f"{'Đạt' if compliance.core_compliant else 'Lệch'} |"
        ),
        (
            f"| Banking Watchlist | {compliance.bank_pct:.2f}% | "
            f"{bank_target} | {compliance.bank_deviation_pct:+.2f}% | "
            f"{'Đạt' if compliance.bank_compliant else 'Vi phạm'} |"
        ),
        (
            f"| Satellite lớn nhất ({sat_label}) | {compliance.max_single_satellite_pct:.2f}% | "
            f"<= {compliance.single_satellite_limit_pct:.0f}% | - | "
            f"{'Đạt' if compliance.single_satellite_compliant else 'Vượt trần'} |"
        ),
        (
            f"| Margin | {compliance.margin_pct:.2f}% | "
            f"<= {compliance.max_margin_allowed_pct:.0f}% | - | "
            f"{'Đạt' if compliance.margin_compliant else 'Vượt trần'} |"
        ),
        f"| Tiền mặt / Satellite khác | {compliance.cash_pct:.2f}% / {compliance.other_satellite_pct:.2f}% | - | - | - |",
    ]
    sat_sleeve_pct = _get_field(compliance, "sat_sleeve_pct", "satellite_sleeve_pct")
    if sat_sleeve_pct is not None:
        sat_target = _get_field(compliance, "sat_target_pct", "satellite_target_pct", default=60.0)
        sat_dev = float(sat_sleeve_pct) - float(sat_target)
        lines.append(
            f"| Satellite sleeve (40:60) | {float(sat_sleeve_pct):.2f}% | {float(sat_target):.0f}% | {sat_dev:+.2f}% | - |"
        )
    total_bank_pct = _get_field(compliance, "total_bank_pct")
    if total_bank_pct is not None:
        lines.append(
            f"| Tổng Bank (CORE + SAT, tham khảo) | {float(total_bank_pct):.2f}% | - | - | Tham khảo |"
        )
    lines.append("")
    if compliance.violations:
        lines.append("**Cảnh báo vi phạm:**")
        for v in compliance.violations:
            lines.append(f"- {v}")
        lines.append("")
    return lines


def _parse_event_date(value: Any) -> date | None:
    if value is None:
        return None
    if isinstance(value, date):
        return value
    text = str(value).strip()
    if not text:
        return None
    try:
        return date.fromisoformat(text[:10])
    except ValueError:
        return None


def _render_corporate_events_section(
    corporate_events: Sequence[dict[str, Any]],
    report_date: date,
    holdings: Sequence[HoldingPosition],
    watchlist_symbols: set[str],
) -> list[str]:
    holding_symbols = {h.symbol.strip().upper() for h in holdings if h.symbol}
    target_symbols = holding_symbols | watchlist_symbols
    window_start = report_date - timedelta(days=14)
    window_end = report_date + timedelta(days=14)

    filtered: list[tuple[date, str, dict[str, Any]]] = []
    for ev in corporate_events:
        sym = str(ev.get("symbol") or "").strip().upper()
        if not sym:
            continue
        if target_symbols and sym not in target_symbols:
            continue
        status = str(ev.get("status") or "PENDING").strip().upper()
        if status == "IGNORED":
            continue
        ex_dt = _parse_event_date(ev.get("ex_date"))
        if ex_dt is None or not (window_start <= ex_dt <= window_end):
            continue
        filtered.append((ex_dt, sym, ev))

    if not filtered:
        return ["_Không có sự kiện doanh nghiệp nào trong +/-14 ngày tới._", ""]

    filtered.sort(key=lambda item: (item[0], item[1]))
    lines = [
        "| Mã | Loại | Ngày GDKHQ | Ngày thực hiện | Cổ tức tiền (VND/CP) | Tỷ lệ CP | Giá PH | Nhóm | Trạng thái | Mô tả |",
        "|---|---|---|---|---:|---:|---:|---|---|---|",
    ]
    for ex_dt, sym, ev in filtered:
        event_code = str(ev.get("event_code") or "-")
        exec_dt = _parse_event_date(ev.get("execution_date"))
        exec_str = exec_dt.isoformat() if exec_dt is not None else "-"
        cash_div = float(ev.get("cash_dividend_per_share") or 0.0)
        stock_ratio = float(ev.get("stock_ratio") or 0.0)
        issue_price = ev.get("issue_price")

        cash_str = _fmt_vnd(cash_div) if cash_div > 0 else "-"
        ratio_str = f"{stock_ratio * 100:.2f}%" if stock_ratio > 0 else "-"
        issue_str = (
            _fmt_vnd(float(issue_price))
            if issue_price is not None and float(issue_price) > 0
            else "-"
        )

        in_hold = sym in holding_symbols
        in_wl = sym in watchlist_symbols
        if in_hold and in_wl:
            group_str = "Nắm giữ + Watchlist"
        elif in_hold:
            group_str = "Nắm giữ"
        elif in_wl:
            group_str = "Watchlist"
        else:
            group_str = "-"

        status = str(ev.get("status") or "PENDING").strip().upper()
        event_name = str(ev.get("event_name") or "-").replace("|", "/")

        lines.append(
            f"| {sym} | {event_code} | {ex_dt.isoformat()} | {exec_str} | "
            f"{cash_str} | {ratio_str} | {issue_str} | {group_str} | {status} | {event_name} |"
        )
    lines.append("")
    return lines


def _render_volume_profiles_table(
    profiles: Sequence[VolumeProfileResult | dict[str, Any]],
    latest_prices: Mapping[str, float] | None = None,
) -> list[str]:
    if not profiles:
        return []
    price_map = {str(k).upper(): float(v) for k, v in (latest_prices or {}).items() if v is not None}
    lines = [
        "| Mã | Lookback (ngày) | VAL | POC | VAH | Giá mới nhất |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for p in profiles:
        if isinstance(p, VolumeProfileResult):
            sym = p.symbol
            lb = p.lookback_days
            val = p.val
            poc = p.poc
            vah = p.vah
        else:
            sym = str(p.get("symbol", ""))
            lb = int(p.get("lookback_days", 0))
            val = p.get("val")
            poc = p.get("poc")
            vah = p.get("vah")
        last_px = price_map.get(sym.upper())
        lines.append(
            f"| {sym} | {lb} | {_fmt_vnd(val)} | {_fmt_vnd(poc)} | {_fmt_vnd(vah)} | {_fmt_vnd(last_px)} |"
        )
    lines.append("")
    return lines


def _render_stock_profiles_table(
    stock_profiles: Sequence[Any],
    previous_profiles: Mapping[str, Any] | None = None,
) -> list[str]:
    if not stock_profiles:
        return ["_Chưa có dữ liệu Pure P&V Stock Profile cho watchlist._", ""]

    prev_map = {str(k).upper(): v for k, v in (previous_profiles or {}).items()}
    rows_rendered: list[tuple[str, str, str, str, bool, str]] = []
    shifted: list[str] = []

    for p in stock_profiles:
        sym = str(_get_field(p, "symbol", default="")).upper()
        pg = str(_get_field(p, "peer_group") or "-")
        cluster = str(_get_field(p, "behavioral_cluster") or "-")
        meta = _get_field(p, "metadata") or {}
        if not isinstance(meta, dict):
            meta = {}
        vol_tag = str(_get_field(p, "volatility_tag") or meta.get("volatility_tag") or "-")
        metric_shift = bool(_get_field(p, "regime_shift_alert", default=False))

        changes: list[str] = []
        class_changed = False
        prev = prev_map.get(sym)
        if prev is not None:
            prev_cluster = _get_field(prev, "behavioral_cluster")
            prev_meta = _get_field(prev, "metadata") or {}
            if not isinstance(prev_meta, dict):
                prev_meta = {}
            prev_vol_tag = _get_field(prev, "volatility_tag") or prev_meta.get("volatility_tag")
            if prev_cluster and prev_cluster != cluster:
                changes.append(f"Cluster: {prev_cluster} → {cluster}")
                class_changed = True
            if prev_vol_tag and prev_vol_tag != vol_tag:
                changes.append(f"Vol Tag: {prev_vol_tag} → {vol_tag}")
                class_changed = True

        shift_alert = metric_shift or class_changed
        triggers = meta.get("shift_triggers") or []
        if metric_shift and triggers:
            trig_text = ", ".join(str(t) for t in triggers)
            changes.append(f"Trigger: {trig_text}" if class_changed else trig_text)

        if shift_alert and sym:
            shifted.append(sym)
        detail_str = "; ".join(changes) if changes else "-"
        rows_rendered.append((sym, pg, cluster, vol_tag, shift_alert, detail_str))

    lines: list[str] = []
    if shifted:
        lines.append(
            f"> **Cảnh báo đổi tính cách (`Shift = YES`):** {', '.join(shifted)}"
        )
        lines.append("")
    else:
        lines.append("> Không có mã nào trong watchlist kích hoạt cảnh báo `Shift Alert`.")
        lines.append("")

    lines.extend(
        [
            "| Mã | Nhóm ngành | Cluster | Vol Tag | Shift | Chi tiết thay đổi |",
            "| :--- | :--- | :--- | :--- | :---: | :--- |",
        ]
    )
    for sym, pg, cluster, vol_tag, shift_alert, detail_str in rows_rendered:
        shift_label = "YES" if shift_alert else "NO"
        lines.append(
            f"| **{sym}** | {pg} | {cluster} | {vol_tag} | {shift_label} | {detail_str} |"
        )
    lines.append("")
    return lines


class ReportGenerator:
    """Generates Markdown daily and weekly reports under reports/."""

    def __init__(
        self,
        repository: FundRepository | None = None,
        settings: Settings | None = None,
    ) -> None:
        self.repository = repository
        self.settings = settings or get_settings()

    def generate_daily_report(
        self,
        report_date: date,
        nav_snapshot: DailyNavSnapshot,
        signals: Sequence[dict[str, Any] | SignalResult] = (),
        output_dir: Path | None = None,
        market_regime: MarketRegimeResult | dict[str, Any] | None = None,
        compliance: PortfolioAllocationCompliance | None = None,
        corporate_events: Sequence[dict[str, Any]] = (),
        sleeve_snapshots: dict[str, Any] | None = None,
        attribution: Any | None = None,
        core_targets: Sequence[dict[str, Any]] | None = None,
    ) -> Path:
        """Write daily Markdown report to reports/daily/YYYY-MM-DD.md."""
        base_dir = output_dir or (self.settings.reports_dir / "daily")
        base_dir.mkdir(parents=True, exist_ok=True)
        out_path = base_dir / f"{report_date.isoformat()}.md"

        sorted_signals = sorted(
            signals,
            key=lambda s: s.score if isinstance(s, SignalResult) else float(s.get("score", 0.0)),
            reverse=True,
        )
        bullish = [
            s
            for s in sorted_signals
            if (s.signal if isinstance(s, SignalResult) else s.get("signal")) == "BULLISH"
        ]
        bearish = [
            s
            for s in sorted_signals
            if (s.signal if isinstance(s, SignalResult) else s.get("signal")) == "BEARISH"
        ]

        lines = [
            f"# Báo cáo Quỹ Hàng ngày — {report_date.isoformat()}",
            "",
            "## 1. Tổng quan NAV & Hiệu suất",
            "",
            "| Chỉ tiêu | Giá trị |",
            "|---|---:|",
            f"| Tổng NAV | {_fmt_vnd(nav_snapshot.total_nav)} VND |",
            f"| Tiền mặt | {_fmt_vnd(nav_snapshot.cash_balance)} VND |",
            f"| Giá trị cổ phiếu | {_fmt_vnd(nav_snapshot.equity_value)} VND |",
            f"| Dư nợ Margin | {_fmt_vnd(nav_snapshot.margin_debt)} VND |",
            f"| Tỷ lệ vốn chủ sở hữu (Equity Ratio) | {nav_snapshot.equity_ratio * 100:.2f}% |",
            f"| Dòng tiền ròng trong ngày | {_fmt_vnd(nav_snapshot.net_cash_flow)} VND |",
            f"| Lợi suất ngày | {_fmt_pct(nav_snapshot.daily_return)} |",
            f"| TWR tích lũy | {_fmt_pct(nav_snapshot.twr_cumulative)} |",
            f"| Lãi/Lỗ đã thực hiện | {_fmt_vnd(nav_snapshot.realized_pnl)} VND |",
            f"| Lãi/Lỗ chưa thực hiện | {_fmt_vnd(nav_snapshot.unrealized_pnl)} VND |",
            f"| VN-Index | {_fmt_num(nav_snapshot.vnindex_close, 2)} |",
            f"| Lợi suất VN-Index ngày | {_fmt_pct(nav_snapshot.benchmark_vnindex_return)} |",
            "",
        ]

        attr_lines = _render_attribution_section(
            attribution=attribution,
            sleeve_snapshots=sleeve_snapshots,
            nav_snapshot=nav_snapshot,
        )
        if attr_lines:
            lines.extend(
                [
                    "### Phân lớp Hiệu quả (Multi-Layer Attribution)",
                    "",
                    *attr_lines,
                ]
            )

        lines.extend(
            [
                "## 2. Danh mục đang nắm giữ",
                "",
                *_render_holdings_table(nav_snapshot.holdings, core_targets=core_targets),
                "## 3. Tín hiệu nổi bật (Top BULLISH)",
                "",
                *_render_signals_table(bullish or sorted_signals, limit=15),
            ]
        )

        if bearish:
            lines.extend(
                [
                    "## 4. Tín hiệu thận trọng (BEARISH)",
                    "",
                    *_render_signals_table(list(reversed(bearish)), limit=10),
                ]
            )

        next_idx = 5 if bearish else 4
        if market_regime is not None or compliance is not None:
            if market_regime is not None:
                lines.extend(
                    [
                        f"## {next_idx}. Market Regime (VSA/Wyckoff)",
                        "",
                        *_render_market_regime_section(market_regime),
                    ]
                )
                next_idx += 1
            if compliance is not None:
                lines.extend(
                    [
                        f"## {next_idx}. Tuân thủ Phân bổ Danh mục",
                        "",
                        *_render_compliance_section(compliance),
                    ]
                )
                next_idx += 1

        watchlist_symbols: set[str] = set()
        if self.repository is not None:
            try:
                wl_rows = self.repository.get_watchlist(only_active=True)
                watchlist_symbols = {
                    str(r["symbol"]).strip().upper()
                    for r in wl_rows
                    if r.get("symbol")
                }
            except Exception:
                watchlist_symbols = set()

        lines.extend(
            [
                f"## {next_idx}. Sự kiện doanh nghiệp (Cổ tức / Phát hành thêm)",
                "",
                *_render_corporate_events_section(
                    corporate_events=corporate_events,
                    report_date=report_date,
                    holdings=nav_snapshot.holdings,
                    watchlist_symbols=watchlist_symbols,
                ),
            ]
        )

        out_path.write_text("\n".join(lines), encoding="utf-8")
        return out_path

    def generate_weekly_report(
        self,
        report_date: date,
        nav_snapshot: DailyNavSnapshot,
        signals: Sequence[dict[str, Any] | SignalResult] = (),
        output_dir: Path | None = None,
        market_regime: MarketRegimeResult | dict[str, Any] | None = None,
        compliance: PortfolioAllocationCompliance | None = None,
        benchmark: BenchmarkComparison | None = None,
        volume_profiles: Sequence[VolumeProfileResult | dict[str, Any]] = (),
        stock_profiles: Sequence[Any] = (),
        previous_stock_profiles: Mapping[str, Any] | None = None,
        latest_prices: Mapping[str, float] | None = None,
        sleeve_snapshots: dict[str, Any] | None = None,
        attribution: Any | None = None,
        core_targets: Sequence[dict[str, Any]] | None = None,
    ) -> Path:
        """Write weekly Markdown report to reports/weekly/YYYY-Www.md."""
        base_dir = output_dir or (self.settings.reports_dir / "weekly")
        base_dir.mkdir(parents=True, exist_ok=True)
        iso_year, iso_week, _ = report_date.isocalendar()
        out_path = base_dir / f"{iso_year}-W{iso_week:02d}.md"

        week_start = report_date - timedelta(days=report_date.weekday())
        nav_history: list[dict[str, Any]] = []
        if self.repository is not None:
            try:
                nav_history = self.repository.get_daily_nav(
                    start_date=week_start,
                    end_date=report_date,
                )
            except Exception:
                nav_history = []
            if market_regime is None:
                try:
                    market_regime = self.repository.get_latest_market_regime()
                except Exception:
                    market_regime = None

        weekly_return: float | None = None
        if len(nav_history) >= 2:
            start_twr = float(nav_history[0].get("twr_cumulative") or 0.0)
            end_twr = float(nav_history[-1].get("twr_cumulative") or 0.0)
            if (1.0 + start_twr) != 0:
                weekly_return = (1.0 + end_twr) / (1.0 + start_twr) - 1.0

        def _compute_sleeve_weekly_return(sleeve_name: str) -> float | None:
            if self.repository is None:
                return None
            get_sleeve_nav = getattr(self.repository, "get_sleeve_daily_nav", None)
            if not callable(get_sleeve_nav):
                return None
            try:
                rows = get_sleeve_nav(
                    sleeve=sleeve_name,
                    start_date=week_start,
                    end_date=report_date,
                )
            except Exception:
                return None
            if len(rows) < 2:
                return None
            rows_sorted = sorted(rows, key=lambda r: str(r.get("nav_date", "")))
            s_twr = float(rows_sorted[0].get("twr_cumulative") or 0.0)
            e_twr = float(rows_sorted[-1].get("twr_cumulative") or 0.0)
            if (1.0 + s_twr) == 0:
                return None
            return (1.0 + e_twr) / (1.0 + s_twr) - 1.0

        core_weekly_return = _compute_sleeve_weekly_return("CORE")
        sat_weekly_return = _compute_sleeve_weekly_return("SATELLITE")
        weekly_value_add = (
            weekly_return - core_weekly_return
            if weekly_return is not None and core_weekly_return is not None
            else None
        )

        sorted_signals = sorted(
            signals,
            key=lambda s: s.score if isinstance(s, SignalResult) else float(s.get("score", 0.0)),
            reverse=True,
        )

        lines = [
            f"# Báo cáo Tuần {iso_year}-W{iso_week:02d} (đến {report_date.isoformat()})",
            "",
            "## 1. Tổng kết Hiệu suất Tuần",
            "",
            "| Chỉ tiêu | Giá trị |",
            "|---|---:|",
            f"| Tổng NAV cuối tuần | {_fmt_vnd(nav_snapshot.total_nav)} VND |",
            f"| Dư nợ Margin | {_fmt_vnd(nav_snapshot.margin_debt)} VND |",
            f"| Tỷ lệ vốn chủ sở hữu | {nav_snapshot.equity_ratio * 100:.2f}% |",
            f"| TWR tuần (Toàn quỹ) | {_fmt_pct(weekly_return)} |",
        ]
        if core_weekly_return is not None:
            lines.append(f"| TWR tuần (CORE) | {_fmt_pct(core_weekly_return)} |")
        if sat_weekly_return is not None:
            lines.append(f"| TWR tuần (SATELLITE) | {_fmt_pct(sat_weekly_return)} |")
        if weekly_value_add is not None:
            lines.append(f"| Giá trị tăng thêm tuần (Total - CORE) | {_fmt_pct(weekly_value_add)} |")
        lines.extend(
            [
                f"| TWR tích lũy | {_fmt_pct(nav_snapshot.twr_cumulative)} |",
                f"| Lãi/Lỗ đã thực hiện | {_fmt_vnd(nav_snapshot.realized_pnl)} VND |",
                f"| Lãi/Lỗ chưa thực hiện | {_fmt_vnd(nav_snapshot.unrealized_pnl)} VND |",
                f"| VN-Index | {_fmt_num(nav_snapshot.vnindex_close, 2)} |",
            ]
        )
        if benchmark is not None and benchmark.observations > 0:
            lines.extend(
                [
                    f"| Lợi suất VN-Index cùng kỳ | {_fmt_pct(benchmark.benchmark_return)} |",
                    f"| Vượt trội (Excess Return) | {_fmt_pct(benchmark.excess_return)} |",
                    f"| Alpha / Beta | {_fmt_pct(benchmark.alpha)} / {_fmt_num(benchmark.beta, 2)} |",
                    (
                        f"| Max Drawdown (Quỹ / VN-Index) | "
                        f"{_fmt_pct(benchmark.portfolio_max_drawdown)} / "
                        f"{_fmt_pct(benchmark.benchmark_max_drawdown)} |"
                    ),
                ]
            )
        lines.extend([""])
        attr_lines = _render_attribution_section(
            attribution=attribution,
            sleeve_snapshots=sleeve_snapshots,
            nav_snapshot=nav_snapshot,
        )
        if attr_lines:
            lines.extend(
                [
                    "### Phân lớp Hiệu quả (Multi-Layer Attribution)",
                    "",
                    *attr_lines,
                ]
            )
        lines.extend(
            [
                "## 2. Market Regime (VSA/Wyckoff)",
                "",
                *_render_market_regime_section(market_regime),
                "## 3. Tuân thủ Phân bổ Danh mục (Portfolio Compliance)",
                "",
                *_render_compliance_section(compliance),
                "## 4. Danh mục cuối tuần",
                "",
                *_render_holdings_table(nav_snapshot.holdings, core_targets=core_targets),
                "## 5. Bảng xếp hạng Tín hiệu (Top 20)",
                "",
                *_render_signals_table(sorted_signals, limit=20),
            ]
        )

        if volume_profiles:
            lines.extend(
                [
                    "## 6. Hồ sơ Khối lượng (Volume Profile — POC / VAH / VAL)",
                    "",
                    *_render_volume_profiles_table(volume_profiles, latest_prices=latest_prices),
                ]
            )

        if stock_profiles:
            lines.extend(
                [
                    "## 7. Chân dung Hành vi Watchlist (Pure P&V Stock Profile)",
                    "",
                    *_render_stock_profiles_table(
                        stock_profiles,
                        previous_profiles=previous_stock_profiles,
                    ),
                ]
            )

        out_path.write_text("\n".join(lines), encoding="utf-8")
        return out_path
