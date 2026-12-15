"""Markdown daily and weekly report generator for vn-solo-fund."""

from __future__ import annotations

from datetime import date, timedelta
from pathlib import Path
from typing import Any, Sequence

from fund.agents.analyzer import SignalResult
from fund.agents.nav_calculator import DailyNavSnapshot, HoldingPosition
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
            f"| Dòng tiền ròng trong ngày | {_fmt_vnd(nav_snapshot.net_cash_flow)} VND |",
            f"| Lợi suất ngày | {_fmt_pct(nav_snapshot.daily_return)} |",
            f"| TWR tích lũy | {_fmt_pct(nav_snapshot.twr_cumulative)} |",
            f"| Lãi/Lỗ đã thực hiện | {_fmt_vnd(nav_snapshot.realized_pnl)} VND |",
            f"| Lãi/Lỗ chưa thực hiện | {_fmt_vnd(nav_snapshot.unrealized_pnl)} VND |",
            f"| VN-Index | {_fmt_num(nav_snapshot.vnindex_close, 2)} |",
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

        out_path.write_text("\n".join(lines), encoding="utf-8")
        return out_path

    def generate_weekly_report(
        self,
        report_date: date,
        nav_snapshot: DailyNavSnapshot,
        signals: Sequence[dict[str, Any] | SignalResult] = (),
        output_dir: Path | None = None,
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
            f"| TWR tuần | {_fmt_pct(weekly_return)} |",
            f"| TWR tích lũy | {_fmt_pct(nav_snapshot.twr_cumulative)} |",
            f"| Lãi/Lỗ đã thực hiện | {_fmt_vnd(nav_snapshot.realized_pnl)} VND |",
            f"| Lãi/Lỗ chưa thực hiện | {_fmt_vnd(nav_snapshot.unrealized_pnl)} VND |",
            f"| VN-Index | {_fmt_num(nav_snapshot.vnindex_close, 2)} |",
            "",
            "## 2. Danh mục cuối tuần",
            "",
            *_render_holdings_table(nav_snapshot.holdings),
            "## 3. Bảng xếp hạng Tín hiệu (Top 20)",
            "",
            *_render_signals_table(sorted_signals, limit=20),
        ]

        out_path.write_text("\n".join(lines), encoding="utf-8")
        return out_path
