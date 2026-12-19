"""Unit tests for dual-sleeve (CORE/SATELLITE) accounting, reconciliation, compliance, and CLI split."""

from __future__ import annotations

from datetime import date
from typing import Any

import pytest
from typer.testing import CliRunner

from fund.agents.nav_calculator import (
    NavCalculator,
    check_portfolio_allocation_compliance,
    compute_layer_attribution,
    compute_portfolio_state,
)
from fund.cli import app


class _InMemoryDualSleeveRepo:
    """Minimal in-memory repository implementing fund + dual-sleeve methods."""

    def __init__(self) -> None:
        self.cash_txs: list[dict[str, Any]] = []
        self.trades: list[dict[str, Any]] = []
        self.events: list[dict[str, Any]] = []
        self.prices: dict[str, list[dict[str, Any]]] = {}
        self.daily_navs: dict[str, dict[str, Any]] = {}
        self.sleeve_navs: dict[tuple[str, str], dict[str, Any]] = {}
        self.status_updates: list[tuple[int, str]] = []
        self._next_cash_id = 1
        self._next_trade_id = 1

    def get_cash_transactions(
        self,
        end_date: date | None = None,
        sleeve: str | None = None,
    ) -> list[dict[str, Any]]:
        end_iso = end_date.isoformat() if end_date else None
        out = []
        for row in self.cash_txs:
            if end_iso and str(row["tx_date"]) > end_iso:
                continue
            if sleeve and str(row.get("sleeve", "SATELLITE")).upper() != sleeve.upper():
                continue
            out.append(dict(row))
        return out

    def insert_cash_transaction(self, payload: dict[str, Any]) -> dict[str, Any]:
        rec = dict(payload)
        rec.setdefault("id", self._next_cash_id)
        self._next_cash_id += 1
        self.cash_txs.append(rec)
        return dict(rec)

    def get_trades(
        self,
        end_date: date | None = None,
        sleeve: str | None = None,
    ) -> list[dict[str, Any]]:
        end_iso = end_date.isoformat() if end_date else None
        out = []
        for row in self.trades:
            if end_iso and str(row["trade_date"]) > end_iso:
                continue
            if sleeve and str(row.get("sleeve", "SATELLITE")).upper() != sleeve.upper():
                continue
            out.append(dict(row))
        return out

    def insert_trade(self, payload: dict[str, Any]) -> dict[str, Any]:
        rec = dict(payload)
        rec.setdefault("id", self._next_trade_id)
        self._next_trade_id += 1
        self.trades.append(rec)
        return dict(rec)

    def get_corporate_events(self, end_date: date | None = None) -> list[dict[str, Any]]:
        return [dict(ev) for ev in self.events]

    def update_corporate_event_status(self, event_id: int, status: str) -> dict[str, Any]:
        self.status_updates.append((event_id, status))
        for ev in self.events:
            if ev.get("id") == event_id:
                ev["status"] = status
                return dict(ev)
        return {}

    def set_price(self, symbol: str, trade_date: str, close: float) -> None:
        sym = symbol.upper()
        rows = self.prices.setdefault(sym, [])
        rows = [r for r in rows if r["trade_date"] != trade_date]
        rows.append({"trade_date": trade_date, "close": close})
        rows.sort(key=lambda r: r["trade_date"])
        self.prices[sym] = rows

    def get_prices(self, symbol: str, end_date: date | None = None) -> list[dict[str, Any]]:
        sym = symbol.upper()
        end_iso = end_date.isoformat() if end_date else None
        return [
            dict(r)
            for r in self.prices.get(sym, [])
            if end_iso is None or r["trade_date"] <= end_iso
        ]

    def get_daily_nav(
        self,
        start_date: date | None = None,
        end_date: date | None = None,
    ) -> list[dict[str, Any]]:
        s_iso = start_date.isoformat() if start_date else None
        e_iso = end_date.isoformat() if end_date else None
        return [
            dict(row)
            for dt, row in sorted(self.daily_navs.items())
            if (s_iso is None or dt >= s_iso) and (e_iso is None or dt <= e_iso)
        ]

    def upsert_daily_nav(self, nav: dict[str, Any]) -> dict[str, Any]:
        rec = dict(nav)
        self.daily_navs[str(rec["nav_date"])] = rec
        return dict(rec)

    def get_sleeve_daily_nav(
        self,
        start_date: date | None = None,
        end_date: date | None = None,
        sleeve: str | None = None,
    ) -> list[dict[str, Any]]:
        s_iso = start_date.isoformat() if start_date else None
        e_iso = end_date.isoformat() if end_date else None
        slv_up = sleeve.upper() if sleeve else None
        return [
            dict(row)
            for (dt, slv), row in sorted(self.sleeve_navs.items())
            if (s_iso is None or dt >= s_iso)
            and (e_iso is None or dt <= e_iso)
            and (slv_up is None or slv == slv_up)
        ]

    def upsert_sleeve_daily_nav(self, nav: dict[str, Any]) -> dict[str, Any]:
        rec = dict(nav)
        key = (str(rec["nav_date"]), str(rec["sleeve"]).upper())
        self.sleeve_navs[key] = rec
        return dict(rec)


