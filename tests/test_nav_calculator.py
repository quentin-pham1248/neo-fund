"""Unit tests for fund.agents.nav_calculator."""

from datetime import date

import pytest

from fund.agents.nav_calculator import (
    DailyNavSnapshot,
    HoldingPosition,
    NavCalculator,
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


def test_compute_trade_amounts_corporate_actions() -> None:
    for side in ("STOCK_DIVIDEND", "BONUS", "SPLIT"):
        fee, tax, total = compute_trade_amounts(side, 500, 0.0)  # type: ignore[arg-type]
        assert fee == 0.0
        assert tax == 0.0
        assert total == 0.0

        with pytest.raises(ValueError):
            compute_trade_amounts(side, 500, -100.0)  # type: ignore[arg-type]

    fee_r, tax_r, total_r = compute_trade_amounts("RIGHTS_ISSUE", 1000, 10_000)
    assert fee_r == 0.0
    assert tax_r == 0.0
    assert total_r == pytest.approx(10_000_000.0)

    fee_r2, tax_r2, total_r2 = compute_trade_amounts("RIGHTS_ISSUE", 1000, 10_000, fee=5_000.0)
    assert fee_r2 == pytest.approx(5_000.0)
    assert tax_r2 == 0.0
    assert total_r2 == pytest.approx(10_005_000.0)


def test_stock_dividend_bonus_split_and_rights_issue_avg_cost() -> None:
    cash_txs = [
        {"id": 1, "tx_date": "2026-01-02", "tx_type": "DEPOSIT", "amount": 100_000_000},
    ]
    trades = [
        # Buy 1000 @ 50,000 with 0 fee -> cost = 50M, avg_cost = 50,000, cash = 50M
        {"id": 1, "trade_date": "2026-01-02", "symbol": "FPT", "side": "BUY", "quantity": 1000, "price": 50_000, "fee": 0.0},
        # 25% stock dividend -> +250 shares at 0 cost -> total 1250 shares, avg_cost = 40,000, cash still 50M
        {"id": 2, "trade_date": "2026-01-10", "symbol": "FPT", "side": "STOCK_DIVIDEND", "quantity": 250, "price": 0.0},
        # Rights issue: 250 shares @ 12,000 (fee=0) -> +3M cost -> total 1500 shares, cost = 53M, cash = 47M
        {"id": 3, "trade_date": "2026-01-15", "symbol": "FPT", "side": "RIGHTS_ISSUE", "quantity": 250, "price": 12_000},
    ]

    snap = compute_portfolio_state(
        as_of_date=date(2026, 1, 15),
        cash_transactions=cash_txs,
        trades=trades,
        prices_by_symbol={"FPT": 40_000.0},
    )
    assert snap.cash_balance == pytest.approx(47_000_000.0)
    assert len(snap.holdings) == 1
    h = snap.holdings[0]
    assert h.quantity == pytest.approx(1500.0)
    assert h.total_cost == pytest.approx(53_000_000.0)
    assert h.avg_cost == pytest.approx(53_000_000.0 / 1500.0, abs=0.01)


def test_twr_smoothness_across_ex_date_and_execution_date_with_receivables() -> None:
    cash_txs = [
        {"id": 1, "tx_date": "2026-03-01", "tx_type": "DEPOSIT", "amount": 100_000_000},
    ]
    trades = [
        # Buy 1000 VNM @ 60,000 (0 fee) -> 60M equity, 40M cash -> NAV = 100M
        {"id": 1, "trade_date": "2026-03-01", "symbol": "VNM", "side": "BUY", "quantity": 1000, "price": 60_000, "fee": 0.0},
    ]
    events = [
        # Cash dividend 2,000/share + 20% stock dividend, ex_date=2026-03-10, execution_date=2026-03-25
        {
            "id": 10,
            "symbol": "VNM",
            "event_code": "DIV",
            "ex_date": "2026-03-10",
            "execution_date": "2026-03-25",
            "cash_dividend_per_share": 2_000.0,
            "stock_ratio": 0.20,
            "status": "PENDING",
        },
        # Ignored event should not affect receivables
        {
            "id": 11,
            "symbol": "VNM",
            "event_code": "DIV",
            "ex_date": "2026-03-10",
            "cash_dividend_per_share": 5_000.0,
            "status": "IGNORED",
        },
    ]

    # Day before ex_date: VNM = 60,000 -> NAV = 100M
    day1 = compute_portfolio_state(
        as_of_date=date(2026, 3, 9),
        cash_transactions=cash_txs,
        trades=trades,
        prices_by_symbol={"VNM": 60_000.0},
        corporate_events=events,
    )
    assert day1.total_nav == pytest.approx(100_000_000.0)
    assert day1.dividend_receivable == 0.0
    assert day1.stock_receivable_value == 0.0

    # On ex_date (2026-03-10): VNM reference price adjusts to (60,000 - 2,000) / 1.2 = 48,333.333333...
    # Holdings = 1000 * 48,333.333333 = 48,333,333.33
    # Stock receivable = 1000 * 0.2 * 48,333.333333 = 9,666,666.67 -> equity_value = 58,000,000
    # Dividend receivable = 1000 * 2,000 = 2,000,000
    # Total NAV = 40M cash + 58M equity + 2M div receivable = 100M -> TWR stays 0.0!
    ex_price = (60_000.0 - 2_000.0) / 1.2
    day2 = compute_portfolio_state(
        as_of_date=date(2026, 3, 10),
        cash_transactions=cash_txs,
        trades=trades,
        prices_by_symbol={"VNM": ex_price},
        prev_nav=day1.total_nav,
        prev_twr=day1.twr_cumulative,
        corporate_events=events,
    )
    assert day2.dividend_receivable == pytest.approx(2_000_000.0)
    assert day2.stock_receivable_value == pytest.approx(1000 * 0.2 * ex_price, abs=0.01)
    assert day2.equity_value == pytest.approx(58_000_000.0, abs=0.01)
    assert day2.total_nav == pytest.approx(100_000_000.0, abs=0.02)
    assert day2.daily_return == pytest.approx(0.0, abs=1e-7)
    assert day2.twr_cumulative == pytest.approx(0.0, abs=1e-7)

    # On execution_date (2026-03-25): events are applied into cash_txs & trades, status='APPLIED'
    cash_txs_paid = cash_txs + [
        {"id": 2, "tx_date": "2026-03-25", "tx_type": "DIVIDEND", "amount": 2_000_000.0, "note": "Auto cash dividend VNM"}
    ]
    trades_applied = trades + [
        {"id": 2, "trade_date": "2026-03-25", "symbol": "VNM", "side": "STOCK_DIVIDEND", "quantity": 200.0, "price": 0.0}
    ]
    events_applied = [{**events[0], "status": "APPLIED"}]
    day3 = compute_portfolio_state(
        as_of_date=date(2026, 3, 25),
        cash_transactions=cash_txs_paid,
        trades=trades_applied,
        prices_by_symbol={"VNM": ex_price},
        prev_nav=day2.total_nav,
        prev_twr=day2.twr_cumulative,
        corporate_events=events_applied,
    )
    assert day3.dividend_receivable == 0.0
    assert day3.stock_receivable_value == 0.0
    assert day3.cash_balance == pytest.approx(42_000_000.0)
    assert day3.equity_value == pytest.approx(58_000_000.0, abs=0.01)
    assert day3.total_nav == pytest.approx(100_000_000.0, abs=0.02)
    assert day3.daily_return == pytest.approx(0.0, abs=1e-7)


def test_apply_due_corporate_events() -> None:
    class FakeRepo:
        def __init__(self) -> None:
            self.cash_txs: list[dict] = []
            self.trades: list[dict] = [
                {"id": 1, "trade_date": "2026-03-01", "symbol": "MBB", "side": "BUY", "quantity": 2000, "price": 25_000, "fee": 0.0},
            ]
            self.events: list[dict] = [
                # Due cash dividend (PENDING) -> should auto-apply
                {
                    "id": 101,
                    "symbol": "MBB",
                    "event_code": "DIV",
                    "event_name": "Cash Dividend",
                    "ex_date": "2026-03-10",
                    "execution_date": "2026-03-20",
                    "cash_dividend_per_share": 500.0,
                    "stock_ratio": 0.0,
                    "issue_price": None,
                    "status": "PENDING",
                },
                # Due bonus shares (RECEIVABLE) -> should auto-apply as BONUS
                {
                    "id": 102,
                    "symbol": "MBB",
                    "event_code": "ISS",
                    "event_name": "Bonus Share Issue",
                    "ex_date": "2026-03-10",
                    "execution_date": "2026-03-20",
                    "cash_dividend_per_share": 0.0,
                    "stock_ratio": 0.15,
                    "issue_price": None,
                    "status": "RECEIVABLE",
                },
                # Due rights issue (has issue_price > 0) -> must stay PENDING
                {
                    "id": 103,
                    "symbol": "MBB",
                    "event_code": "ISS",
                    "event_name": "Rights Issue",
                    "ex_date": "2026-03-10",
                    "execution_date": "2026-03-20",
                    "cash_dividend_per_share": 0.0,
                    "stock_ratio": 0.25,
                    "issue_price": 12_000.0,
                    "status": "PENDING",
                },
                # Future execution_date -> must stay PENDING
                {
                    "id": 104,
                    "symbol": "MBB",
                    "event_code": "DIV",
                    "ex_date": "2026-03-10",
                    "execution_date": "2026-04-05",
                    "cash_dividend_per_share": 1_000.0,
                    "stock_ratio": 0.0,
                    "status": "PENDING",
                },
                # Vietcap-style rights issue (event_code='ISS', issue_price=None) -> must stay PENDING
                {
                    "id": 105,
                    "symbol": "MBB",
                    "event_code": "ISS",
                    "event_name": "Phát hành cổ phiếu - Quyền mua CP cho Cổ đông hiện hữu tỉ lệ 25.0%",
                    "ex_date": "2026-03-10",
                    "execution_date": "2026-03-20",
                    "cash_dividend_per_share": 0.0,
                    "stock_ratio": 0.25,
                    "issue_price": None,
                    "status": "PENDING",
                },
                # Vietcap-style ESOP / Private placement -> must NOT be auto-applied
                {
                    "id": 106,
                    "symbol": "MBB",
                    "event_code": "ISS",
                    "event_name": "Phát hành cổ phiếu - Phát hành cho CBCNV tỉ lệ 1.0%",
                    "ex_date": "2026-03-10",
                    "execution_date": "2026-03-20",
                    "cash_dividend_per_share": 0.0,
                    "stock_ratio": 0.01,
                    "issue_price": None,
                    "status": "PENDING",
                },
                {
                    "id": 107,
                    "symbol": "MBB",
                    "event_code": "ISS",
                    "event_name": "Phát hành cổ phiếu - Phát hành riêng lẻ tỉ lệ 2.0%",
                    "ex_date": "2026-03-10",
                    "execution_date": "2026-03-20",
                    "cash_dividend_per_share": 0.0,
                    "stock_ratio": 0.02,
                    "issue_price": None,
                    "status": "PENDING",
                },
            ]
            self.status_updates: list[tuple[int, str]] = []

        def get_corporate_events(self, end_date: date | None = None) -> list[dict]:
            return list(self.events)

        def get_trades(self, end_date: date | None = None) -> list[dict]:
            return list(self.trades)

        def get_cash_transactions(self, end_date: date | None = None) -> list[dict]:
            return list(self.cash_txs)

        def insert_cash_transaction(self, payload: dict) -> dict:
            self.cash_txs.append(payload)
            return payload

        def insert_trade(self, payload: dict) -> dict:
            self.trades.append(payload)
            return payload

        def update_corporate_event_status(self, event_id: int, status: str) -> dict:
            self.status_updates.append((event_id, status))
            for ev in self.events:
                if ev["id"] == event_id:
                    ev["status"] = status
                    return ev
            return {}

    repo = FakeRepo()
    calc = NavCalculator(repository=repo)  # type: ignore[arg-type]

    applied = calc.apply_due_corporate_events(as_of_date=date(2026, 3, 20))
    assert [ev["id"] for ev in applied] == [101, 102]
    assert repo.status_updates == [(101, "APPLIED"), (102, "APPLIED")]

    # Cash dividend inserted: 2000 * 500 = 1,000,000
    assert len(repo.cash_txs) == 1
    assert repo.cash_txs[0]["tx_type"] == "DIVIDEND"
    assert repo.cash_txs[0]["amount"] == pytest.approx(1_000_000.0)
    assert repo.cash_txs[0]["tx_date"] == "2026-03-20"

    # Bonus share trade inserted: 2000 * 0.15 = 300 shares at price 0
    assert len(repo.trades) == 2
    bonus_trade = repo.trades[1]
    assert bonus_trade["side"] == "BONUS"
    assert bonus_trade["quantity"] == pytest.approx(300.0)
    assert bonus_trade["price"] == 0.0
    assert bonus_trade["fee"] == 0.0

    # Rights issue (103), future dividend (104), and Vietcap-style ISS non-entitled events (105..107) remain PENDING
    assert repo.events[2]["status"] == "PENDING"
    assert repo.events[3]["status"] == "PENDING"
    assert repo.events[4]["status"] == "PENDING"
    assert repo.events[5]["status"] == "PENDING"
    assert repo.events[6]["status"] == "PENDING"


def test_non_entitled_iss_events_excluded_from_receivables() -> None:
    cash_txs = [
        {"id": 1, "tx_date": "2026-03-01", "tx_type": "DEPOSIT", "amount": 50_000_000},
    ]
    trades = [
        {"id": 1, "trade_date": "2026-03-01", "symbol": "MBB", "side": "BUY", "quantity": 1000, "price": 25_000, "fee": 0.0},
    ]
    events = [
        {
            "id": 201,
            "symbol": "MBB",
            "event_code": "ISS",
            "event_name": "Phát hành cổ phiếu - Quyền mua CP cho Cổ đông hiện hữu tỉ lệ 25.0%",
            "ex_date": "2026-03-10",
            "cash_dividend_per_share": 0.0,
            "stock_ratio": 0.25,
            "issue_price": None,
            "status": "PENDING",
        },
        {
            "id": 202,
            "symbol": "MBB",
            "event_code": "ISS",
            "event_name": "Phát hành cổ phiếu - Phát hành cho CBCNV tỉ lệ 1.0%",
            "ex_date": "2026-03-10",
            "cash_dividend_per_share": 0.0,
            "stock_ratio": 0.01,
            "issue_price": None,
            "status": "PENDING",
        },
        {
            "id": 203,
            "symbol": "MBB",
            "event_code": "ISS",
            "event_name": "Phát hành cổ phiếu - Phát hành riêng lẻ tỉ lệ 2.0%",
            "ex_date": "2026-03-10",
            "cash_dividend_per_share": 0.0,
            "stock_ratio": 0.02,
            "issue_price": None,
            "status": "PENDING",
        },
        {
            "id": 204,
            "symbol": "MBB",
            "event_code": "ISS",
            "event_name": "Phát hành cổ phiếu - Chuyển từ trái phiếu chuyển đổi tỉ lệ 0.5%",
            "ex_date": "2026-03-10",
            "cash_dividend_per_share": 0.0,
            "stock_ratio": 0.005,
            "issue_price": None,
            "status": "PENDING",
        },
    ]

    snap = compute_portfolio_state(
        as_of_date=date(2026, 3, 12),
        cash_transactions=cash_txs,
        trades=trades,
        prices_by_symbol={"MBB": 25_000.0},
        corporate_events=events,
    )
    assert snap.stock_receivable_value == 0.0
    assert snap.equity_value == pytest.approx(25_000_000.0)
    assert snap.total_nav == pytest.approx(50_000_000.0)


def test_calculate_and_save_daily_nav_accumulates_margin_interest() -> None:
    class _FakeRepo:
        def __init__(self) -> None:
            self.navs: dict[str, dict[str, object]] = {}

        def get_cash_transactions(self, end_date: date | None = None) -> list[dict[str, object]]:
            return [{"id": 1, "tx_date": "2026-01-02", "tx_type": "DEPOSIT", "amount": 100_000_000.0}]

        def get_trades(self, end_date: date | None = None) -> list[dict[str, object]]:
            return [
                {
                    "id": 1,
                    "trade_date": "2026-01-02",
                    "symbol": "FUEVFVND",
                    "side": "BUY",
                    "quantity": 4000,
                    "price": 30_000.0,
                    "fee": 0.0,
                    "tax": 0.0,
                }
            ]

        def get_corporate_events(self, end_date: date | None = None) -> list[dict[str, object]]:
            return []

        def get_prices(self, symbol: str, end_date: date | None = None) -> list[dict[str, object]]:
            if symbol == "FUEVFVND":
                return [{"trade_date": "2026-01-02", "close": 30_000.0}]
            if symbol == "VNINDEX":
                return [{"trade_date": "2026-01-02", "close": 1200.0}]
            return []

        def get_daily_nav(self, end_date: date | None = None) -> list[dict[str, object]]:
            end_iso = end_date.isoformat() if end_date else None
            rows = [
                row for dt, row in sorted(self.navs.items()) if end_iso is None or dt <= end_iso
            ]
            return rows

        def upsert_daily_nav(self, nav: dict[str, object]) -> dict[str, object]:
            self.navs[str(nav["nav_date"])] = dict(nav)
            return dict(nav)

    repo = _FakeRepo()
    calc = NavCalculator(repo, margin_annual_rate=0.12)  # type: ignore[arg-type]

    d1 = calc.calculate_and_save_daily_nav(nav_date=date(2026, 1, 2), persist=True)
    d2 = calc.calculate_and_save_daily_nav(nav_date=date(2026, 1, 3), persist=True)

    expected_daily = 20_000_000.0 * 0.12 / 365.0
    assert d1.accrued_margin_interest == pytest.approx(expected_daily, abs=0.01)
    assert d2.accrued_margin_interest == pytest.approx(2 * expected_daily, abs=0.02)
    assert d2.total_nav == pytest.approx(100_000_000.0 - 2 * expected_daily, abs=0.02)

