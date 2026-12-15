"""Unit tests for fund.agents.nav_calculator."""

from datetime import date

import pytest

from fund.agents.nav_calculator import (
    DailyNavSnapshot,
    HoldingPosition,
    check_portfolio_allocation_compliance,
    compare_to_benchmark,
    compute_max_drawdown,
    compute_portfolio_state,
    compute_trade_amounts,
)


def test_compute_trade_amounts_buy_and_sell() -> None:
    fee_b, tax_b, total_b = compute_trade_amounts("BUY", 1000, 50_000)
    assert fee_b == pytest.approx(75_000.0)
    assert tax_b == 0.0
    assert total_b == pytest.approx(50_075_000.0)

    fee_s, tax_s, total_s = compute_trade_amounts("SELL", 1000, 60_000)
    assert fee_s == pytest.approx(90_000.0)
    assert tax_s == pytest.approx(60_000.0)  # 0.1% Vietnam sell tax
    assert total_s == pytest.approx(59_850_000.0)


def test_compute_trade_amounts_invalid_inputs() -> None:
    with pytest.raises(ValueError):
        compute_trade_amounts("BUY", 0, 50_000)
    with pytest.raises(ValueError):
        compute_trade_amounts("BUY", 100, -10)
    with pytest.raises(ValueError):
        compute_trade_amounts("HOLD", 100, 50_000)  # type: ignore[arg-type]


def test_average_cost_realized_and_unrealized_pnl() -> None:
    cash_txs = [
        {"id": 1, "tx_date": "2026-01-02", "tx_type": "DEPOSIT", "amount": 200_000_000},
        {"id": 2, "tx_date": "2026-01-05", "tx_type": "DIVIDEND", "amount": 1_000_000},
    ]
    trades = [
        # Buy 1000 @ 50,000 + 75,000 fee = 50,075,000
        {"id": 1, "trade_date": "2026-01-02", "symbol": "IDC", "side": "BUY", "quantity": 1000, "price": 50_000},
        # Buy 1000 @ 60,000 + 90,000 fee = 60,090,000 -> total 2000, cost 110,165,000, avg_cost = 55,082.50
        {"id": 2, "trade_date": "2026-01-03", "symbol": "IDC", "side": "BUY", "quantity": 1000, "price": 60_000},
        # Sell 500 @ 70,000 -> gross 35,000,000, fee 52,500, tax 35,000 -> net 34,912,500
        # Cost removed = 500 * 55,082.50 = 27,541,250 -> realized = 7,371,250
        {"id": 3, "trade_date": "2026-01-05", "symbol": "IDC", "side": "SELL", "quantity": 500, "price": 70_000},
    ]

    snap = compute_portfolio_state(
        as_of_date=date(2026, 1, 5),
        cash_transactions=cash_txs,
        trades=trades,
        prices_by_symbol={"IDC": 70_000.0},
        vnindex_close=1280.5,
    )

    assert snap.realized_pnl == pytest.approx(7_371_250.0)
    assert len(snap.holdings) == 1
    holding = snap.holdings[0]
    assert holding.symbol == "IDC"
    assert holding.quantity == pytest.approx(1500.0)
    assert holding.avg_cost == pytest.approx(55_082.50)
    assert holding.market_value == pytest.approx(105_000_000.0)
    assert snap.unrealized_pnl == pytest.approx(105_000_000.0 - 82_623_750.0)
    # Cash: 200M + 1M div - 50.075M - 60.090M + 34.9125M = 125,747,500
    assert snap.cash_balance == pytest.approx(125_747_500.0)
    assert snap.total_nav == pytest.approx(125_747_500.0 + 105_000_000.0)
    # DIVIDEND is not external net_cash_flow on 2026-01-05
    assert snap.net_cash_flow == 0.0


def test_twr_invariant_to_external_deposit() -> None:
    # Day 1: Deposit 100M, no trades -> NAV=100M, daily_return=0, twr=0
    day1 = compute_portfolio_state(
        as_of_date=date(2026, 1, 2),
        cash_transactions=[{"id": 1, "tx_date": "2026-01-02", "tx_type": "DEPOSIT", "amount": 100_000_000}],
        trades=[],
        prices_by_symbol={},
    )
    assert day1.total_nav == pytest.approx(100_000_000.0)
    assert day1.daily_return == pytest.approx(0.0)

    # Day 2: Deposit another 100M, no trades -> NAV=200M, TWR must remain 0.0
    day2 = compute_portfolio_state(
        as_of_date=date(2026, 1, 3),
        cash_transactions=[
            {"id": 1, "tx_date": "2026-01-02", "tx_type": "DEPOSIT", "amount": 100_000_000},
            {"id": 2, "tx_date": "2026-01-03", "tx_type": "DEPOSIT", "amount": 100_000_000},
        ],
        trades=[],
        prices_by_symbol={},
        prev_nav=day1.total_nav,
        prev_twr=day1.twr_cumulative,
    )
    assert day2.net_cash_flow == pytest.approx(100_000_000.0)
    assert day2.daily_return == pytest.approx(0.0)
    assert day2.twr_cumulative == pytest.approx(0.0)