def _core_basket_targets() -> list[dict[str, Any]]:
    symbols = [
        ("MWG", False),
        ("GMD", False),
        ("FPT", False),
        ("TCB", True),
        ("MBB", True),
        ("VPB", True),
        ("HDB", True),
        ("REE", False),
        ("ACB", True),
        ("HPG", False),
    ]
    return [
        {
            "basket_id": "CORE_DIAMOND10_HPG_EW",
            "symbol": sym,
            "target_weight": 0.10,
            "is_bank": is_bank,
            "effective_from": "2026-12-21",
            "is_active": True,
        }
        for sym, is_bank in symbols
    ]


def test_overlapping_symbol_independent_accounting_per_sleeve() -> None:
    cash_txs = [
        {"id": 1, "tx_date": "2026-01-02", "tx_type": "DEPOSIT", "amount": 200_000_000.0, "sleeve": "CORE"},
        {"id": 2, "tx_date": "2026-01-02", "tx_type": "DEPOSIT", "amount": 300_000_000.0, "sleeve": "SATELLITE"},
    ]
    trades = [
        # CORE buys FPT @ 100,000 (qty 1000, fee=0)
        {"id": 1, "trade_date": "2026-01-02", "symbol": "FPT", "side": "BUY", "quantity": 1000, "price": 100_000.0, "fee": 0.0, "sleeve": "CORE"},
        # SATELLITE buys FPT @ 120,000 (qty 1000, fee=0)
        {"id": 2, "trade_date": "2026-01-02", "symbol": "FPT", "side": "BUY", "quantity": 1000, "price": 120_000.0, "fee": 0.0, "sleeve": "SATELLITE"},
        # SATELLITE sells 400 FPT @ 130,000 (fee=0, tax=0) -> realized = 400 * 10,000 = 4,000,000
        {"id": 3, "trade_date": "2026-01-05", "symbol": "FPT", "side": "SELL", "quantity": 400, "price": 130_000.0, "fee": 0.0, "tax": 0.0, "sleeve": "SATELLITE"},
        # CORE buys MBB @ 20,000 (qty 2000, fee=0)
        {"id": 4, "trade_date": "2026-01-02", "symbol": "MBB", "side": "BUY", "quantity": 2000, "price": 20_000.0, "fee": 0.0, "sleeve": "CORE"},
        # SATELLITE buys MBB @ 25,000 (qty 1000, fee=0)
        {"id": 5, "trade_date": "2026-01-02", "symbol": "MBB", "side": "BUY", "quantity": 1000, "price": 25_000.0, "fee": 0.0, "sleeve": "SATELLITE"},
    ]
    prices = {"FPT": 130_000.0, "MBB": 24_000.0}

    core = compute_portfolio_state(date(2026, 1, 5), cash_txs, trades, prices, sleeve="CORE")
    sat = compute_portfolio_state(date(2026, 1, 5), cash_txs, trades, prices, sleeve="SATELLITE")
    total = compute_portfolio_state(date(2026, 1, 5), cash_txs, trades, prices, sleeve=None)

    core_map = {h.symbol: h for h in core.holdings}
    sat_map = {h.symbol: h for h in sat.holdings}

    # CORE positions untouched by SATELLITE sell
    assert core_map["FPT"].quantity == pytest.approx(1000.0)
    assert core_map["FPT"].avg_cost == pytest.approx(100_000.0)
    assert core_map["FPT"].unrealized_pnl == pytest.approx(30_000_000.0)
    assert core_map["MBB"].quantity == pytest.approx(2000.0)
    assert core_map["MBB"].avg_cost == pytest.approx(20_000.0)
    assert core_map["MBB"].unrealized_pnl == pytest.approx(8_000_000.0)
    assert core.realized_pnl == pytest.approx(0.0)

    # SATELLITE positions tracked independently
    assert sat_map["FPT"].quantity == pytest.approx(600.0)
    assert sat_map["FPT"].avg_cost == pytest.approx(120_000.0)
    assert sat_map["FPT"].unrealized_pnl == pytest.approx(6_000_000.0)
    assert sat_map["MBB"].quantity == pytest.approx(1000.0)
    assert sat_map["MBB"].avg_cost == pytest.approx(25_000.0)
    assert sat_map["MBB"].unrealized_pnl == pytest.approx(-1_000_000.0)
    assert sat.realized_pnl == pytest.approx(4_000_000.0)

    # Fund level keeps 4 distinct (sleeve, symbol) lots
    assert len(total.holdings) == 4
    assert total.realized_pnl == pytest.approx(core.realized_pnl + sat.realized_pnl)
    assert total.unrealized_pnl == pytest.approx(core.unrealized_pnl + sat.unrealized_pnl)
    assert total.total_nav == pytest.approx(core.total_nav + sat.total_nav)


