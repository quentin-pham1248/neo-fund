"""Typer CLI entrypoint for vn-solo-fund."""

from __future__ import annotations

from datetime import date, datetime
from typing import Any

import typer
from rich.console import Console
from rich.table import Table

from fund.agents.analyzer import MarketAnalyzer
from fund.agents.collector import DataCollector
from fund.agents.nav_calculator import NavCalculator
from fund.agents.reporter import ReportGenerator
from fund.config import get_settings
from fund.db.repository import FundRepository
from fund.providers import MarketDataProvider, MockMarketDataProvider, VietcapProvider

app = typer.Typer(
    name="fund",
    help="Vietnamese Solo Quantitative & Fundamental Equity Fund CLI.",
    no_args_is_help=True,
)
console = Console()


class _InMemoryRepository(FundRepository):
    """In-memory repository used for --dry-run execution without Supabase."""

    def __init__(self) -> None:
        super().__init__(client=None)
        self.tickers: dict[str, dict[str, Any]] = {}
        self.prices: dict[tuple[str, str], dict[str, Any]] = {}
        self.fundamentals: dict[tuple[str, str, int, int], dict[str, Any]] = {}
        self.signals: dict[tuple[str, str], dict[str, Any]] = {}
        self.trades: list[dict[str, Any]] = []
        self.cash_txs: list[dict[str, Any]] = []
        self.navs: dict[str, dict[str, Any]] = {}

    def upsert_tickers(self, tickers: list[dict[str, Any]]) -> int:
        for row in tickers:
            self.tickers[str(row["symbol"]).upper()] = dict(row)
        return len(tickers)

    def upsert_prices(self, prices: list[dict[str, Any]]) -> int:
        for row in prices:
            dt = str(row["trade_date"])[:10]
            self.prices[(str(row["symbol"]).upper(), dt)] = {**row, "trade_date": dt}
        return len(prices)

    def upsert_fundamentals(self, records: list[dict[str, Any]]) -> int:
        for row in records:
            key = (
                str(row["symbol"]).upper(),
                str(row["period_type"]),
                int(row["year"]),
                int(row.get("quarter", 0)),
            )
            self.fundamentals[key] = dict(row)
        return len(records)

    def insert_signal(self, signal: dict[str, Any]) -> dict[str, Any]:
        dt = str(signal["signal_date"])[:10]
        key = (str(signal["symbol"]).upper(), dt)
        self.signals[key] = {**signal, "signal_date": dt}
        return self.signals[key]

    def get_tickers(
        self,
        only_vn30: bool = False,
        only_vn100: bool = False,
        only_watchlist: bool = False,
    ) -> list[dict[str, Any]]:
        rows = list(self.tickers.values())
        if only_vn30:
            rows = [r for r in rows if r.get("is_vn30")]
        if only_vn100:
            rows = [r for r in rows if r.get("is_vn100")]
        if only_watchlist:
            rows = [r for r in rows if r.get("is_watchlist")]
        return sorted(rows, key=lambda r: r["symbol"])

    def get_prices(
        self,
        symbol: str,
        start_date: date | str | None = None,
        end_date: date | str | None = None,
    ) -> list[dict[str, Any]]:
        sym = symbol.upper()
        s_iso = start_date.isoformat() if isinstance(start_date, date) else start_date
        e_iso = end_date.isoformat() if isinstance(end_date, date) else end_date
        rows = [v for (s, _), v in self.prices.items() if s == sym]
        if s_iso:
            rows = [r for r in rows if str(r["trade_date"]) >= s_iso]
        if e_iso:
            rows = [r for r in rows if str(r["trade_date"]) <= e_iso]
        return sorted(rows, key=lambda r: str(r["trade_date"]))

    def get_fundamentals(self, symbol: str, start_year: int = 2021) -> list[dict[str, Any]]:
        sym = symbol.upper()
        rows = [
            v
            for (s, _, y, _), v in self.fundamentals.items()
            if s == sym and y >= start_year
        ]
        return sorted(rows, key=lambda r: (int(r["year"]), int(r.get("quarter", 0))))

    def get_trades(
        self,
        symbol: str | None = None,
        start_date: date | str | None = None,
        end_date: date | str | None = None,
    ) -> list[dict[str, Any]]:
        rows = list(self.trades)
        if symbol:
            rows = [r for r in rows if str(r["symbol"]).upper() == symbol.upper()]
        return rows

    def insert_trade(self, trade: dict[str, Any]) -> dict[str, Any]:
        row = {**trade, "id": len(self.trades) + 1}
        self.trades.append(row)
        return row

    def get_cash_transactions(
        self,
        start_date: date | str | None = None,
        end_date: date | str | None = None,
    ) -> list[dict[str, Any]]:
        return list(self.cash_txs)

    def insert_cash_transaction(self, tx: dict[str, Any]) -> dict[str, Any]:
        row = {**tx, "id": len(self.cash_txs) + 1}
        self.cash_txs.append(row)
        return row

    def upsert_daily_nav(self, nav: dict[str, Any]) -> dict[str, Any]:
        dt = str(nav["nav_date"])[:10]
        self.navs[dt] = {**nav, "nav_date": dt}
        return self.navs[dt]

    def get_daily_nav(
        self,
        start_date: date | str | None = None,
        end_date: date | str | None = None,
    ) -> list[dict[str, Any]]:
        s_iso = start_date.isoformat() if isinstance(start_date, date) else start_date
        e_iso = end_date.isoformat() if isinstance(end_date, date) else end_date
        rows = list(self.navs.values())
        if s_iso:
            rows = [r for r in rows if str(r["nav_date"]) >= s_iso]
        if e_iso:
            rows = [r for r in rows if str(r["nav_date"]) <= e_iso]
        return sorted(rows, key=lambda r: str(r["nav_date"]))