def test_oversell_raises_value_error() -> None:
    with pytest.raises(ValueError, match="Cannot sell"):
        compute_portfolio_state(
            as_of_date=date(2026, 1, 5),
            cash_transactions=[],
            trades=[
                {"id": 1, "trade_date": "2026-01-02", "symbol": "FPT", "side": "BUY", "quantity": 100, "price": 100_000},
                {"id": 2, "trade_date": "2026-01-03", "symbol": "FPT", "side": "SELL", "quantity": 200, "price": 110_000},
            ],
            prices_by_symbol={"FPT": 110_000},
        )


def test_margin_accounting_and_net_twr_after_interest() -> None:
    cash_txs = [
        {"id": 1, "tx_date": "2026-01-02", "tx_type": "DEPOSIT", "amount": 100_000_000},
    ]
    # Buy 120M worth of FUEVFVND with 0 fee -> 20M margin debt
    trades = [
        {
            "id": 1,
            "trade_date": "2026-01-02",
            "symbol": "FUEVFVND",
            "side": "BUY",
            "quantity": 4000,
            "price": 30_000,
            "fee": 0.0,
        }
    ]
    day1 = compute_portfolio_state(
        as_of_date=date(2026, 1, 2),
        cash_transactions=cash_txs,
        trades=trades,
        prices_by_symbol={"FUEVFVND": 30_000.0},
        margin_annual_rate=0.12,
        day_count_basis=365,
        vnindex_close=1200.0,
    )
    expected_interest_d1 = 20_000_000.0 * 0.12 / 365.0
    assert day1.cash_balance == pytest.approx(0.0)
    assert day1.margin_debt == pytest.approx(20_000_000.0)
    assert day1.total_assets == pytest.approx(120_000_000.0)
    assert day1.daily_margin_interest == pytest.approx(expected_interest_d1, abs=0.01)
    assert day1.total_nav == pytest.approx(100_000_000.0 - expected_interest_d1, abs=0.01)
    assert day1.equity_ratio == pytest.approx(day1.total_nav / 120_000_000.0, abs=1e-5)

    # Day 2: Price unchanged -> net return is purely negative margin interest drag
    day2 = compute_portfolio_state(
        as_of_date=date(2026, 1, 3),
        cash_transactions=cash_txs,
        trades=trades,
        prices_by_symbol={"FUEVFVND": 30_000.0},
        prev_nav=day1.total_nav,
        prev_twr=day1.twr_cumulative,
        margin_annual_rate=0.12,
        day_count_basis=365,
        prev_accrued_margin_interest=day1.accrued_margin_interest,
        vnindex_close=1212.0,
        prev_vnindex_close=1200.0,
    )
    assert day2.daily_return < 0.0
    assert day2.twr_cumulative < 0.0
    assert day2.accrued_margin_interest == pytest.approx(2 * expected_interest_d1, abs=0.02)
    assert day2.benchmark_vnindex_return == pytest.approx(0.01)

    db_row = day2.to_db_dict()
    assert db_row["margin_debt"] == pytest.approx(20_000_000.0)
    assert db_row["daily_margin_interest"] == pytest.approx(round(expected_interest_d1, 2))
    assert db_row["equity_ratio"] == pytest.approx(day2.equity_ratio)
    assert db_row["benchmark_vnindex_return"] == pytest.approx(0.01)


def _make_snapshot(
    holdings: list[tuple[str, float]],
    cash_balance: float,
    margin_debt: float = 0.0,
    nav_date: date = date(2026, 1, 10),
) -> DailyNavSnapshot:
    equity_value = sum(mv for _, mv in holdings)
    total_assets = cash_balance + equity_value
    total_nav = total_assets - margin_debt
    pos_list = [
        HoldingPosition(
            symbol=sym,
            quantity=1000,
            avg_cost=mv / 1000,
            total_cost=mv,
            last_close=mv / 1000,
            market_value=mv,
            unrealized_pnl=0.0,
            unrealized_pnl_pct=0.0,
            weight_pct=(mv / equity_value * 100.0) if equity_value > 0 else 0.0,
        )
        for sym, mv in holdings
    ]
    return DailyNavSnapshot(
        nav_date=nav_date,
        cash_balance=cash_balance,
        equity_value=equity_value,
        total_nav=total_nav,
        net_cash_flow=0.0,
        daily_return=0.0,
        twr_cumulative=0.0,
        realized_pnl=0.0,
        unrealized_pnl=0.0,
        vnindex_close=1250.0,
        holdings=pos_list,
        margin_debt=margin_debt,
        total_assets=total_assets,
        equity_ratio=(total_nav / total_assets) if total_assets > 0 else 0.0,
    )