def test_corporate_events_credited_independently_to_each_sleeve() -> None:
    repo = _InMemoryDualSleeveRepo()
    repo.insert_trade(
        {"trade_date": "2026-03-01", "symbol": "MBB", "side": "BUY", "quantity": 1000, "price": 25_000.0, "fee": 0.0, "sleeve": "CORE"}
    )
    repo.insert_trade(
        {"trade_date": "2026-03-01", "symbol": "MBB", "side": "BUY", "quantity": 3000, "price": 26_000.0, "fee": 0.0, "sleeve": "SATELLITE"}
    )
    repo.events = [
        {
            "id": 501,
            "symbol": "MBB",
            "event_code": "DIV",
            "event_name": "Cash Dividend",
            "ex_date": "2026-03-10",
            "execution_date": "2026-03-20",
            "cash_dividend_per_share": 1_000.0,
            "stock_ratio": 0.0,
            "issue_price": None,
            "status": "PENDING",
        },
        {
            "id": 502,
            "symbol": "MBB",
            "event_code": "STOCK_DIVIDEND",
            "event_name": "Stock Dividend 20%",
            "ex_date": "2026-03-10",
            "execution_date": "2026-03-20",
            "cash_dividend_per_share": 0.0,
            "stock_ratio": 0.20,
            "issue_price": None,
            "status": "PENDING",
        },
    ]

    calc = NavCalculator(repository=repo)  # type: ignore[arg-type]
    applied = calc.apply_due_corporate_events(as_of_date=date(2026, 3, 20))

    assert [ev["id"] for ev in applied] == [501, 502]
    assert repo.status_updates == [(501, "APPLIED"), (502, "APPLIED")]

    core_divs = [t for t in repo.cash_txs if t["tx_type"] == "DIVIDEND" and t["sleeve"] == "CORE"]
    sat_divs = [t for t in repo.cash_txs if t["tx_type"] == "DIVIDEND" and t["sleeve"] == "SATELLITE"]
    assert len(core_divs) == 1 and core_divs[0]["amount"] == pytest.approx(1_000_000.0)
    assert len(sat_divs) == 1 and sat_divs[0]["amount"] == pytest.approx(3_000_000.0)

    core_stock = [t for t in repo.trades if t["side"] == "STOCK_DIVIDEND" and t["sleeve"] == "CORE"]
    sat_stock = [t for t in repo.trades if t["side"] == "STOCK_DIVIDEND" and t["sleeve"] == "SATELLITE"]
    assert len(core_stock) == 1 and core_stock[0]["quantity"] == pytest.approx(200.0)
    assert len(sat_stock) == 1 and sat_stock[0]["quantity"] == pytest.approx(600.0)


