"""Portfolio NAV, average-cost holdings, Vietnam tax/fee, and TWR calculator."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime
from typing import Any, Literal, Sequence

from fund.config import Settings, get_settings
from fund.db.repository import FundRepository

TradeSide = Literal[
    "BUY",
    "SELL",
    "STOCK_DIVIDEND",
    "BONUS",
    "SPLIT",
    "RIGHTS_ISSUE",
]
SleeveType = Literal["CORE", "SATELLITE"]
VALID_SLEEVES: tuple[SleeveType, ...] = ("CORE", "SATELLITE")
_RECEIVING_SIDES = ("BUY", "STOCK_DIVIDEND", "BONUS", "SPLIT", "RIGHTS_ISSUE")
_ZERO_COST_SIDES = ("STOCK_DIVIDEND", "BONUS", "SPLIT")
CashTxType = Literal[
    "DEPOSIT",
    "WITHDRAW",
    "DIVIDEND",
    "FEE",
    "MARGIN_INTEREST",
    "INTERNAL_TRANSFER_IN",
    "INTERNAL_TRANSFER_OUT",
]
MarketRegimeType = Literal["RISK_ON", "NEUTRAL", "RISK_OFF"]


def _normalize_sleeve(value: Any, default: SleeveType = "SATELLITE") -> SleeveType:
    """Normalize a sleeve string to 'CORE' or 'SATELLITE'."""
    if value is None or str(value).strip() == "":
        return default
    norm = str(value).strip().upper()
    if norm not in VALID_SLEEVES:
        raise ValueError(f"Unsupported sleeve: {value}. Must be one of {VALID_SLEEVES}.")
    return norm  # type: ignore[return-value]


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
    sleeve: SleeveType = "SATELLITE"


@dataclass(slots=True)
class DailyNavSnapshot:
    """Daily portfolio NAV, margin, PnL, and Time-Weighted Return snapshot."""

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
    margin_debt: float = 0.0
    daily_margin_interest: float = 0.0
    accrued_margin_interest: float = 0.0
    total_assets: float = 0.0
    equity_ratio: float = 0.0
    benchmark_vnindex_return: float | None = None
    dividend_receivable: float = 0.0
    stock_receivable_value: float = 0.0
    fuevfvnd_close: float | None = None
    benchmark_fuevfvnd_return: float | None = None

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
            "margin_debt": round(self.margin_debt, 2),
            "daily_margin_interest": round(self.daily_margin_interest, 2),
            "equity_ratio": round(self.equity_ratio, 6),
            "benchmark_vnindex_return": (
                round(self.benchmark_vnindex_return, 8)
                if self.benchmark_vnindex_return is not None
                else None
            ),
        }


@dataclass(slots=True)
class SleeveDailyNavSnapshot:
    """Daily NAV snapshot for a single sleeve (CORE or SATELLITE)."""

    nav_date: date
    sleeve: SleeveType
    cash_balance: float
    equity_value: float
    total_nav: float
    net_cash_flow: float
    daily_return: float
    twr_cumulative: float
    realized_pnl: float
    unrealized_pnl: float
    margin_debt: float = 0.0
    daily_margin_interest: float = 0.0
    accrued_margin_interest: float = 0.0
    equity_ratio: float = 0.0
    weight_in_fund_pct: float = 0.0
    contribution_to_fund_return: float = 0.0
    vnindex_close: float | None = None
    benchmark_vnindex_return: float | None = None
    fuevfvnd_close: float | None = None
    benchmark_fuevfvnd_return: float | None = None
    holdings: list[HoldingPosition] = field(default_factory=list)
    dividend_receivable: float = 0.0
    stock_receivable_value: float = 0.0

    def to_db_dict(self) -> dict[str, Any]:
        """Convert to a dict matching public.portfolio_sleeve_daily_nav columns."""
        return {
            "nav_date": self.nav_date.isoformat(),
            "sleeve": self.sleeve,
            "cash_balance": round(self.cash_balance, 2),
            "equity_value": round(self.equity_value, 2),
            "total_nav": round(self.total_nav, 2),
            "net_cash_flow": round(self.net_cash_flow, 2),
            "daily_return": round(self.daily_return, 8),
            "twr_cumulative": round(self.twr_cumulative, 8),
            "realized_pnl": round(self.realized_pnl, 2),
            "unrealized_pnl": round(self.unrealized_pnl, 2),
            "margin_debt": round(self.margin_debt, 2),
            "daily_margin_interest": round(self.daily_margin_interest, 2),
            "equity_ratio": round(self.equity_ratio, 6),
            "weight_in_fund_pct": round(self.weight_in_fund_pct, 4),
            "contribution_to_fund_return": round(self.contribution_to_fund_return, 8),
            "vnindex_close": round(self.vnindex_close, 4) if self.vnindex_close is not None else None,
            "benchmark_vnindex_return": (
                round(self.benchmark_vnindex_return, 8)
                if self.benchmark_vnindex_return is not None
                else None
            ),
            "fuevfvnd_close": (
                round(self.fuevfvnd_close, 4) if self.fuevfvnd_close is not None else None
            ),
            "benchmark_fuevfvnd_return": (
                round(self.benchmark_fuevfvnd_return, 8)
                if self.benchmark_fuevfvnd_return is not None
                else None
            ),
        }


@dataclass(slots=True)
class LayerAttributionSummary:
    """Multi-layer performance attribution comparing Total, Core, Satellite, VNINDEX, and FUEVFVND."""

    start_date: date | None
    end_date: date | None
    observations: int
    total_twr: float
    core_twr: float
    sat_twr: float
    vnindex_return: float
    fuevfvnd_return: float
    core_vs_vnindex: float
    core_vs_fuevfvnd: float
    satellite_value_add_twr: float
    core_contribution_sum: float
    sat_contribution_sum: float


@dataclass(slots=True)
class PortfolioAllocationCompliance:
    """Core-Satellite allocation and margin compliance check against fund rules."""

    market_regime: MarketRegimeType
    core_symbol: str
    core_pct: float
    core_target_pct: float
    core_deviation_pct: float
    bank_pct: float
    bank_target_min_pct: float
    bank_target_max_pct: float
    bank_deviation_pct: float
    other_satellite_pct: float
    cash_pct: float
    margin_pct: float
    max_margin_allowed_pct: float
    max_single_satellite_symbol: str | None
    max_single_satellite_pct: float
    single_satellite_limit_pct: float
    oversized_satellites: list[str] = field(default_factory=list)
    core_compliant: bool = True
    bank_compliant: bool = True
    single_satellite_compliant: bool = True
    margin_compliant: bool = True
    rebalance_needed: bool = False
    is_compliant: bool = True
    violations: list[str] = field(default_factory=list)
    sat_sleeve_pct: float = 0.0
    sat_target_pct: float = 60.0
    total_bank_pct: float = 0.0
    core_basket_drift: dict[str, float] = field(default_factory=dict)
    core_mode: str = "SINGLE"


@dataclass(slots=True)
class BenchmarkComparison:
    """Portfolio performance and drawdown comparison against VNINDEX."""

    portfolio_return: float
    benchmark_return: float
    excess_return: float
    alpha: float
    beta: float | None
    portfolio_max_drawdown: float
    benchmark_max_drawdown: float
    observations: int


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
    """Return (fee, tax, total_amount) for a Vietnam equity trade or corporate action.

    For BUY: total_amount = gross + fee (cash outflow), tax = 0.
    For SELL: total_amount = gross - fee - tax (net cash inflow), tax = 0.1% of gross.
    For STOCK_DIVIDEND, BONUS, SPLIT: price may be 0; fee = 0, tax = 0, total_amount = 0.
    For RIGHTS_ISSUE: subscription outflow; fee defaults to 0.0 if None, tax = 0.0.
    """
    if quantity <= 0:
        raise ValueError("Trade quantity must be positive.")

    if side in _ZERO_COST_SIDES:
        if price < 0:
            raise ValueError("Trade price cannot be negative.")
        return 0.0, 0.0, 0.0

    if price <= 0:
        raise ValueError("Trade price must be positive.")

    gross = quantity * price
    if side == "BUY":
        computed_fee = round(gross * fee_rate, 2) if fee is None else round(float(fee), 2)
        computed_tax = 0.0 if tax is None else round(float(tax), 2)
        total_amount = round(gross + computed_fee + computed_tax, 2)
    elif side == "RIGHTS_ISSUE":
        computed_fee = 0.0 if fee is None else round(float(fee), 2)
        computed_tax = 0.0 if tax is None else round(float(tax), 2)
        total_amount = round(gross + computed_fee + computed_tax, 2)
    elif side == "SELL":
        computed_fee = round(gross * fee_rate, 2) if fee is None else round(float(fee), 2)
        computed_tax = round(gross * sell_tax_rate, 2) if tax is None else round(float(tax), 2)
        total_amount = round(gross - computed_fee - computed_tax, 2)
    else:
        raise ValueError(f"Unsupported trade side: {side}")
    return computed_fee, computed_tax, total_amount


def _quantity_held_before(
    trades: Sequence[dict[str, Any]],
    symbol: str,
    ex_date: date,
    sleeve: SleeveType | None = None,
) -> float:
    """Return net share quantity held strictly before ex_date for a symbol (optionally scoped to a sleeve)."""
    qty = 0.0
    sym_upper = symbol.upper()
    for tr in sorted(trades, key=lambda r: (_parse_date(r["trade_date"]), r.get("id", 0))):
        if str(tr["symbol"]).upper() != sym_upper:
            continue
        if sleeve is not None and _normalize_sleeve(tr.get("sleeve")) != sleeve:
            continue
        if _parse_date(tr["trade_date"]) >= ex_date:
            continue
        side = str(tr["side"]).upper()
        tr_qty = float(tr["quantity"])
        if side in _RECEIVING_SIDES:
            qty += tr_qty
        elif side == "SELL":
            qty = max(0.0, qty - tr_qty)
    return qty


def _is_dividend_paid_in_cash(
    cash_transactions: Sequence[dict[str, Any]],
    symbol: str,
    ex_date: date,
    as_of_date: date,
    sleeve: SleeveType | None = None,
) -> bool:
    """Return True if a DIVIDEND cash transaction for symbol was already recorded on/after ex_date."""
    sym_upper = symbol.upper()
    for tx in cash_transactions:
        if str(tx.get("tx_type", "")).upper() != "DIVIDEND":
            continue
        if sleeve is not None and _normalize_sleeve(tx.get("sleeve")) != sleeve:
            continue
        tx_dt = _parse_date(tx["tx_date"])
        if ex_date <= tx_dt <= as_of_date:
            note = str(tx.get("note") or "").upper()
            if sym_upper in note:
                return True
    return False


_NON_ENTITLED_STOCK_KEYWORDS: tuple[str, ...] = (
    "QUYỀN MUA",
    "RIGHTS",
    "CBCNV",
    "ESOP",
    "NGƯỜI LAO ĐỘNG",
    "EMPLOYEE",
    "RIÊNG LẺ",
    "PRIVATE PLACEMENT",
    "TRÁI PHIẾU",
    "TRÁI CHỦ",
    "CONVERTIBLE",
    "ĐẤU GIÁ",
    "AUCTION",
    "SÁP NHẬP",
    "MERGER",
)


def _is_entitled_free_stock_event(ev: dict[str, Any]) -> bool:
    """Return True only for free share distributions (stock dividend, bonus, split).

    Excludes rights issues (even when Vietcap IQ omits issue_price) and dilutive
    issuances not distributed pro-rata to existing shareholders (ESOP, private
    placements, convertible bond conversions, auctions, mergers).
    """
    stock_ratio = float(ev.get("stock_ratio") or 0.0)
    if stock_ratio <= 0:
        return False

    event_code = str(ev.get("event_code") or "").strip().upper()
    if event_code == "RIGHTS_ISSUE":
        return False

    issue_price = ev.get("issue_price")
    if issue_price is not None and float(issue_price) > 0:
        return False

    event_name_upper = str(ev.get("event_name") or "").upper()
    if any(kw in event_name_upper for kw in _NON_ENTITLED_STOCK_KEYWORDS):
        return False

    return True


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
    margin_annual_rate: float = 0.12,
    day_count_basis: int = 365,
    prev_accrued_margin_interest: float = 0.0,
    prev_vnindex_close: float | None = None,
    corporate_events: Sequence[dict[str, Any]] = (),
    sleeve: SleeveType | None = None,
    fuevfvnd_close: float | None = None,
    prev_fuevfvnd_close: float | None = None,
) -> DailyNavSnapshot:
    """Compute cash, margin debt, accrued interest, holdings, PnL, and net TWR.

    When ``sleeve`` is ``None`` (fund level), positions are tracked independently
    per ``(sleeve, symbol)`` and matching INTERNAL_TRANSFER_IN/OUT rows cancel out.
    When ``sleeve`` is ``"CORE"`` or ``"SATELLITE"``, transactions/trades are filtered
    to that sleeve and internal transfers count toward sleeve ``net_cash_flow`` (TWR-neutral).
    """
    if day_count_basis <= 0:
        raise ValueError("day_count_basis must be positive.")

    sleeve_filter: SleeveType | None = _normalize_sleeve(sleeve) if sleeve is not None else None

    raw_cash = 0.0
    net_cash_flow = 0.0

    for tx in sorted(cash_transactions, key=lambda r: (_parse_date(r["tx_date"]), r.get("id", 0))):
        tx_dt = _parse_date(tx["tx_date"])
        if tx_dt > as_of_date:
            continue
        if sleeve_filter is not None and _normalize_sleeve(tx.get("sleeve")) != sleeve_filter:
            continue
        tx_type = str(tx["tx_type"]).upper()
        amount = float(tx["amount"])
        if tx_type in ("DEPOSIT", "INTERNAL_TRANSFER_IN"):
            raw_cash += amount
            if tx_dt == as_of_date:
                net_cash_flow += amount
        elif tx_type in ("WITHDRAW", "INTERNAL_TRANSFER_OUT"):
            raw_cash -= amount
            if tx_dt == as_of_date:
                net_cash_flow -= amount
        elif tx_type == "DIVIDEND":
            raw_cash += amount
        elif tx_type in ("FEE", "MARGIN_INTEREST"):
            raw_cash -= amount

    positions: dict[tuple[SleeveType, str], dict[str, float]] = {}
    realized_pnl = 0.0

    for tr in sorted(trades, key=lambda r: (_parse_date(r["trade_date"]), r.get("id", 0))):
        tr_dt = _parse_date(tr["trade_date"])
        if tr_dt > as_of_date:
            continue
        tr_sleeve = _normalize_sleeve(tr.get("sleeve"))
        if sleeve_filter is not None and tr_sleeve != sleeve_filter:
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

        pos = positions.setdefault((tr_sleeve, sym), {"quantity": 0.0, "total_cost": 0.0})
        if side in ("BUY", "RIGHTS_ISSUE"):
            cost_added = qty * price + fee
            pos["quantity"] += qty
            pos["total_cost"] += cost_added
            if cost_added > 0:
                raw_cash -= cost_added
        elif side in _ZERO_COST_SIDES:
            pos["quantity"] += qty
        elif side == "SELL":
            if qty > pos["quantity"] + 1e-6:
                raise ValueError(
                    f"Cannot sell {qty} shares of {sym} in {tr_sleeve}; only {pos['quantity']} held."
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
            raw_cash += net_proceeds

    holdings: list[HoldingPosition] = []
    equity_value = 0.0
    unrealized_pnl = 0.0

    for (pos_sleeve, sym), pos in sorted(positions.items()):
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
                sleeve=pos_sleeve,
            )
        )

    if equity_value > 0:
        for h in holdings:
            h.weight_pct = round((h.market_value / equity_value) * 100.0, 2)

    holdings.sort(key=lambda h: h.market_value, reverse=True)

    dividend_receivable = 0.0
    stock_receivable_value = 0.0
    target_sleeves: tuple[SleeveType, ...] = (sleeve_filter,) if sleeve_filter is not None else VALID_SLEEVES
    for ev in corporate_events:
        status = str(ev.get("status", "PENDING")).upper()
        if status in ("IGNORED", "APPLIED"):
            continue
        ex_raw = ev.get("ex_date")
        if ex_raw is None:
            continue
        ex_dt = _parse_date(ex_raw)
        if ex_dt > as_of_date:
            continue

        sym = str(ev["symbol"]).upper()
        cash_div = float(ev.get("cash_dividend_per_share") or 0.0)
        is_free_stock = _is_entitled_free_stock_event(ev)
        stock_ratio = float(ev.get("stock_ratio") or 0.0)

        for slv in target_sleeves:
            entitled_qty = _quantity_held_before(trades, sym, ex_dt, sleeve=slv)
            if entitled_qty <= 0:
                continue

            if cash_div > 0 and not _is_dividend_paid_in_cash(
                cash_transactions, sym, ex_dt, as_of_date, sleeve=slv
            ):
                dividend_receivable += entitled_qty * cash_div

            if is_free_stock:
                pos_info = positions.get((slv, sym))
                fallback_price = (
                    pos_info["total_cost"] / pos_info["quantity"]
                    if pos_info and pos_info["quantity"] > 0
                    else 0.0
                )
                last_close = float(prices_by_symbol.get(sym, fallback_price))
                stock_receivable_value += entitled_qty * stock_ratio * last_close

    equity_value += stock_receivable_value
    cash_balance = max(0.0, raw_cash)
    margin_debt = max(0.0, -raw_cash)
    total_assets = cash_balance + equity_value + dividend_receivable

    daily_margin_interest = (
        margin_debt * (margin_annual_rate / day_count_basis)
        if margin_debt > 0 and margin_annual_rate > 0
        else 0.0
    )
    accrued_margin_interest = prev_accrued_margin_interest + daily_margin_interest
    total_nav = total_assets - margin_debt - accrued_margin_interest
    equity_ratio = (total_nav / total_assets) if total_assets > 0 else 0.0

    if prev_nav is not None and (prev_nav + net_cash_flow) > 0:
        denom = prev_nav + net_cash_flow
        daily_return = (total_nav - denom) / denom
    else:
        daily_return = 0.0

    twr_cumulative = (1.0 + prev_twr) * (1.0 + daily_return) - 1.0

    benchmark_vnindex_return: float | None = None
    if (
        vnindex_close is not None
        and prev_vnindex_close is not None
        and prev_vnindex_close > 0
    ):
        benchmark_vnindex_return = (vnindex_close / prev_vnindex_close) - 1.0

    benchmark_fuevfvnd_return: float | None = None
    if (
        fuevfvnd_close is not None
        and prev_fuevfvnd_close is not None
        and prev_fuevfvnd_close > 0
    ):
        benchmark_fuevfvnd_return = (fuevfvnd_close / prev_fuevfvnd_close) - 1.0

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
        margin_debt=round(margin_debt, 2),
        daily_margin_interest=round(daily_margin_interest, 2),
        accrued_margin_interest=round(accrued_margin_interest, 2),
        total_assets=round(total_assets, 2),
        equity_ratio=round(equity_ratio, 6),
        benchmark_vnindex_return=benchmark_vnindex_return,
        dividend_receivable=round(dividend_receivable, 2),
        stock_receivable_value=round(stock_receivable_value, 2),
        fuevfvnd_close=fuevfvnd_close,
        benchmark_fuevfvnd_return=benchmark_fuevfvnd_return,
    )


def check_portfolio_allocation_compliance(
    snapshot: DailyNavSnapshot,
    banking_symbols: Sequence[str] = (),
    core_symbol: str = "FUEVFVND",
    market_regime: str = "NEUTRAL",
    core_target_pct: float = 40.0,
    bank_min_pct: float = 20.0,
    bank_max_pct: float = 30.0,
    single_satellite_limit_pct: float = 10.0,
    max_margin_pct: float = 40.0,
    rebalance_threshold_pct: float = 5.0,
    core_targets: Sequence[dict[str, Any]] | None = None,
    sleeve_snapshots: dict[str, Any] | None = None,
    sat_target_pct: float = 60.0,
) -> PortfolioAllocationCompliance:
    """Check portfolio weights and margin usage against Core-Satellite fund rules.

    In dual-sleeve mode (activated when ``core_targets``, ``sleeve_snapshots``, or any
    holding with ``sleeve='CORE'`` is present):
    - Single-stock 10% cap and RISK_OFF (bank = 0%) apply ONLY to SATELLITE, NEVER to CORE.
    - Controls the 40:60 target ratio between CORE (40% NAV) and SATELLITE (60% NAV).
    - Tracks total_bank_pct (CORE + SATELLITE, informational only) and per-stock drift
      inside CORE vs its target weight (default 10% equal-weight).
    """
    regime_upper = market_regime.strip().upper()
    if regime_upper not in ("RISK_ON", "NEUTRAL", "RISK_OFF"):
        raise ValueError(f"Unsupported market regime: {market_regime}")
    regime: MarketRegimeType = regime_upper  # type: ignore[assignment]

    has_core_holdings = any(
        str(getattr(h, "sleeve", "SATELLITE")).upper() == "CORE" for h in snapshot.holdings
    )
    is_dual_sleeve = bool(core_targets) or bool(sleeve_snapshots) or has_core_holdings

    nav = snapshot.total_nav
    cash_pct = (snapshot.cash_balance / nav * 100.0) if nav > 0 else 0.0
    margin_pct = (snapshot.margin_debt / nav * 100.0) if nav > 0 else 0.0

    core_basket_drift: dict[str, float] = {}
    sat_sleeve_pct = 0.0
    total_bank_pct = 0.0

    if is_dual_sleeve:
        target_map: dict[str, float] = {}
        core_bank_set: set[str] = set()
        basket_label = "CORE_BASKET"
        if core_targets:
            basket_label = str(core_targets[0].get("basket_id") or basket_label)
            for row in core_targets:
                sym = str(row.get("symbol") or "").strip().upper()
                if not sym:
                    continue
                target_map[sym] = float(row.get("target_weight") or 0.0) * 100.0
                if row.get("is_bank"):
                    core_bank_set.add(sym)

        bank_set = {s.strip().upper() for s in banking_symbols if s.strip()}
        all_bank_set = bank_set | core_bank_set

        core_equity = 0.0
        core_mv_by_symbol: dict[str, float] = {}
        bank_value = 0.0
        total_bank_value = 0.0
        other_satellite_value = 0.0
        max_sat_sym: str | None = None
        max_sat_pct = 0.0
        oversized_satellites: list[str] = []

        for h in snapshot.holdings:
            sym = h.symbol.upper()
            h_sleeve = str(getattr(h, "sleeve", "SATELLITE")).upper()
            if sym in all_bank_set:
                total_bank_value += h.market_value

            if h_sleeve == "CORE":
                core_equity += h.market_value
                core_mv_by_symbol[sym] = core_mv_by_symbol.get(sym, 0.0) + h.market_value
                continue

            # SATELLITE-only rules: single-stock cap & bank allocation
            if sym in bank_set:
                bank_value += h.market_value
            else:
                other_satellite_value += h.market_value

            pct_of_nav = (h.market_value / nav * 100.0) if nav > 0 else 0.0
            if pct_of_nav > max_sat_pct:
                max_sat_pct = pct_of_nav
                max_sat_sym = sym
            if pct_of_nav > single_satellite_limit_pct + 1e-6:
                oversized_satellites.append(sym)

        if sleeve_snapshots and "CORE" in sleeve_snapshots:
            core_snap = sleeve_snapshots["CORE"]
            core_value = float(_extract_field(core_snap, "total_nav") or 0.0)
        else:
            core_value = core_equity

        if sleeve_snapshots and "SATELLITE" in sleeve_snapshots:
            sat_snap = sleeve_snapshots["SATELLITE"]
            sat_value = float(_extract_field(sat_snap, "total_nav") or 0.0)
        else:
            sat_value = max(0.0, nav - core_value) if nav > 0 else 0.0

        core_pct = (core_value / nav * 100.0) if nav > 0 else 0.0
        sat_sleeve_pct = (sat_value / nav * 100.0) if nav > 0 else 0.0
        bank_pct = (bank_value / nav * 100.0) if nav > 0 else 0.0
        total_bank_pct = (total_bank_value / nav * 100.0) if nav > 0 else 0.0
        other_sat_pct = (other_satellite_value / nav * 100.0) if nav > 0 else 0.0

        core_deviation = core_pct - core_target_pct
        sat_deviation = sat_sleeve_pct - sat_target_pct
        core_compliant = (
            abs(core_deviation) < rebalance_threshold_pct
            and abs(sat_deviation) < rebalance_threshold_pct
        )

        # Compute per-stock drift inside CORE vs target weight (default 10% EW)
        drift_symbols = sorted(set(target_map.keys()) | set(core_mv_by_symbol.keys()))
        for sym in drift_symbols:
            actual_w = (core_mv_by_symbol.get(sym, 0.0) / core_equity * 100.0) if core_equity > 0 else 0.0
            target_w = target_map.get(sym, 10.0)
            core_basket_drift[sym] = round(actual_w - target_w, 2)

        core_sym = basket_label
        core_mode = "BASKET"
    else:
        core_sym = core_symbol.strip().upper()
        bank_set = {s.strip().upper() for s in banking_symbols if s.strip()} - {core_sym}

        core_value = 0.0
        bank_value = 0.0
        other_satellite_value = 0.0
        max_sat_sym = None
        max_sat_pct = 0.0
        oversized_satellites = []

        for h in snapshot.holdings:
            sym = h.symbol.upper()
            if sym == core_sym:
                core_value += h.market_value
                continue

            if sym in bank_set:
                bank_value += h.market_value
            else:
                other_satellite_value += h.market_value

            pct_of_nav = (h.market_value / nav * 100.0) if nav > 0 else 0.0
            if pct_of_nav > max_sat_pct:
                max_sat_pct = pct_of_nav
                max_sat_sym = sym
            if pct_of_nav > single_satellite_limit_pct + 1e-6:
                oversized_satellites.append(sym)

        core_pct = (core_value / nav * 100.0) if nav > 0 else 0.0
        bank_pct = (bank_value / nav * 100.0) if nav > 0 else 0.0
        total_bank_pct = bank_pct
        other_sat_pct = (other_satellite_value / nav * 100.0) if nav > 0 else 0.0
        sat_sleeve_pct = max(0.0, 100.0 - core_pct) if nav > 0 else 0.0

        core_deviation = core_pct - core_target_pct
        sat_deviation = 0.0
        core_compliant = abs(core_deviation) < rebalance_threshold_pct
        core_mode = "SINGLE"

    eff_bank_min = 0.0 if regime == "RISK_OFF" else bank_min_pct
    eff_bank_max = 0.0 if regime == "RISK_OFF" else bank_max_pct
    if bank_pct < eff_bank_min:
        bank_deviation = bank_pct - eff_bank_min
    elif bank_pct > eff_bank_max:
        bank_deviation = bank_pct - eff_bank_max
    else:
        bank_deviation = 0.0

    if regime == "RISK_OFF":
        bank_compliant = bank_pct <= 1e-6
    else:
        bank_compliant = (eff_bank_min - 1e-6) <= bank_pct <= (eff_bank_max + 1e-6)

    single_satellite_compliant = len(oversized_satellites) == 0

    max_margin_allowed = max_margin_pct if regime == "RISK_ON" else 0.0
    margin_compliant = margin_pct <= max_margin_allowed + 1e-6

    violations: list[str] = []
    if not core_compliant:
        if is_dual_sleeve:
            violations.append(
                f"Core/Satellite ratio {core_pct:.2f}%/{sat_sleeve_pct:.2f}% deviates "
                f"from target {core_target_pct:.0f}%/{sat_target_pct:.0f}% "
                f"(core {core_deviation:+.2f}%, sat {sat_deviation:+.2f}%)."
            )
        else:
            violations.append(
                f"Core {core_sym} weight {core_pct:.2f}% deviates by {core_deviation:+.2f}% "
                f"from target {core_target_pct:.2f}%."
            )
    if not bank_compliant:
        violations.append(
            f"Satellite Banking weight {bank_pct:.2f}% outside [{eff_bank_min:.2f}%, {eff_bank_max:.2f}%] "
            f"for regime {regime}."
        )
    if not single_satellite_compliant:
        violations.append(
            f"Single satellite limit > {single_satellite_limit_pct:.2f}% exceeded by: "
            f"{', '.join(oversized_satellites)}."
        )
    if not margin_compliant:
        violations.append(
            f"Margin {margin_pct:.2f}% exceeds allowed {max_margin_allowed:.2f}% for regime {regime}."
        )

    rebalance_needed = (
        not core_compliant
        or (regime == "RISK_OFF" and not bank_compliant)
        or abs(bank_deviation) >= rebalance_threshold_pct
        or not single_satellite_compliant
        or not margin_compliant
    )
    is_compliant = (
        core_compliant
        and bank_compliant
        and single_satellite_compliant
        and margin_compliant
    )

    return PortfolioAllocationCompliance(
        market_regime=regime,
        core_symbol=core_sym,
        core_pct=round(core_pct, 2),
        core_target_pct=core_target_pct,
        core_deviation_pct=round(core_deviation, 2),
        bank_pct=round(bank_pct, 2),
        bank_target_min_pct=eff_bank_min,
        bank_target_max_pct=eff_bank_max,
        bank_deviation_pct=round(bank_deviation, 2),
        other_satellite_pct=round(other_sat_pct, 2),
        cash_pct=round(cash_pct, 2),
        margin_pct=round(margin_pct, 2),
        max_margin_allowed_pct=max_margin_allowed,
        max_single_satellite_symbol=max_sat_sym,
        max_single_satellite_pct=round(max_sat_pct, 2),
        single_satellite_limit_pct=single_satellite_limit_pct,
        oversized_satellites=oversized_satellites,
        core_compliant=core_compliant,
        bank_compliant=bank_compliant,
        single_satellite_compliant=single_satellite_compliant,
        margin_compliant=margin_compliant,
        rebalance_needed=rebalance_needed,
        is_compliant=is_compliant,
        violations=violations,
        sat_sleeve_pct=round(sat_sleeve_pct, 2),
        sat_target_pct=sat_target_pct,
        total_bank_pct=round(total_bank_pct, 2),
        core_basket_drift=core_basket_drift,
        core_mode=core_mode,
    )


def compute_max_drawdown(values: Sequence[float]) -> float:
    """Compute maximum peak-to-trough drawdown (<= 0.0) for a value series."""
    if len(values) < 2:
        return 0.0
    peak = values[0]
    max_dd = 0.0
    for val in values:
        if val > peak:
            peak = val
        if peak > 0:
            dd = (val - peak) / peak
            if dd < max_dd:
                max_dd = dd
    return max_dd


def _extract_field(item: DailyNavSnapshot | dict[str, Any], name: str) -> Any:
    if isinstance(item, dict):
        return item.get(name)
    return getattr(item, name, None)


def compare_to_benchmark(
    snapshots: Sequence[DailyNavSnapshot | dict[str, Any]],
) -> BenchmarkComparison:
    """Compare portfolio net TWR and drawdown against VNINDEX over a snapshot series."""
    if not snapshots:
        return BenchmarkComparison(
            portfolio_return=0.0,
            benchmark_return=0.0,
            excess_return=0.0,
            alpha=0.0,
            beta=None,
            portfolio_max_drawdown=0.0,
            benchmark_max_drawdown=0.0,
            observations=0,
        )

    twrs = [float(_extract_field(s, "twr_cumulative") or 0.0) for s in snapshots]
    wealth_curve = [1.0 + t for t in twrs]
    portfolio_max_dd = compute_max_drawdown(wealth_curve)

    if len(snapshots) == 1:
        portfolio_return = 0.0
    else:
        start_factor = 1.0 + twrs[0]
        end_factor = 1.0 + twrs[-1]
        portfolio_return = (end_factor / start_factor - 1.0) if start_factor > 0 else twrs[-1]

    vnindex_series = [
        float(v)
        for s in snapshots
        if (v := _extract_field(s, "vnindex_close")) is not None and float(v) > 0
    ]
    benchmark_max_dd = compute_max_drawdown(vnindex_series)
    if len(vnindex_series) >= 2:
        benchmark_return = (vnindex_series[-1] / vnindex_series[0]) - 1.0
    else:
        benchmark_return = 0.0

    excess_return = portfolio_return - benchmark_return

    paired_port: list[float] = []
    paired_bench: list[float] = []
    prev_vn: float | None = None
    for s in snapshots:
        vn_raw = _extract_field(s, "vnindex_close")
        vn = float(vn_raw) if vn_raw is not None and float(vn_raw) > 0 else None
        if prev_vn is not None and vn is not None:
            paired_port.append(float(_extract_field(s, "daily_return") or 0.0))
            paired_bench.append((vn / prev_vn) - 1.0)
        if vn is not None:
            prev_vn = vn

    beta: float | None = None
    if len(paired_port) >= 2:
        mean_p = sum(paired_port) / len(paired_port)
        mean_b = sum(paired_bench) / len(paired_bench)
        var_b = sum((b - mean_b) ** 2 for b in paired_bench)
        if var_b > 1e-12:
            cov_pb = sum(
                (p - mean_p) * (b - mean_b) for p, b in zip(paired_port, paired_bench)
            )
            beta = cov_pb / var_b

    alpha = (portfolio_return - beta * benchmark_return) if beta is not None else excess_return

    return BenchmarkComparison(
        portfolio_return=round(portfolio_return, 8),
        benchmark_return=round(benchmark_return, 8),
        excess_return=round(excess_return, 8),
        alpha=round(alpha, 8),
        beta=round(beta, 6) if beta is not None else None,
        portfolio_max_drawdown=round(portfolio_max_dd, 8),
        benchmark_max_drawdown=round(benchmark_max_dd, 8),
        observations=len(snapshots),
    )


def _period_return_from_twrs(twrs: Sequence[float]) -> float:
    """Compute period return from a cumulative TWR series."""
    if not twrs:
        return 0.0
    if len(twrs) == 1:
        return float(twrs[0])
    start_factor = 1.0 + float(twrs[0])
    end_factor = 1.0 + float(twrs[-1])
    if start_factor <= 0:
        return float(twrs[-1])
    return (end_factor / start_factor) - 1.0


def _period_return_from_prices(prices: Sequence[float]) -> float:
    """Compute simple price return from first to last positive price."""
    if len(prices) < 2 or prices[0] <= 0:
        return 0.0
    return (prices[-1] / prices[0]) - 1.0


def compute_layer_attribution(
    nav_rows: Sequence[dict[str, Any]],
    sleeve_rows: Sequence[dict[str, Any]],
    start_date: date | None = None,
    end_date: date | None = None,
) -> LayerAttributionSummary:
    """Compute multi-layer attribution across Total, CORE, SATELLITE, VNINDEX, and FUEVFVND."""
    start_iso = start_date.isoformat() if start_date else None
    end_iso = end_date.isoformat() if end_date else None

    def _in_range(row: dict[str, Any]) -> bool:
        dt = str(row.get("nav_date") or "")[:10]
        if not dt:
            return False
        if start_iso and dt < start_iso:
            return False
        if end_iso and dt > end_iso:
            return False
        return True

    filtered_nav = sorted((r for r in nav_rows if _in_range(r)), key=lambda r: str(r["nav_date"]))
    filtered_sleeve = sorted(
        (r for r in sleeve_rows if _in_range(r)),
        key=lambda r: (str(r["nav_date"]), str(r.get("sleeve", ""))),
    )
    core_rows = [r for r in filtered_sleeve if str(r.get("sleeve", "")).upper() == "CORE"]
    sat_rows = [r for r in filtered_sleeve if str(r.get("sleeve", "")).upper() == "SATELLITE"]

    if not filtered_nav and not filtered_sleeve:
        return LayerAttributionSummary(
            start_date=start_date,
            end_date=end_date,
            observations=0,
            total_twr=0.0,
            core_twr=0.0,
            sat_twr=0.0,
            vnindex_return=0.0,
            fuevfvnd_return=0.0,
            core_vs_vnindex=0.0,
            core_vs_fuevfvnd=0.0,
            satellite_value_add_twr=0.0,
            core_contribution_sum=0.0,
            sat_contribution_sum=0.0,
        )

    dates = [str(r["nav_date"])[:10] for r in (filtered_nav or core_rows or sat_rows)]
    eff_start = _parse_date(dates[0])
    eff_end = _parse_date(dates[-1])

    total_twr = _period_return_from_twrs([float(r.get("twr_cumulative") or 0.0) for r in filtered_nav])
    core_twr = _period_return_from_twrs([float(r.get("twr_cumulative") or 0.0) for r in core_rows])
    sat_twr = _period_return_from_twrs([float(r.get("twr_cumulative") or 0.0) for r in sat_rows])

    vnindex_prices = [
        float(r["vnindex_close"])
        for r in filtered_nav
        if r.get("vnindex_close") is not None and float(r["vnindex_close"]) > 0
    ]
    if not vnindex_prices:
        vnindex_prices = [
            float(r["vnindex_close"])
            for r in (core_rows or sat_rows)
            if r.get("vnindex_close") is not None and float(r["vnindex_close"]) > 0
        ]
    vnindex_return = _period_return_from_prices(vnindex_prices)

    fuevfvnd_source = core_rows if core_rows else sat_rows
    fuevfvnd_prices = [
        float(r["fuevfvnd_close"])
        for r in fuevfvnd_source
        if r.get("fuevfvnd_close") is not None and float(r["fuevfvnd_close"]) > 0
    ]
    fuevfvnd_return = _period_return_from_prices(fuevfvnd_prices)

    core_contribution_sum = sum(float(r.get("contribution_to_fund_return") or 0.0) for r in core_rows)
    sat_contribution_sum = sum(float(r.get("contribution_to_fund_return") or 0.0) for r in sat_rows)

    return LayerAttributionSummary(
        start_date=eff_start,
        end_date=eff_end,
        observations=len(filtered_nav) if filtered_nav else len(fuevfvnd_source),
        total_twr=round(total_twr, 8),
        core_twr=round(core_twr, 8),
        sat_twr=round(sat_twr, 8),
        vnindex_return=round(vnindex_return, 8),
        fuevfvnd_return=round(fuevfvnd_return, 8),
        core_vs_vnindex=round(core_twr - vnindex_return, 8),
        core_vs_fuevfvnd=round(core_twr - fuevfvnd_return, 8),
        satellite_value_add_twr=round(total_twr - core_twr, 8),
        core_contribution_sum=round(core_contribution_sum, 8),
        sat_contribution_sum=round(sat_contribution_sum, 8),
    )


class NavCalculator:
    """Manages cash transactions, trade ledger entries, and daily NAV calculation."""

    def __init__(
        self,
        repository: FundRepository,
        settings: Settings | None = None,
        margin_annual_rate: float = 0.12,
    ) -> None:
        self.repository = repository
        self.settings = settings or get_settings()
        self.margin_annual_rate = margin_annual_rate

    def record_cash_transaction(
        self,
        tx_date: date,
        tx_type: CashTxType,
        amount: float,
        currency: str = "VND",
        note: str | None = None,
        sleeve: SleeveType = "SATELLITE",
    ) -> dict[str, Any]:
        """Validate and persist a cash transaction."""
        if amount <= 0:
            raise ValueError("Cash transaction amount must be positive.")
        norm_sleeve = _normalize_sleeve(sleeve)
        payload = {
            "tx_date": tx_date.isoformat(),
            "tx_type": tx_type.upper(),
            "amount": round(float(amount), 2),
            "currency": currency.upper(),
            "note": note,
            "sleeve": norm_sleeve,
        }
        return self.repository.insert_cash_transaction(payload)

    def transfer_cash(
        self,
        tx_date: date,
        from_sleeve: SleeveType,
        to_sleeve: SleeveType,
        amount: float,
        currency: str = "VND",
        note: str | None = None,
    ) -> tuple[dict[str, Any], dict[str, Any]]:
        """Record a TWR-neutral internal cash transfer between CORE and SATELLITE."""
        src = _normalize_sleeve(from_sleeve)
        dst = _normalize_sleeve(to_sleeve)
        if src == dst:
            raise ValueError(f"Cannot transfer cash within the same sleeve ({src}).")
        if amount <= 0:
            raise ValueError("Transfer amount must be positive.")
        desc = f" ({note})" if note else ""
        out_row = self.record_cash_transaction(
            tx_date=tx_date,
            tx_type="INTERNAL_TRANSFER_OUT",
            amount=amount,
            currency=currency,
            note=f"Transfer {src}->{dst}{desc}",
            sleeve=src,
        )
        in_row = self.record_cash_transaction(
            tx_date=tx_date,
            tx_type="INTERNAL_TRANSFER_IN",
            amount=amount,
            currency=currency,
            note=f"Transfer {src}->{dst}{desc}",
            sleeve=dst,
        )
        return out_row, in_row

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
        sleeve: SleeveType = "SATELLITE",
    ) -> dict[str, Any]:
        """Compute Vietnam fees/taxes and persist a trade in trade_ledger."""
        sym = symbol.strip().upper()
        side_upper: TradeSide = side.strip().upper()  # type: ignore[assignment]
        norm_sleeve = _normalize_sleeve(sleeve)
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
            "sleeve": norm_sleeve,
        }
        return self.repository.insert_trade(payload)

    def record_dividend(
        self,
        tx_date: date,
        symbol: str,
        amount: float,
        currency: str = "VND",
        note: str | None = None,
        sleeve: SleeveType = "SATELLITE",
    ) -> dict[str, Any]:
        """Record a cash dividend transaction for a symbol in a specific sleeve."""
        sym = symbol.strip().upper()
        effective_note = note if note else f"Cash dividend {sym}"
        if sym not in effective_note.upper():
            effective_note = f"{sym}: {effective_note}"
        return self.record_cash_transaction(
            tx_date=tx_date,
            tx_type="DIVIDEND",
            amount=amount,
            currency=currency,
            note=effective_note,
            sleeve=sleeve,
        )

    def record_corporate_action(
        self,
        trade_date: date,
        symbol: str,
        side: Literal["STOCK_DIVIDEND", "BONUS", "SPLIT", "RIGHTS_ISSUE"],
        quantity: float,
        price: float = 0.0,
        fee: float | None = None,
        tax: float | None = None,
        note: str | None = None,
        sleeve: SleeveType = "SATELLITE",
    ) -> dict[str, Any]:
        """Record a share corporate action (stock dividend, bonus, split, or rights issue)."""
        side_upper = side.strip().upper()
        if side_upper not in ("STOCK_DIVIDEND", "BONUS", "SPLIT", "RIGHTS_ISSUE"):
            raise ValueError(f"Unsupported corporate action side: {side}")
        return self.record_trade(
            trade_date=trade_date,
            symbol=symbol,
            side=side_upper,  # type: ignore[arg-type]
            quantity=quantity,
            price=price,
            fee=fee,
            tax=tax,
            note=note,
            sleeve=sleeve,
        )

    def apply_due_corporate_events(
        self,
        as_of_date: date | None = None,
    ) -> list[dict[str, Any]]:
        """Auto-apply due cash dividends and stock/bonus/split events per sleeve independently.

        Leaves RIGHTS_ISSUE events as PENDING for explicit user confirmation.
        """
        target_date = as_of_date or date.today()
        events = self.repository.get_corporate_events(end_date=target_date)
        if not events:
            return []

        trades = self.repository.get_trades(end_date=target_date)
        cash_txs = self.repository.get_cash_transactions(end_date=target_date)
        applied: list[dict[str, Any]] = []

        for ev in events:
            status = str(ev.get("status", "PENDING")).upper()
            if status not in ("PENDING", "RECEIVABLE"):
                continue

            exec_raw = ev.get("execution_date")
            ex_raw = ev.get("ex_date")
            if exec_raw is None or ex_raw is None:
                continue

            exec_dt = _parse_date(exec_raw)
            if exec_dt > target_date:
                continue
            ex_dt = _parse_date(ex_raw)

            event_code = str(ev.get("event_code") or "").upper()
            sym = str(ev["symbol"]).upper()
            cash_div = float(ev.get("cash_dividend_per_share") or 0.0)
            is_free_stock = _is_entitled_free_stock_event(ev)
            stock_ratio = float(ev.get("stock_ratio") or 0.0)
            did_apply = False

            for slv in VALID_SLEEVES:
                entitled_qty = _quantity_held_before(trades, sym, ex_dt, sleeve=slv)
                if entitled_qty <= 0:
                    continue

                if cash_div > 0 and not _is_dividend_paid_in_cash(
                    cash_txs, sym, ex_dt, target_date, sleeve=slv
                ):
                    amount = round(entitled_qty * cash_div, 2)
                    if amount > 0:
                        self.record_dividend(
                            tx_date=exec_dt,
                            symbol=sym,
                            amount=amount,
                            note=f"Auto cash dividend {sym} [{slv}] (event #{ev.get('id')})",
                            sleeve=slv,
                        )
                        did_apply = True

                if is_free_stock:
                    new_shares = round(entitled_qty * stock_ratio, 6)
                    if new_shares > 0:
                        event_name_upper = str(ev.get("event_name") or "").upper()
                        if event_code in ("STOCK_DIVIDEND", "BONUS", "SPLIT"):
                            action_side = event_code
                        elif "SPLIT" in event_name_upper or "CHIA TÁCH" in event_name_upper:
                            action_side = "SPLIT"
                        elif "BONUS" in event_name_upper or "THƯỞNG" in event_name_upper:
                            action_side = "BONUS"
                        else:
                            action_side = "STOCK_DIVIDEND"

                        self.record_corporate_action(
                            trade_date=exec_dt,
                            symbol=sym,
                            side=action_side,  # type: ignore[arg-type]
                            quantity=new_shares,
                            price=0.0,
                            fee=0.0,
                            tax=0.0,
                            note=f"Auto {action_side} {sym} [{slv}] (event #{ev.get('id')})",
                            sleeve=slv,
                        )
                        did_apply = True

            if did_apply:
                if ev.get("id") is not None:
                    self.repository.update_corporate_event_status(ev["id"], "APPLIED")
                applied.append(ev)

        return applied

    def compute_and_save_dual_sleeve_nav(
        self,
        nav_date: date | None = None,
        persist: bool = True,
    ) -> tuple[DailyNavSnapshot, dict[SleeveType, SleeveDailyNavSnapshot]]:
        """Compute and persist both fund-level and per-sleeve (CORE/SATELLITE) daily NAV.

        Guarantees exact reconciliation identities:
        - total_nav == core_nav + sat_nav
        - total_daily_return == w_core_prev * r_core + w_sat_prev * r_sat
        """
        target_date = nav_date or date.today()
        cash_txs = self.repository.get_cash_transactions(end_date=target_date)
        trades = self.repository.get_trades(end_date=target_date)
        get_events = getattr(self.repository, "get_corporate_events", None)
        corporate_events = get_events(end_date=target_date) if callable(get_events) else []

        held_symbols = {str(t["symbol"]).upper() for t in trades}
        held_symbols.update(
            str(ev["symbol"]).upper()
            for ev in corporate_events
            if ev.get("symbol")
        )
        prices_by_symbol: dict[str, float] = {}
        for sym in held_symbols:
            rows = self.repository.get_prices(sym, end_date=target_date)
            if rows:
                prices_by_symbol[sym] = float(rows[-1]["close"])

        vnindex_rows = self.repository.get_prices("VNINDEX", end_date=target_date)
        vnindex_close = float(vnindex_rows[-1]["close"]) if vnindex_rows else None

        fuevfvnd_rows = self.repository.get_prices("FUEVFVND", end_date=target_date)
        fuevfvnd_close = float(fuevfvnd_rows[-1]["close"]) if fuevfvnd_rows else None

        prior_navs = self.repository.get_daily_nav(end_date=target_date)
        prior_before = [
            row for row in prior_navs if _parse_date(row["nav_date"]) < target_date
        ]
        prev_total_nav = float(prior_before[-1]["total_nav"]) if prior_before else None
        prev_total_twr = (
            float(prior_before[-1]["twr_cumulative"] or 0.0) if prior_before else 0.0
        )
        prev_vnindex_close = (
            float(prior_before[-1]["vnindex_close"])
            if prior_before and prior_before[-1].get("vnindex_close") is not None
            else None
        )

        get_sleeve_nav = getattr(self.repository, "get_sleeve_daily_nav", None)
        prior_sleeve_rows = (
            get_sleeve_nav(end_date=target_date) if callable(get_sleeve_nav) else []
        )

        sleeve_states: dict[SleeveType, DailyNavSnapshot] = {}
        prev_sleeve_navs: dict[SleeveType, float | None] = {}
        prev_fuevfvnd_close: float | None = None

        for slv in VALID_SLEEVES:
            slv_prior = [
                row
                for row in prior_sleeve_rows
                if str(row.get("sleeve", "")).upper() == slv
                and _parse_date(row["nav_date"]) < target_date
            ]
            slv_prev_nav = float(slv_prior[-1]["total_nav"]) if slv_prior else None
            slv_prev_twr = (
                float(slv_prior[-1]["twr_cumulative"] or 0.0) if slv_prior else 0.0
            )
            if prev_fuevfvnd_close is None and slv_prior and slv_prior[-1].get("fuevfvnd_close") is not None:
                prev_fuevfvnd_close = float(slv_prior[-1]["fuevfvnd_close"])

            slv_prior_interest = sum(
                float(row.get("daily_margin_interest") or 0.0) for row in slv_prior
            )
            if not slv_prior and not prior_sleeve_rows and slv == "SATELLITE" and prior_before:
                slv_prior_interest = sum(
                    float(row.get("daily_margin_interest") or 0.0) for row in prior_before
                )
            slv_paid_interest = sum(
                float(tx.get("amount") or 0.0)
                for tx in cash_txs
                if _normalize_sleeve(tx.get("sleeve")) == slv
                and str(tx.get("tx_type", "")).upper() == "MARGIN_INTEREST"
                and _parse_date(tx["tx_date"]) <= target_date
            )
            slv_prev_accrued = max(0.0, slv_prior_interest - slv_paid_interest)
            prev_sleeve_navs[slv] = slv_prev_nav

            sleeve_states[slv] = compute_portfolio_state(
                as_of_date=target_date,
                cash_transactions=cash_txs,
                trades=trades,
                prices_by_symbol=prices_by_symbol,
                prev_nav=slv_prev_nav,
                prev_twr=slv_prev_twr,
                vnindex_close=vnindex_close,
                fee_rate=self.settings.default_fee_rate,
                sell_tax_rate=self.settings.sell_tax_rate,
                margin_annual_rate=self.margin_annual_rate,
                prev_accrued_margin_interest=slv_prev_accrued,
                prev_vnindex_close=prev_vnindex_close,
                corporate_events=corporate_events,
                sleeve=slv,
                fuevfvnd_close=fuevfvnd_close,
                prev_fuevfvnd_close=prev_fuevfvnd_close,
            )

        core_state = sleeve_states["CORE"]
        sat_state = sleeve_states["SATELLITE"]

        # Exact fund-level aggregation across sleeves
        total_cash = core_state.cash_balance + sat_state.cash_balance
        total_equity = core_state.equity_value + sat_state.equity_value
        total_margin = core_state.margin_debt + sat_state.margin_debt
        total_daily_interest = core_state.daily_margin_interest + sat_state.daily_margin_interest
        total_accrued_interest = core_state.accrued_margin_interest + sat_state.accrued_margin_interest
        total_assets = core_state.total_assets + sat_state.total_assets
        total_nav = core_state.total_nav + sat_state.total_nav
        total_net_cash_flow = core_state.net_cash_flow + sat_state.net_cash_flow
        total_realized_pnl = core_state.realized_pnl + sat_state.realized_pnl
        total_unrealized_pnl = core_state.unrealized_pnl + sat_state.unrealized_pnl
        total_div_rec = core_state.dividend_receivable + sat_state.dividend_receivable
        total_stock_rec = core_state.stock_receivable_value + sat_state.stock_receivable_value
        total_equity_ratio = (total_nav / total_assets) if total_assets > 0 else 0.0

        # Exact attribution identity using cash-flow-adjusted beginning-of-day bases:
        # w_core_prev * r_core + w_sat_prev * r_sat == total_daily_return
        prev_core_nav = prev_sleeve_navs["CORE"]
        prev_sat_nav = prev_sleeve_navs["SATELLITE"]
        has_prior_sleeves = prev_core_nav is not None or prev_sat_nav is not None
        if has_prior_sleeves:
            core_base = max(0.0, (prev_core_nav or 0.0) + core_state.net_cash_flow)
            sat_base = max(0.0, (prev_sat_nav or 0.0) + sat_state.net_cash_flow)
            total_base = core_base + sat_base
        elif prev_total_nav is not None:
            core_base = max(0.0, core_state.net_cash_flow)
            sat_base = max(0.0, prev_total_nav + sat_state.net_cash_flow)
            total_base = core_base + sat_base
        else:
            core_base = 0.0
            sat_base = 0.0
            total_base = 0.0

        if total_base > 0:
            w_core_prev = core_base / total_base
            w_sat_prev = sat_base / total_base
            r_core = (core_state.total_nav - core_base) / core_base if core_base > 0 else 0.0
            r_sat = (sat_state.total_nav - sat_base) / sat_base if sat_base > 0 else 0.0
            core_contrib = w_core_prev * r_core
            sat_contrib = w_sat_prev * r_sat
            total_daily_return = core_contrib + sat_contrib
        else:
            core_contrib = 0.0
            sat_contrib = 0.0
            total_daily_return = 0.0

        total_twr = (1.0 + prev_total_twr) * (1.0 + total_daily_return) - 1.0

        combined_holdings: list[HoldingPosition] = [
            HoldingPosition(
                symbol=h.symbol,
                quantity=h.quantity,
                avg_cost=h.avg_cost,
                total_cost=h.total_cost,
                last_close=h.last_close,
                market_value=h.market_value,
                unrealized_pnl=h.unrealized_pnl,
                unrealized_pnl_pct=h.unrealized_pnl_pct,
                weight_pct=0.0,
                sleeve=h.sleeve,
            )
            for h in (core_state.holdings + sat_state.holdings)
        ]
        if total_equity > 0:
            for h in combined_holdings:
                h.weight_pct = round((h.market_value / total_equity) * 100.0, 2)
        combined_holdings.sort(key=lambda h: h.market_value, reverse=True)

        benchmark_vnindex_return = core_state.benchmark_vnindex_return
        benchmark_fuevfvnd_return = core_state.benchmark_fuevfvnd_return

        total_snapshot = DailyNavSnapshot(
            nav_date=target_date,
            cash_balance=round(total_cash, 2),
            equity_value=round(total_equity, 2),
            total_nav=round(total_nav, 2),
            net_cash_flow=round(total_net_cash_flow, 2),
            daily_return=total_daily_return,
            twr_cumulative=total_twr,
            realized_pnl=round(total_realized_pnl, 2),
            unrealized_pnl=round(total_unrealized_pnl, 2),
            vnindex_close=vnindex_close,
            holdings=combined_holdings,
            margin_debt=round(total_margin, 2),
            daily_margin_interest=round(total_daily_interest, 2),
            accrued_margin_interest=round(total_accrued_interest, 2),
            total_assets=round(total_assets, 2),
            equity_ratio=round(total_equity_ratio, 6),
            benchmark_vnindex_return=benchmark_vnindex_return,
            dividend_receivable=round(total_div_rec, 2),
            stock_receivable_value=round(total_stock_rec, 2),
            fuevfvnd_close=fuevfvnd_close,
            benchmark_fuevfvnd_return=benchmark_fuevfvnd_return,
        )

        sleeve_snapshots: dict[SleeveType, SleeveDailyNavSnapshot] = {
            "CORE": SleeveDailyNavSnapshot(
                nav_date=target_date,
                sleeve="CORE",
                cash_balance=core_state.cash_balance,
                equity_value=core_state.equity_value,
                total_nav=core_state.total_nav,
                net_cash_flow=core_state.net_cash_flow,
                daily_return=core_state.daily_return,
                twr_cumulative=core_state.twr_cumulative,
                realized_pnl=core_state.realized_pnl,
                unrealized_pnl=core_state.unrealized_pnl,
                margin_debt=core_state.margin_debt,
                daily_margin_interest=core_state.daily_margin_interest,
                accrued_margin_interest=core_state.accrued_margin_interest,
                equity_ratio=core_state.equity_ratio,
                weight_in_fund_pct=round((core_state.total_nav / total_nav * 100.0), 4) if total_nav > 0 else 0.0,
                contribution_to_fund_return=core_contrib,
                vnindex_close=vnindex_close,
                benchmark_vnindex_return=benchmark_vnindex_return,
                fuevfvnd_close=fuevfvnd_close,
                benchmark_fuevfvnd_return=benchmark_fuevfvnd_return,
                holdings=core_state.holdings,
                dividend_receivable=core_state.dividend_receivable,
                stock_receivable_value=core_state.stock_receivable_value,
            ),
            "SATELLITE": SleeveDailyNavSnapshot(
                nav_date=target_date,
                sleeve="SATELLITE",
                cash_balance=sat_state.cash_balance,
                equity_value=sat_state.equity_value,
                total_nav=sat_state.total_nav,
                net_cash_flow=sat_state.net_cash_flow,
                daily_return=sat_state.daily_return,
                twr_cumulative=sat_state.twr_cumulative,
                realized_pnl=sat_state.realized_pnl,
                unrealized_pnl=sat_state.unrealized_pnl,
                margin_debt=sat_state.margin_debt,
                daily_margin_interest=sat_state.daily_margin_interest,
                accrued_margin_interest=sat_state.accrued_margin_interest,
                equity_ratio=sat_state.equity_ratio,
                weight_in_fund_pct=round((sat_state.total_nav / total_nav * 100.0), 4) if total_nav > 0 else 0.0,
                contribution_to_fund_return=sat_contrib,
                vnindex_close=vnindex_close,
                benchmark_vnindex_return=benchmark_vnindex_return,
                fuevfvnd_close=fuevfvnd_close,
                benchmark_fuevfvnd_return=benchmark_fuevfvnd_return,
                holdings=sat_state.holdings,
                dividend_receivable=sat_state.dividend_receivable,
                stock_receivable_value=sat_state.stock_receivable_value,
            ),
        }

        if persist:
            self.repository.upsert_daily_nav(total_snapshot.to_db_dict())
            upsert_sleeve = getattr(self.repository, "upsert_sleeve_daily_nav", None)
            if callable(upsert_sleeve):
                for slv in VALID_SLEEVES:
                    upsert_sleeve(sleeve_snapshots[slv].to_db_dict())

        return total_snapshot, sleeve_snapshots

    def calculate_and_save_daily_nav(
        self,
        nav_date: date | None = None,
        persist: bool = True,
    ) -> DailyNavSnapshot:
        """Compute daily NAV from DB transactions, trades, and latest prices (dual-sleeve backed)."""
        total_snapshot, _ = self.compute_and_save_dual_sleeve_nav(
            nav_date=nav_date,
            persist=persist,
        )
        return total_snapshot

    def check_allocation_compliance(
        self,
        snapshot: DailyNavSnapshot,
        banking_symbols: Sequence[str] = (),
        market_regime: str = "NEUTRAL",
        core_symbol: str = "FUEVFVND",
        core_targets: Sequence[dict[str, Any]] | None = None,
        sleeve_snapshots: dict[str, Any] | None = None,
        core_target_pct: float = 40.0,
        sat_target_pct: float = 60.0,
    ) -> PortfolioAllocationCompliance:
        """Evaluate Core-Satellite and margin compliance for a portfolio snapshot."""
        return check_portfolio_allocation_compliance(
            snapshot=snapshot,
            banking_symbols=banking_symbols,
            core_symbol=core_symbol,
            market_regime=market_regime,
            core_target_pct=core_target_pct,
            core_targets=core_targets,
            sleeve_snapshots=sleeve_snapshots,
            sat_target_pct=sat_target_pct,
        )

    def get_layer_attribution(
        self,
        start_date: date | None = None,
        end_date: date | None = None,
    ) -> LayerAttributionSummary:
        """Load stored fund & sleeve NAV rows and compute multi-layer attribution."""
        nav_rows = self.repository.get_daily_nav(start_date=start_date, end_date=end_date)
        get_sleeve = getattr(self.repository, "get_sleeve_daily_nav", None)
        sleeve_rows = (
            get_sleeve(start_date=start_date, end_date=end_date)
            if callable(get_sleeve)
            else []
        )
        return compute_layer_attribution(
            nav_rows=nav_rows,
            sleeve_rows=sleeve_rows,
            start_date=start_date,
            end_date=end_date,
        )

    def compare_with_vnindex(
        self,
        start_date: date | None = None,
        end_date: date | None = None,
    ) -> BenchmarkComparison:
        """Compare stored daily NAV snapshots against VNINDEX."""
        rows = self.repository.get_daily_nav(start_date=start_date, end_date=end_date)
        return compare_to_benchmark(rows)