def _parse_cli_date(value: str | None) -> date | None:
    if not value:
        return None
    return datetime.strptime(value, "%Y-%m-%d").date()


def _parse_csv(value: str | None) -> list[str]:
    if not value:
        return []
    return [item.strip().upper() for item in value.split(",") if item.strip()]


def _build_provider(mock: bool) -> MarketDataProvider:
    settings = get_settings()
    if mock:
        return MockMarketDataProvider()
    return VietcapProvider(rate_limit_sec=settings.vietcap_rate_limit_sec)


def _build_repo(dry_run: bool) -> FundRepository:
    if dry_run:
        return _InMemoryRepository()
    return FundRepository()


@app.command()
def backfill(
    start_date: str = typer.Option("2021-01-01", help="Backfill start date (YYYY-MM-DD)."),
    end_date: str | None = typer.Option(None, help="Backfill end date (YYYY-MM-DD)."),
    watchlist: str = typer.Option("IDC", help="Comma-separated extra watchlist tickers."),
    symbols: str | None = typer.Option(None, help="Optional comma-separated symbol subset."),
    no_fundamentals: bool = typer.Option(False, "--no-fundamentals", help="Skip fundamentals sync."),
    mock: bool = typer.Option(False, "--mock", help="Use MockMarketDataProvider."),
    dry_run: bool = typer.Option(False, "--dry-run", help="Run without writing to Supabase."),
) -> None:
    """Backfill VNINDEX, VN30, VN100, and watchlist history from 2021-01-01."""
    s_date = _parse_cli_date(start_date) or date(2021, 1, 1)
    e_date = _parse_cli_date(end_date) or date.today()
    provider = _build_provider(mock=mock)
    repo = _build_repo(dry_run=dry_run)
    collector = DataCollector(provider=provider, repository=repo)

    result = collector.backfill(
        start_date=s_date,
        end_date=e_date,
        watchlist_symbols=_parse_csv(watchlist),
        symbols=_parse_csv(symbols) or None,
        include_fundamentals=not no_fundamentals,
    )
    console.print(
        f"[green]Backfill complete[/green]: "
        f"tickers={result.tickers_synced}, prices={result.prices_synced}, "
        f"fundamentals={result.fundamentals_synced}, errors={len(result.errors)}"
    )
    if result.errors:
        for err in result.errors[:10]:
            console.print(f"[yellow]Warning:[/yellow] {err}")