def test_internal_transfer_is_twr_neutral_for_fund_and_both_sleeves() -> None:
    repo = _InMemoryDualSleeveRepo()
    calc = NavCalculator(repository=repo)  # type: ignore[arg-type]

    # Day 1: 40M CORE, 60M SATELLITE -> total 100M
    calc.record_cash_transaction(date(2026, 2, 1), "DEPOSIT", 40_000_000.0, sleeve="CORE")
    calc.record_cash_transaction(date(2026, 2, 1), "DEPOSIT", 60_000_000.0, sleeve="SATELLITE")
    d1_total, d1_sleeves = calc.compute_and_save_dual_sleeve_nav(nav_date=date(2026, 2, 1))
    assert d1_total.total_nav == pytest.approx(100_000_000.0)

    # Day 2: Transfer 10M from CORE -> SATELLITE, no market movement
    out_row, in_row = calc.transfer_cash(date(2026, 2, 2), "CORE", "SATELLITE", 10_000_000.0, note="Rebalance")
    assert out_row["tx_type"] == "INTERNAL_TRANSFER_OUT" and out_row["sleeve"] == "CORE"
    assert in_row["tx_type"] == "INTERNAL_TRANSFER_IN" and in_row["sleeve"] == "SATELLITE"

    d2_total, d2_sleeves = calc.compute_and_save_dual_sleeve_nav(nav_date=date(2026, 2, 2))
    assert d2_total.net_cash_flow == pytest.approx(0.0)
    assert d2_total.total_nav == pytest.approx(100_000_000.0)
    assert d2_total.daily_return == pytest.approx(0.0, abs=1e-9)
    assert d2_total.twr_cumulative == pytest.approx(0.0, abs=1e-9)

    assert d2_sleeves["CORE"].net_cash_flow == pytest.approx(-10_000_000.0)
    assert d2_sleeves["CORE"].total_nav == pytest.approx(30_000_000.0)
    assert d2_sleeves["CORE"].daily_return == pytest.approx(0.0, abs=1e-9)
    assert d2_sleeves["CORE"].twr_cumulative == pytest.approx(d1_sleeves["CORE"].twr_cumulative, abs=1e-9)

    assert d2_sleeves["SATELLITE"].net_cash_flow == pytest.approx(10_000_000.0)
    assert d2_sleeves["SATELLITE"].total_nav == pytest.approx(70_000_000.0)
    assert d2_sleeves["SATELLITE"].daily_return == pytest.approx(0.0, abs=1e-9)
    assert d2_sleeves["SATELLITE"].twr_cumulative == pytest.approx(d1_sleeves["SATELLITE"].twr_cumulative, abs=1e-9)