def test_portfolio_allocation_compliance_risk_on_and_violations() -> None:
    # NAV = 100M, Margin = 20M (20%), Total Assets = 120M
    # Core = 40M (40%), Banks = ACB 10M + MBB 10M + TCB 5M = 25M (25%),
    # Other satellites = FPT 10M + HPG 10M + MWG 10M + SSI 10M + VNM 10M + Cash 5M
    snap = _make_snapshot(
        holdings=[
            ("FUEVFVND", 40_000_000),
            ("ACB", 10_000_000),
            ("MBB", 10_000_000),
            ("TCB", 5_000_000),
            ("FPT", 10_000_000),
            ("HPG", 10_000_000),
            ("MWG", 10_000_000),
            ("SSI", 10_000_000),
            ("VNM", 10_000_000),
        ],
        cash_balance=5_000_000,
        margin_debt=20_000_000,
    )
    comp = check_portfolio_allocation_compliance(
        snap,
        banking_symbols=["ACB", "MBB", "TCB"],
        market_regime="RISK_ON",
    )
    assert comp.core_pct == pytest.approx(40.0)
    assert comp.bank_pct == pytest.approx(25.0)
    assert comp.margin_pct == pytest.approx(20.0)
    assert comp.max_single_satellite_pct == pytest.approx(10.0)
    assert comp.is_compliant is True
    assert comp.rebalance_needed is False

    # Same portfolio in RISK_OFF violates banking (>0%) and margin (>0%)
    comp_off = check_portfolio_allocation_compliance(
        snap,
        banking_symbols=["ACB", "MBB", "TCB"],
        market_regime="RISK_OFF",
    )
    assert comp_off.bank_compliant is False
    assert comp_off.margin_compliant is False
    assert comp_off.rebalance_needed is True
    assert comp_off.is_compliant is False


def test_portfolio_allocation_compliance_risk_off_and_rebalance_triggers() -> None:
    # Pure defensive RISK_OFF: 40% Core, 0% Bank, 0% Margin, 60% Cash
    defensive_snap = _make_snapshot(
        holdings=[("FUEVFVND", 40_000_000)],
        cash_balance=60_000_000,
        margin_debt=0.0,
    )
    comp = check_portfolio_allocation_compliance(
        defensive_snap,
        banking_symbols=["ACB", "VCB"],
        market_regime="RISK_OFF",
    )
    assert comp.core_pct == pytest.approx(40.0)
    assert comp.bank_pct == pytest.approx(0.0)
    assert comp.margin_pct == pytest.approx(0.0)
    assert comp.is_compliant is True
    assert comp.rebalance_needed is False

    # Core deviation >= 5% (46%) and single satellite > 10% (FPT 12%)
    drifted_snap = _make_snapshot(
        holdings=[
            ("FUEVFVND", 46_000_000),
            ("ACB", 10_000_000),
            ("VCB", 10_000_000),
            ("FPT", 12_000_000),
        ],
        cash_balance=22_000_000,
        margin_debt=0.0,
    )
    comp_drifted = check_portfolio_allocation_compliance(
        drifted_snap,
        banking_symbols=["ACB", "VCB"],
        market_regime="NEUTRAL",
    )
    assert comp_drifted.core_compliant is False
    assert comp_drifted.single_satellite_compliant is False
    assert comp_drifted.oversized_satellites == ["FPT"]
    assert comp_drifted.rebalance_needed is True


def test_benchmark_comparison_and_max_drawdown() -> None:
    assert compute_max_drawdown([100.0, 120.0, 90.0, 110.0]) == pytest.approx(-0.25)

    rows = [
        {"daily_return": 0.0, "twr_cumulative": 0.0, "vnindex_close": 1000.0},
        {"daily_return": 0.10, "twr_cumulative": 0.10, "vnindex_close": 1050.0},
        {"daily_return": -0.05, "twr_cumulative": 0.045, "vnindex_close": 945.0},
        {"daily_return": 0.06, "twr_cumulative": 0.1077, "vnindex_close": 1020.0},
    ]
    cmp = compare_to_benchmark(rows)
    assert cmp.portfolio_return == pytest.approx(0.1077, abs=1e-6)
    assert cmp.benchmark_return == pytest.approx(0.02, abs=1e-6)
    assert cmp.excess_return == pytest.approx(0.0877, abs=1e-6)
    assert cmp.portfolio_max_drawdown == pytest.approx(-0.05, abs=1e-6)
    assert cmp.benchmark_max_drawdown == pytest.approx(-0.10, abs=1e-6)
    assert cmp.beta is not None
    assert cmp.observations == 4
