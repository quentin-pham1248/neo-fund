"""Markdown daily and weekly report generator for vn-solo-fund."""

from __future__ import annotations

from datetime import date, timedelta
from pathlib import Path
from typing import Any, Sequence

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


def _render_holdings_table(holdings: Sequence[HoldingPosition]) -> list[str]:
    if not holdings:
        return ["_Không có vị thế cổ phiếu đang nắm giữ._", ""]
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
        "",
    ]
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
) -> list[str]:
    if not profiles:
        return []
    lines = [
        "| Mã | Lookback (ngày) | VAL | POC | VAH | Số vùng HVN | Số vùng LVN |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for p in profiles:
        if isinstance(p, VolumeProfileResult):
            sym = p.symbol
            lb = p.lookback_days
            val = p.val
            poc = p.poc
            vah = p.vah
            hvn_cnt = len(p.hvn_zones)
            lvn_cnt = len(p.lvn_zones)
        else:
            sym = str(p.get("symbol", ""))
            lb = int(p.get("lookback_days", 0))
            val = p.get("val")
            poc = p.get("poc")
            vah = p.get("vah")
            hvn_cnt = len(p.get("hvn_zones") or [])
            lvn_cnt = len(p.get("lvn_zones") or [])
        lines.append(
            f"| {sym} | {lb} | {_fmt_vnd(val)} | {_fmt_vnd(poc)} | {_fmt_vnd(vah)} | {hvn_cnt} | {lvn_cnt} |"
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
            "## 2. Danh mục đang nắm giữ",
            "",
            *_render_holdings_table(nav_snapshot.holdings),
            "## 3. Tín hiệu nổi bật (Top BULLISH)",
            "",
            *_render_signals_table(bullish or sorted_signals, limit=15),
        ]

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
            f"| TWR tuần | {_fmt_pct(weekly_return)} |",
            f"| TWR tích lũy | {_fmt_pct(nav_snapshot.twr_cumulative)} |",
            f"| Lãi/Lỗ đã thực hiện | {_fmt_vnd(nav_snapshot.realized_pnl)} VND |",
            f"| Lãi/Lỗ chưa thực hiện | {_fmt_vnd(nav_snapshot.unrealized_pnl)} VND |",
            f"| VN-Index | {_fmt_num(nav_snapshot.vnindex_close, 2)} |",
        ]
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
        lines.extend(
            [
                "",
                "## 2. Market Regime (VSA/Wyckoff)",
                "",
                *_render_market_regime_section(market_regime),
                "## 3. Tuân thủ Phân bổ Danh mục (Portfolio Compliance)",
                "",
                *_render_compliance_section(compliance),
                "## 4. Danh mục cuối tuần",
                "",
                *_render_holdings_table(nav_snapshot.holdings),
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
                    *_render_volume_profiles_table(volume_profiles),
                ]
            )

        out_path.write_text("\n".join(lines), encoding="utf-8")
        return out_path