def test_exact_dual_sleeve_reconciliation_and_attribution() -> None:
    repo = _InMemoryDualSleeveRepo()
    calc = NavCalculator(repository=repo)  # type: ignore[arg-type]

    # Day 1: 40M CORE buys FPT @ 100k (400 sh), 60M SATELLITE buys HPG @ 30k (2000 sh)
    calc.record_cash_transaction(date(2026, 4, 1), "DEPOSIT", 40_000_000.0, sleeve="CORE")
    calc.record_cash_transaction(date(2026, 4, 1), "DEPOSIT", 60_000_000.0, sleeve="SATELLITE")
    calc.record_trade(date(2026, 4, 1), "FPT", "BUY", 400, 100_000.0, fee=0.0, sleeve="CORE")
    calc.record_trade(date(2026, 4, 1), "HPG", "BUY", 2000, 30_000.0, fee=0.0, sleeve="SATELLITE")

    repo.set_price("FPT", "2026-04-01", 100_000.0)
    repo.set_price("HPG", "2026-04-01", 30_000.0)
    repo.set_price("VNINDEX", "2026-04-01", 1200.0)
    repo.set_price("FUEVFVND", "2026-04-01", 30_000.0)
    d1_total, d1_sleeves = calc.compute_and_save_dual_sleeve_nav(nav_date=date(2026, 4, 1))

    # Day 2: FPT +5% (105k), HPG -2% (29.4k), VNINDEX +1%, FUEVFVND +3%
    repo.set_price("FPT", "2026-04-02", 105_000.0)
    repo.set_price("HPG", "2026-04-02", 29_400.0)
    repo.set_price("VNINDEX", "2026-04-02", 1212.0)
    repo.set_price("FUEVFVND", "2026-04-02", 30_900.0)
    d2_total, d2_sleeves = calc.compute_and_save_dual_sleeve_nav(nav_date=date(2026, 4, 2))

    # Exact NAV reconciliation
    assert d2_total.total_nav == pytest.approx(
        d2_sleeves["CORE"].total_nav + d2_sleeves["SATELLITE"].total_nav, abs=1e-6
    )

    # Exact daily return identity: total_daily_return == w_core_prev * r_core + w_sat_prev * r_sat
    w_core_prev = d1_sleeves["CORE"].total_nav / d1_total.total_nav
    w_sat_prev = d1_sleeves["SATELLITE"].total_nav / d1_total.total_nav
    r_core = d2_sleeves["CORE"].daily_return
    r_sat = d2_sleeves["SATELLITE"].daily_return
    assert d2_total.daily_return == pytest.approx(
        w_core_prev * r_core + w_sat_prev * r_sat, abs=1e-6
    )
    assert d2_sleeves["CORE"].contribution_to_fund_return == pytest.approx(
        w_core_prev * r_core, abs=1e-6
    )
    assert d2_sleeves["SATELLITE"].contribution_to_fund_return == pytest.approx(
        w_sat_prev * r_sat, abs=1e-6
    )

    # Multi-layer attribution summary
    attr = compute_layer_attribution(
        nav_rows=repo.get_daily_nav(),
        sleeve_rows=repo.get_sleeve_daily_nav(),
    )
    assert attr.observations == 2
    assert attr.core_twr == pytest.approx(0.05, abs=1e-6)
    assert attr.sat_twr == pytest.approx(-0.02, abs=1e-6)
    assert attr.total_twr == pytest.approx(0.4 * 0.05 + 0.6 * (-0.02), abs=1e-6)
    assert attr.vnindex_return == pytest.approx(0.01, abs=1e-6)
    assert attr.fuevfvnd_return == pytest.approx(0.03, abs=1e-6)
    assert attr.core_vs_vnindex == pytest.approx(0.04, abs=1e-6)
    assert attr.core_vs_fuevfvnd == pytest.approx(0.02, abs=1e-6)
    assert attr.satellite_value_add_twr == pytest.approx(attr.total_twr - attr.core_twr, abs=1e-6)


