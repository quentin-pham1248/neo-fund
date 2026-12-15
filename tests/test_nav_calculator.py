"""Unit tests for fund.agents.nav_calculator."""

from datetime import date

import pytest

from fund.agents.nav_calculator import compute_portfolio_state, compute_trade_amounts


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