@app.command("run-daily")
def run_daily(
    as_of: str | None = typer.Option(None, "--date", help="Target date (YYYY-MM-DD)."),
    weekly: bool = typer.Option(False, "--weekly", help="Also generate weekly Markdown report."),
    watchlist: str = typer.Option("IDC", help="Comma-separated extra watchlist tickers."),
    symbols: str | None = typer.Option(None, help="Optional comma-separated symbol subset."),
    mock: bool = typer.Option(False, "--mock", help="Use MockMarketDataProvider."),
    dry_run: bool = typer.Option(False, "--dry-run", help="Run without writing to Supabase."),
) -> None:
    """Run daily sync, technical/fundamental analysis, NAV update, and Markdown report."""
    target_date = _parse_cli_date(as_of) or date.today()
    provider = _build_provider(mock=mock)
    repo = _build_repo(dry_run=dry_run)

    collector = DataCollector(provider=provider, repository=repo)
    sym_filter = _parse_csv(symbols) or None
    if dry_run:
        # Seed minimal recent history in memory so analyzer has enough bars for indicators
        from datetime import timedelta

        collection = collector.backfill(
            start_date=target_date - timedelta(days=400),
            end_date=target_date,
            watchlist_symbols=_parse_csv(watchlist),
            symbols=sym_filter,
            include_fundamentals=True,
        )
    else:
        collection = collector.sync_daily(
            as_of_date=target_date,
            watchlist_symbols=_parse_csv(watchlist),
            symbols=sym_filter,
        )

    analyzer = MarketAnalyzer(repository=repo)
    signals = analyzer.analyze_universe(as_of_date=target_date, symbols=sym_filter, persist=True)

    nav_calc = NavCalculator(repository=repo)
    nav_snapshot = nav_calc.calculate_and_save_daily_nav(nav_date=target_date, persist=True)

    reporter = ReportGenerator(repository=repo)
    daily_path = reporter.generate_daily_report(
        report_date=target_date,
        nav_snapshot=nav_snapshot,
        signals=signals,
    )
    weekly_path = None
    if weekly:
        weekly_path = reporter.generate_weekly_report(
            report_date=target_date,
            nav_snapshot=nav_snapshot,
            signals=signals,
        )

    table = Table(title=f"Daily Pipeline Summary ({target_date.isoformat()})")
    table.add_column("Metric")
    table.add_column("Value", justify="right")
    table.add_row("Tickers synced", str(collection.tickers_synced))
    table.add_row("Prices synced", str(collection.prices_synced))
    table.add_row("Signals generated", str(len(signals)))
    table.add_row("Total NAV (VND)", f"{nav_snapshot.total_nav:,.0f}")
    table.add_row("TWR Cumulative", f"{nav_snapshot.twr_cumulative * 100:+.2f}%")
    table.add_row("Daily Report", str(daily_path))
    if weekly_path is not None:
        table.add_row("Weekly Report", str(weekly_path))
    console.print(table)


@app.command("cash-in")
def cash_in(
    amount: float = typer.Argument(..., help="Cash amount in VND."),
    tx_date: str | None = typer.Option(None, "--date", help="Transaction date (YYYY-MM-DD)."),
    tx_type: str = typer.Option("DEPOSIT", "--type", help="DEPOSIT, WITHDRAW, DIVIDEND, or FEE."),
    note: str | None = typer.Option(None, "--note", help="Optional note."),
) -> None:
    """Record a cash deposit, withdrawal, dividend, or fee transaction."""
    target_date = _parse_cli_date(tx_date) or date.today()
    nav_calc = NavCalculator(repository=FundRepository())
    record = nav_calc.record_cash_transaction(
        tx_date=target_date,
        tx_type=tx_type.upper(),  # type: ignore[arg-type]
        amount=amount,
        note=note,
    )
    console.print(
        f"[green]Recorded {record['tx_type']}[/green]: "
        f"{float(record['amount']):,.0f} VND on {record['tx_date']}"
    )


@app.command()
def trade(
    side: str = typer.Argument(..., help="BUY or SELL."),
    symbol: str = typer.Argument(..., help="Ticker symbol (e.g. IDC, FPT)."),
    quantity: float = typer.Argument(..., help="Number of shares."),
    price: float = typer.Argument(..., help="Execution price in VND."),
    trade_date: str | None = typer.Option(None, "--date", help="Trade date (YYYY-MM-DD)."),
    fee: float | None = typer.Option(None, "--fee", help="Override brokerage fee (VND)."),
    tax: float | None = typer.Option(None, "--tax", help="Override sell tax (VND)."),
    note: str | None = typer.Option(None, "--note", help="Optional note."),
) -> None:
    """Record a BUY or SELL trade in trade_ledger with Vietnam fee and 0.1% sell tax."""
    target_date = _parse_cli_date(trade_date) or date.today()
    nav_calc = NavCalculator(repository=FundRepository())
    record = nav_calc.record_trade(
        trade_date=target_date,
        symbol=symbol,
        side=side.upper(),  # type: ignore[arg-type]
        quantity=quantity,
        price=price,
        fee=fee,
        tax=tax,
        note=note,
    )
    console.print(
        f"[green]Recorded {record['side']} {record['symbol']}[/green]: "
        f"{float(record['quantity']):,.0f} @ {float(record['price']):,.0f} VND "
        f"(fee={float(record['fee']):,.0f}, tax={float(record['tax']):,.0f}, "
        f"total={float(record['total_amount']):,.0f})"
    )


if __name__ == "__main__":
    app()