def test_compliance_rules_only_satellite_and_40_60_drift() -> None:
    targets = _core_basket_targets()
    cash_txs = [
        {"id": 1, "tx_date": "2026-05-01", "tx_type": "DEPOSIT", "amount": 40_000_000.0, "sleeve": "CORE"},
        {"id": 2, "tx_date": "2026-05-01", "tx_type": "DEPOSIT", "amount": 60_000_000.0, "sleeve": "SATELLITE"},
    ]
    # CORE holds a single bank MBB at 15% of fund NAV (15M) + FPT at 25M -> MUST NOT trigger
    # RISK_OFF bank=0% or single-stock 10% cap because those rules apply ONLY to SATELLITE!
    trades = [
        {"id": 1, "trade_date": "2026-05-01", "symbol": "MBB", "side": "BUY", "quantity": 1000, "price": 15_000.0, "fee": 0.0, "sleeve": "CORE"},
        {"id": 2, "trade_date": "2026-05-01", "symbol": "FPT", "side": "BUY", "quantity": 250, "price": 100_000.0, "fee": 0.0, "sleeve": "CORE"},
    ]
    prices = {"MBB": 15_000.0, "FPT": 100_000.0}
    total_snap = compute_portfolio_state(date(2026, 5, 1), cash_txs, trades, prices, sleeve=None)
    core_snap = compute_portfolio_state(date(2026, 5, 1), cash_txs, trades, prices, sleeve="CORE")
    sat_snap = compute_portfolio_state(date(2026, 5, 1), cash_txs, trades, prices, sleeve="SATELLITE")

    comp_off = check_portfolio_allocation_compliance(
        snapshot=total_snap,
        banking_symbols=["MBB", "TCB", "ACB"],
        market_regime="RISK_OFF",
        core_targets=targets,
        sleeve_snapshots={"CORE": core_snap, "SATELLITE": sat_snap},
    )
    assert comp_off.core_mode == "BASKET"
    assert comp_off.core_pct == pytest.approx(40.0)
    assert comp_off.sat_sleeve_pct == pytest.approx(60.0)
    assert comp_off.bank_pct == pytest.approx(0.0)  # SATELLITE bank is 0%
    assert comp_off.total_bank_pct == pytest.approx(15.0)  # info only (CORE MBB)
    assert comp_off.bank_compliant is True
    assert comp_off.single_satellite_compliant is True
    assert comp_off.core_compliant is True
    assert comp_off.is_compliant is True
    assert comp_off.rebalance_needed is False

    # Now drift CORE to 45% / SATELLITE to 55% -> |core_pct - 40| == 5.0 triggers rebalance_needed
    drift_cash = [
        {"id": 1, "tx_date": "2026-05-01", "tx_type": "DEPOSIT", "amount": 45_000_000.0, "sleeve": "CORE"},
        {"id": 2, "tx_date": "2026-05-01", "tx_type": "DEPOSIT", "amount": 55_000_000.0, "sleeve": "SATELLITE"},
    ]
    drift_total = compute_portfolio_state(date(2026, 5, 1), drift_cash, [], {}, sleeve=None)
    drift_core = compute_portfolio_state(date(2026, 5, 1), drift_cash, [], {}, sleeve="CORE")
    drift_sat = compute_portfolio_state(date(2026, 5, 1), drift_cash, [], {}, sleeve="SATELLITE")

    comp_drift = check_portfolio_allocation_compliance(
        snapshot=drift_total,
        banking_symbols=["MBB"],
        market_regime="RISK_OFF",
        core_targets=targets,
        sleeve_snapshots={"CORE": drift_core, "SATELLITE": drift_sat},
    )
    assert comp_drift.core_pct == pytest.approx(45.0)
    assert comp_drift.sat_sleeve_pct == pytest.approx(55.0)
    assert comp_drift.core_compliant is False
    assert comp_drift.rebalance_needed is True


def test_cash_in_auto_40_60_split(monkeypatch: pytest.MonkeyPatch) -> None:
    recorded: list[dict[str, Any]] = []

    class _FakeRepo:
        def insert_cash_transaction(self, payload: dict[str, Any]) -> dict[str, Any]:
            rec = dict(payload)
            recorded.append(rec)
            return rec

    monkeypatch.setattr("fund.cli.FundRepository", lambda: _FakeRepo())
    runner = CliRunner()

    # Without --sleeve on DEPOSIT -> splits 40% CORE / 60% SATELLITE
    res_split = runner.invoke(app, ["cash-in", "100000000", "--date", "2026-12-21", "--note", "Initial"])
    assert res_split.exit_code == 0, res_split.output
    assert len(recorded) == 2
    assert recorded[0]["sleeve"] == "CORE"
    assert recorded[0]["tx_type"] == "DEPOSIT"
    assert recorded[0]["amount"] == pytest.approx(40_000_000.0)
    assert recorded[1]["sleeve"] == "SATELLITE"
    assert recorded[1]["tx_type"] == "DEPOSIT"
    assert recorded[1]["amount"] == pytest.approx(60_000_000.0)

    # With explicit --sleeve core -> 100% into CORE
    recorded.clear()
    res_single = runner.invoke(
        app, ["cash-in", "50000000", "--date", "2026-12-21", "--sleeve", "core"]
    )
    assert res_single.exit_code == 0, res_single.output
    assert len(recorded) == 1
    assert recorded[0]["sleeve"] == "CORE"
    assert recorded[0]["amount"] == pytest.approx(50_000_000.0)
