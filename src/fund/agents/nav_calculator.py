"""Portfolio NAV, average-cost holdings, Vietnam tax/fee, and TWR calculator."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import date, datetime
from typing import Any, Literal, Sequence

from fund.config import Settings, get_settings
from fund.db.repository import FundRepository

TradeSide = Literal["BUY", "SELL"]
CashTxType = Literal["DEPOSIT", "WITHDRAW", "DIVIDEND", "FEE"]


@dataclass(slots=True)
class HoldingPosition:
    """Open equity position valued with average-cost basis."""

    symbol: str
    quantity: float
    avg_cost: float
    total_cost: float
    last_close: float
    market_value: float
    unrealized_pnl: float
    unrealized_pnl_pct: float
    weight_pct: float = 0.0


@dataclass(slots=True)
class DailyNavSnapshot:
    """Daily portfolio NAV, PnL, and Time-Weighted Return snapshot."""

    nav_date: date
    cash_balance: float
    equity_value: float
    total_nav: float
    net_cash_flow: float
    daily_return: float
    twr_cumulative: float
    realized_pnl: float
    unrealized_pnl: float
    vnindex_close: float | None
    holdings: list[HoldingPosition]

    def to_db_dict(self) -> dict[str, Any]:
        """Convert to a dict matching public.portfolio_daily_nav columns."""
        return {
            "nav_date": self.nav_date.isoformat(),
            "cash_balance": round(self.cash_balance, 2),
            "equity_value": round(self.equity_value, 2),
            "total_nav": round(self.total_nav, 2),
            "net_cash_flow": round(self.net_cash_flow, 2),
            "daily_return": round(self.daily_return, 8),
            "twr_cumulative": round(self.twr_cumulative, 8),
            "realized_pnl": round(self.realized_pnl, 2),
            "unrealized_pnl": round(self.unrealized_pnl, 2),
            "vnindex_close": round(self.vnindex_close, 4) if self.vnindex_close is not None else None,
        }


def _parse_date(value: Any) -> date:
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    return date.fromisoformat(str(value)[:10])


def compute_trade_amounts(
    side: TradeSide,
    quantity: float,
    price: float,
    fee_rate: float = 0.0015,
    sell_tax_rate: float = 0.001,
    fee: float | None = None,
    tax: float | None = None,
) -> tuple[float, float, float]:
    """Return (fee, tax, total_amount) for a Vietnam equity trade.

    For BUY: total_amount = gross + fee (cash outflow), tax = 0.
    For SELL: total_amount = gross - fee - tax (net cash inflow), tax = 0.1% of gross.
    """
    if quantity <= 0:
        raise ValueError("Trade quantity must be positive.")
    if price <= 0:
        raise ValueError("Trade price must be positive.")

    gross = quantity * price
    computed_fee = round(gross * fee_rate, 2) if fee is None else round(float(fee), 2)
    if side == "BUY":
        computed_tax = 0.0 if tax is None else round(float(tax), 2)
        total_amount = round(gross + computed_fee + computed_tax, 2)
    elif side == "SELL":
        computed_tax = round(gross * sell_tax_rate, 2) if tax is None else round(float(tax), 2)
        total_amount = round(gross - computed_fee - computed_tax, 2)
    else:
        raise ValueError(f"Unsupported trade side: {side}")
    return computed_fee, computed_tax, total_amount


def compute_portfolio_state(
    as_of_date: date,
    cash_transactions: Sequence[dict[str, Any]],
    trades: Sequence[dict[str, Any]],
    prices_by_symbol: dict[str, float],
    prev_nav: float | None = None,
    prev_twr: float = 0.0,
    vnindex_close: float | None = None,
    fee_rate: float = 0.0015,
    sell_tax_rate: float = 0.001,
) -> DailyNavSnapshot:
    """Compute cash, average-cost holdings, PnL, and TWR as of a given date."""
    cash_balance = 0.0
    net_cash_flow = 0.0

    for tx in sorted(cash_transactions, key=lambda r: (_parse_date(r["tx_date"]), r.get("id", 0))):
        tx_dt = _parse_date(tx["tx_date"])
        if tx_dt > as_of_date:
            continue
        tx_type = str(tx["tx_type"]).upper()
        amount = float(tx["amount"])
        if tx_type == "DEPOSIT":
            cash_balance += amount
            if tx_dt == as_of_date:
                net_cash_flow += amount
        elif tx_type == "WITHDRAW":
            cash_balance -= amount
            if tx_dt == as_of_date:
                net_cash_flow -= amount
        elif tx_type == "DIVIDEND":
            cash_balance += amount
        elif tx_type == "FEE":
            cash_balance -= amount

    positions: dict[str, dict[str, float]] = {}
    realized_pnl = 0.0

    for tr in sorted(trades, key=lambda r: (_parse_date(r["trade_date"]), r.get("id", 0))):
        tr_dt = _parse_date(tr["trade_date"])
        if tr_dt > as_of_date:
            continue
        sym = str(tr["symbol"]).upper()
        side = str(tr["side"]).upper()
        qty = float(tr["quantity"])
        price = float(tr["price"])
        fee_val = float(tr["fee"]) if tr.get("fee") is not None else None
        tax_val = float(tr["tax"]) if tr.get("tax") is not None else None
        fee, tax, _ = compute_trade_amounts(
            side=side,  # type: ignore[arg-type]
            quantity=qty,
            price=price,
            fee_rate=fee_rate,
            sell_tax_rate=sell_tax_rate,
            fee=fee_val,
            tax=tax_val,
        )

        pos = positions.setdefault(sym, {"quantity": 0.0, "total_cost": 0.0})
        if side == "BUY":
            cost_added = qty * price + fee
            pos["quantity"] += qty
            pos["total_cost"] += cost_added
            cash_balance -= cost_added
        elif side == "SELL":
            if qty > pos["quantity"] + 1e-6:
                raise ValueError(
                    f"Cannot sell {qty} shares of {sym}; only {pos['quantity']} held."
                )
            avg_cost = pos["total_cost"] / pos["quantity"] if pos["quantity"] > 0 else 0.0
            cost_removed = avg_cost * qty
            net_proceeds = qty * price - fee - tax
            realized_pnl += net_proceeds - cost_removed
            pos["quantity"] -= qty
            pos["total_cost"] = max(0.0, pos["total_cost"] - cost_removed)
            if pos["quantity"] <= 1e-9:
                pos["quantity"] = 0.0
                pos["total_cost"] = 0.0
            cash_balance += net_proceeds

    holdings: list[HoldingPosition] = []
    equity_value = 0.0
    unrealized_pnl = 0.0

    for sym, pos in sorted(positions.items()):
        qty = pos["quantity"]
        if qty <= 0:
            continue
        total_cost = pos["total_cost"]
        avg_cost = total_cost / qty
        last_close = float(prices_by_symbol.get(sym, avg_cost))
        market_value = qty * last_close
        pos_unrealized = market_value - total_cost
        pos_unrealized_pct = (pos_unrealized / total_cost * 100.0) if total_cost > 0 else 0.0

        equity_value += market_value
        unrealized_pnl += pos_unrealized
        holdings.append(
            HoldingPosition(
                symbol=sym,
                quantity=qty,
                avg_cost=round(avg_cost, 2),
                total_cost=round(total_cost, 2),
                last_close=round(last_close, 2),
                market_value=round(market_value, 2),
                unrealized_pnl=round(pos_unrealized, 2),
                unrealized_pnl_pct=round(pos_unrealized_pct, 2),
            )
        )

    if equity_value > 0:
        for h in holdings:
            h.weight_pct = round((h.market_value / equity_value) * 100.0, 2)

    holdings.sort(key=lambda h: h.market_value, reverse=True)
    total_nav = cash_balance + equity_value

    if prev_nav is not None and (prev_nav + net_cash_flow) > 0:
        denom = prev_nav + net_cash_flow
        daily_return = (total_nav - denom) / denom
    else:
        daily_return = 0.0

    twr_cumulative = (1.0 + prev_twr) * (1.0 + daily_return) - 1.0

    return DailyNavSnapshot(
        nav_date=as_of_date,
        cash_balance=round(cash_balance, 2),
        equity_value=round(equity_value, 2),
        total_nav=round(total_nav, 2),
        net_cash_flow=round(net_cash_flow, 2),
        daily_return=daily_return,
        twr_cumulative=twr_cumulative,
        realized_pnl=round(realized_pnl, 2),
        unrealized_pnl=round(unrealized_pnl, 2),
        vnindex_close=vnindex_close,
        holdings=holdings,
    )


class NavCalculator:
    """Manages cash transactions, trade ledger entries, and daily NAV calculation."""

    def __init__(
        self,
        repository: FundRepository,
        settings: Settings | None = None,
    ) -> None:
        self.repository = repository
        self.settings = settings or get_settings()

    def record_cash_transaction(
        self,
        tx_date: date,
        tx_type: CashTxType,
        amount: float,
        currency: str = "VND",
        note: str | None = None,
    ) -> dict[str, Any]:
        """Validate and persist a cash transaction."""
        if amount <= 0:
            raise ValueError("Cash transaction amount must be positive.")
        payload = {
            "tx_date": tx_date.isoformat(),
            "tx_type": tx_type.upper(),
            "amount": round(float(amount), 2),
            "currency": currency.upper(),
            "note": note,
        }
        return self.repository.insert_cash_transaction(payload)

    def record_trade(
        self,
        trade_date: date,
        symbol: str,
        side: TradeSide,
        quantity: float,
        price: float,
        fee: float | None = None,
        tax: float | None = None,
        note: str | None = None,
    ) -> dict[str, Any]:
        """Compute Vietnam fees/taxes and persist a trade in trade_ledger."""
        sym = symbol.strip().upper()
        side_upper: TradeSide = side.strip().upper()  # type: ignore[assignment]
        computed_fee, computed_tax, total_amount = compute_trade_amounts(
            side=side_upper,
            quantity=quantity,
            price=price,
            fee_rate=self.settings.default_fee_rate,
            sell_tax_rate=self.settings.sell_tax_rate,
            fee=fee,
            tax=tax,
        )
        payload = {
            "trade_date": trade_date.isoformat(),
            "symbol": sym,
            "side": side_upper,
            "quantity": quantity,
            "price": price,
            "fee": computed_fee,
            "tax": computed_tax,
            "total_amount": total_amount,
            "note": note,
        }
        return self.repository.insert_trade(payload)

    def calculate_and_save_daily_nav(
        self,
        nav_date: date | None = None,
        persist: bool = True,
    ) -> DailyNavSnapshot:
        """Compute daily NAV from DB transactions, trades, and latest prices."""
        target_date = nav_date or date.today()
        cash_txs = self.repository.get_cash_transactions(end_date=target_date)
        trades = self.repository.get_trades(end_date=target_date)

        held_symbols = {str(t["symbol"]).upper() for t in trades}
        prices_by_symbol: dict[str, float] = {}
        for sym in held_symbols:
            rows = self.repository.get_prices(sym, end_date=target_date)
            if rows:
                prices_by_symbol[sym] = float(rows[-1]["close"])

        vnindex_rows = self.repository.get_prices("VNINDEX", end_date=target_date)
        vnindex_close = float(vnindex_rows[-1]["close"]) if vnindex_rows else None

        prior_navs = self.repository.get_daily_nav(end_date=target_date)
        prior_before = [
            row for row in prior_navs if _parse_date(row["nav_date"]) < target_date
        ]
        prev_nav = float(prior_before[-1]["total_nav"]) if prior_before else None
        prev_twr = (
            float(prior_before[-1]["twr_cumulative"] or 0.0) if prior_before else 0.0
        )

        snapshot = compute_portfolio_state(
            as_of_date=target_date,
            cash_transactions=cash_txs,
            trades=trades,
            prices_by_symbol=prices_by_symbol,
            prev_nav=prev_nav,
            prev_twr=prev_twr,
            vnindex_close=vnindex_close,
            fee_rate=self.settings.default_fee_rate,
            sell_tax_rate=self.settings.sell_tax_rate,
        )

        if persist:
            self.repository.upsert_daily_nav(snapshot.to_db_dict())
        return snapshot
