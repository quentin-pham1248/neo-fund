"""Typer CLI entrypoint for vn-solo-fund."""

from __future__ import annotations

import json
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any

import typer
from rich.console import Console
from rich.table import Table

from fund.agents.analyzer import (
    MarketAnalyzer,
    MarketRegimeCalculator,
    MarketRegimeResult,
    VolumeProfileCalculator,
    VolumeProfileResult,
)
from fund.agents.collector import DataCollector
from fund.agents.fund_collector import InstitutionalFundCollector
from fund.agents.nav_calculator import (
    DailyNavSnapshot,
    NavCalculator,
    PortfolioAllocationCompliance,
    SleeveType,
    _normalize_sleeve,
)
from fund.agents.profiler import StockProfiler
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
        self.core_basket_targets: dict[tuple[str, str, str], dict[str, Any]] = {}
        self.sleeve_navs: dict[tuple[str, str], dict[str, Any]] = {}
        self.watchlist: dict[str, dict[str, Any]] = {}
        self.market_regimes: dict[str, dict[str, Any]] = {}
        self.volume_profiles: dict[tuple[str, str, int], dict[str, Any]] = {}
        self.institutional_funds: dict[str, dict[str, Any]] = {}
        self.fund_holdings: dict[tuple[str, str, str], dict[str, Any]] = {}
        self.corporate_events: dict[tuple[str, str, str], dict[str, Any]] = {}
        self.stock_profiles: dict[tuple[str, str], dict[str, Any]] = {}
        self._next_event_id: int = 1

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

    def get_latest_signals(
        self,
        signal_date: date | str | None = None,
    ) -> list[dict[str, Any]]:
        if not self.signals:
            return []
        target = signal_date.isoformat() if isinstance(signal_date, date) else signal_date
        if target is None:
            target = max(str(row["signal_date"]) for row in self.signals.values())
        rows = [row for row in self.signals.values() if str(row["signal_date"]) == target]
        return sorted(rows, key=lambda r: float(r.get("score") or 0.0), reverse=True)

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
        sleeve: str | None = None,
    ) -> list[dict[str, Any]]:
        s_iso = start_date.isoformat() if isinstance(start_date, date) else start_date
        e_iso = end_date.isoformat() if isinstance(end_date, date) else end_date
        rows = list(self.trades)
        if symbol:
            rows = [r for r in rows if str(r["symbol"]).upper() == symbol.upper()]
        if sleeve:
            slv = sleeve.strip().upper()
            rows = [r for r in rows if str(r.get("sleeve", "SATELLITE")).upper() == slv]
        if s_iso:
            rows = [r for r in rows if str(r["trade_date"])[:10] >= s_iso]
        if e_iso:
            rows = [r for r in rows if str(r["trade_date"])[:10] <= e_iso]
        return rows

    def insert_trade(self, trade: dict[str, Any]) -> dict[str, Any]:
        row = {**trade, "id": len(self.trades) + 1}
        self.trades.append(row)
        return row

    def get_cash_transactions(
        self,
        start_date: date | str | None = None,
        end_date: date | str | None = None,
        sleeve: str | None = None,
    ) -> list[dict[str, Any]]:
        s_iso = start_date.isoformat() if isinstance(start_date, date) else start_date
        e_iso = end_date.isoformat() if isinstance(end_date, date) else end_date
        rows = list(self.cash_txs)
        if sleeve:
            slv = sleeve.strip().upper()
            rows = [r for r in rows if str(r.get("sleeve", "SATELLITE")).upper() == slv]
        if s_iso:
            rows = [r for r in rows if str(r["tx_date"])[:10] >= s_iso]
        if e_iso:
            rows = [r for r in rows if str(r["tx_date"])[:10] <= e_iso]
        return rows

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

    def upsert_core_basket_targets(self, targets: list[dict[str, Any]]) -> int:
        for row in targets:
            bid = str(row["basket_id"]).strip()
            sym = str(row["symbol"]).strip().upper()
            eff = str(row["effective_from"])[:10]
            self.core_basket_targets[(bid, sym, eff)] = {
                **row,
                "basket_id": bid,
                "symbol": sym,
                "effective_from": eff,
            }
        return len(targets)

    def get_core_basket_targets(
        self,
        basket_id: str | None = None,
        only_active: bool = True,
    ) -> list[dict[str, Any]]:
        rows = list(self.core_basket_targets.values())
        if basket_id is not None:
            rows = [r for r in rows if str(r["basket_id"]) == basket_id.strip()]
        if only_active:
            rows = [r for r in rows if r.get("is_active", True)]
        return sorted(rows, key=lambda r: (str(r["basket_id"]), str(r["symbol"])))

    def upsert_sleeve_daily_nav(self, nav: dict[str, Any]) -> dict[str, Any]:
        dt = str(nav["nav_date"])[:10]
        slv = str(nav["sleeve"]).strip().upper()
        row = {**nav, "nav_date": dt, "sleeve": slv}
        self.sleeve_navs[(dt, slv)] = row
        return row

    def get_sleeve_daily_nav(
        self,
        sleeve: str | None = None,
        start_date: date | str | None = None,
        end_date: date | str | None = None,
    ) -> list[dict[str, Any]]:
        s_iso = start_date.isoformat() if isinstance(start_date, date) else start_date
        e_iso = end_date.isoformat() if isinstance(end_date, date) else end_date
        rows = list(self.sleeve_navs.values())
        if sleeve is not None:
            slv = sleeve.strip().upper()
            rows = [r for r in rows if str(r.get("sleeve", "")).upper() == slv]
        if s_iso:
            rows = [r for r in rows if str(r["nav_date"]) >= s_iso]
        if e_iso:
            rows = [r for r in rows if str(r["nav_date"]) <= e_iso]
        return sorted(rows, key=lambda r: (str(r["nav_date"]), str(r.get("sleeve", ""))))

    def upsert_watchlist(self, items: list[dict[str, Any]]) -> int:
        for row in items:
            self.watchlist[str(row["symbol"]).upper()] = dict(row)
        return len(items)

    def get_watchlist(
        self,
        group_type: str | None = None,
        only_active: bool = True,
    ) -> list[dict[str, Any]]:
        rows = list(self.watchlist.values())
        if only_active:
            rows = [r for r in rows if r.get("is_active", True)]
        if group_type is not None:
            rows = [r for r in rows if r.get("group_type") == group_type]
        return sorted(rows, key=lambda r: str(r["symbol"]))

    def upsert_market_regime(self, regime: dict[str, Any]) -> dict[str, Any]:
        week_id = str(regime["week_id"])
        row = {**regime, "as_of_date": str(regime["as_of_date"])[:10]}
        self.market_regimes[week_id] = row
        return row

    def get_market_regime(
        self,
        week_id: str | None = None,
        limit: int = 12,
    ) -> list[dict[str, Any]]:
        rows = list(self.market_regimes.values())
        if week_id is not None:
            rows = [r for r in rows if r.get("week_id") == week_id]
        rows = sorted(rows, key=lambda r: str(r["as_of_date"]), reverse=True)
        return rows if week_id is not None else rows[:limit]

    def get_latest_market_regime(self) -> dict[str, Any] | None:
        rows = self.get_market_regime(limit=1)
        return rows[0] if rows else None

    def upsert_volume_profiles(self, profiles: list[dict[str, Any]]) -> int:
        for row in profiles:
            self.upsert_volume_profile(row)
        return len(profiles)

    def upsert_volume_profile(self, profile: dict[str, Any]) -> dict[str, Any]:
        sym = str(profile["symbol"]).upper()
        dt = str(profile["as_of_date"])[:10]
        lb = int(profile["lookback_days"])
        row = {**profile, "symbol": sym, "as_of_date": dt, "lookback_days": lb}
        self.volume_profiles[(sym, dt, lb)] = row
        return row

    def get_volume_profile(
        self,
        symbol: str,
        as_of_date: date | str | None = None,
        lookback_days: int | None = None,
    ) -> list[dict[str, Any]]:
        sym = symbol.upper()
        dt_iso = as_of_date.isoformat() if isinstance(as_of_date, date) else as_of_date
        rows = [v for (s, _, _), v in self.volume_profiles.items() if s == sym]
        if dt_iso is not None:
            rows = [r for r in rows if str(r["as_of_date"]) == dt_iso]
        if lookback_days is not None:
            rows = [r for r in rows if int(r["lookback_days"]) == lookback_days]
        return sorted(rows, key=lambda r: str(r["as_of_date"]), reverse=True)

    def upsert_institutional_funds(self, funds: list[dict[str, Any]]) -> int:
        for row in funds:
            code = str(row["fund_code"]).upper()
            as_of = str(row["as_of_date"])[:10] if row.get("as_of_date") else None
            self.institutional_funds[code] = {**row, "fund_code": code, "as_of_date": as_of}
        return len(funds)

    def upsert_fund_holdings(self, holdings: list[dict[str, Any]]) -> int:
        for row in holdings:
            code = str(row["fund_code"]).upper()
            sym = str(row["symbol"]).upper()
            dt = str(row["report_date"])[:10]
            self.fund_holdings[(code, sym, dt)] = {
                **row,
                "fund_code": code,
                "symbol": sym,
                "report_date": dt,
            }
        return len(holdings)

    def get_institutional_funds(self) -> list[dict[str, Any]]:
        return sorted(self.institutional_funds.values(), key=lambda r: str(r["fund_code"]))

    def get_fund_holdings(
        self,
        fund_code: str | None = None,
        symbol: str | None = None,
    ) -> list[dict[str, Any]]:
        rows = list(self.fund_holdings.values())
        if fund_code:
            rows = [r for r in rows if str(r["fund_code"]).upper() == fund_code.strip().upper()]
        if symbol:
            rows = [r for r in rows if str(r["symbol"]).upper() == symbol.strip().upper()]
        return sorted(
            rows,
            key=lambda r: (str(r["report_date"]), float(r.get("weight_pct") or 0.0)),
            reverse=True,
        )

    def upsert_corporate_events(self, events: list[dict[str, Any]]) -> int:
        for row in events:
            sym = str(row["symbol"]).strip().upper()
            code = str(row["event_code"]).strip().upper()
            ex_dt = str(row["ex_date"])[:10]
            key = (sym, code, ex_dt)
            existing = self.corporate_events.get(key)
            event_id = existing["id"] if existing else self._next_event_id
            if not existing:
                self._next_event_id += 1
            self.corporate_events[key] = {
                **row,
                "id": row.get("id", event_id),
                "symbol": sym,
                "event_code": code,
                "ex_date": ex_dt,
                "status": str(row.get("status") or (existing or {}).get("status") or "PENDING"),
            }
        return len(events)

    def get_corporate_events(
        self,
        symbol: str | None = None,
        start_date: date | str | None = None,
        end_date: date | str | None = None,
        status: str | None = None,
    ) -> list[dict[str, Any]]:
        s_iso = start_date.isoformat() if isinstance(start_date, date) else start_date
        e_iso = end_date.isoformat() if isinstance(end_date, date) else end_date
        rows = list(self.corporate_events.values())
        if symbol:
            sym = symbol.strip().upper()
            rows = [r for r in rows if str(r["symbol"]).upper() == sym]
        if s_iso:
            rows = [r for r in rows if str(r["ex_date"]) >= s_iso]
        if e_iso:
            rows = [r for r in rows if str(r["ex_date"]) <= e_iso]
        if status:
            st = status.strip().upper()
            rows = [r for r in rows if str(r.get("status", "")).upper() == st]
        return sorted(rows, key=lambda r: (str(r["ex_date"]), str(r["symbol"])))

    def update_corporate_event_status(
        self,
        event_id: int,
        status: str,
    ) -> dict[str, Any] | None:
        for key, row in self.corporate_events.items():
            if row.get("id") == event_id:
                updated = {**row, "status": status.strip().upper()}
                self.corporate_events[key] = updated
                return updated
        return None

    def upsert_stock_profiles(self, rows: list[dict[str, Any]]) -> int:
        for row in rows:
            sym = str(row["symbol"]).strip().upper()
            dt = str(row["profile_date"])[:10]
            self.stock_profiles[(sym, dt)] = {**row, "symbol": sym, "profile_date": dt}
        return len(rows)

    def get_latest_stock_profiles(
        self,
        profile_date: date | str | None = None,
        peer_group: str | None = None,
    ) -> list[dict[str, Any]]:
        if not self.stock_profiles:
            return []
        target = profile_date.isoformat() if isinstance(profile_date, date) else profile_date
        if target is None:
            target = max(str(row["profile_date"]) for row in self.stock_profiles.values())
        rows = [row for row in self.stock_profiles.values() if str(row["profile_date"]) == target]
        if peer_group is not None:
            pg = peer_group.strip().upper()
            rows = [row for row in rows if str(row.get("peer_group") or "").upper() == pg]
        return sorted(rows, key=lambda r: str(r["symbol"]))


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
    return VietcapProvider(
        rate_limit_sec=settings.vietcap_rate_limit_sec,
        access_token=settings.vietcap_access_token or None,
        refresh_token=settings.vietcap_refresh_token or None,
        username=settings.vietcap_username or None,
        password=settings.vietcap_password or None,
    )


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


def _run_raw_sync(
    as_of: str | None,
    watchlist: str,
    symbols: str | None,
    mock: bool,
    dry_run: bool,
    include_fundamentals: bool = True,
) -> tuple[FundRepository, date]:
    """Sync raw Vietcap market data (tickers, prices, optionally fundamentals) to Supabase."""
    target_date = _parse_cli_date(as_of) or date.today()
    provider = _build_provider(mock=mock)
    repo = _build_repo(dry_run=dry_run)

    collector = DataCollector(provider=provider, repository=repo)
    sym_filter = _parse_csv(symbols) or None
    if dry_run:
        collection = collector.backfill(
            start_date=target_date - timedelta(days=400),
            end_date=target_date,
            watchlist_symbols=_parse_csv(watchlist),
            symbols=sym_filter,
            include_fundamentals=include_fundamentals,
        )
    else:
        collection = collector.sync_daily(
            as_of_date=target_date,
            watchlist_symbols=_parse_csv(watchlist),
            symbols=sym_filter,
            include_fundamentals=include_fundamentals,
        )

    table = Table(title=f"Daily Raw Data Sync ({target_date.isoformat()})")
    table.add_column("Metric")
    table.add_column("Value", justify="right")
    table.add_row("Tickers synced", str(collection.tickers_synced))
    table.add_row("Prices synced", str(collection.prices_synced))
    table.add_row("Fundamentals synced", str(collection.fundamentals_synced))
    table.add_row("Errors", str(len(collection.errors)))
    console.print(table)
    if collection.errors:
        for err in collection.errors[:10]:
            console.print(f"[yellow]Warning:[/yellow] {err}")
    if not mock and collection.prices_synced == 0 and collection.errors:
        console.print(
            "[red]Error:[/red] Raw data sync fetched 0 prices with errors; aborting to avoid stale signals/NAV."
        )
        raise typer.Exit(code=1)
    return repo, target_date


def _resolve_banking_symbols(repo: FundRepository) -> list[str]:
    """Fetch active BANK watchlist symbols from repository (returns [] if unavailable)."""
    try:
        rows = repo.get_watchlist(group_type="BANK", only_active=True)
        return [str(r["symbol"]).upper() for r in rows if r.get("symbol")]
    except Exception:
        return []


def _resolve_core_targets(repo: FundRepository) -> list[dict[str, Any]]:
    """Fetch active core_basket_targets rows from repository (returns [] if unavailable)."""
    try:
        get_targets = getattr(repo, "get_core_basket_targets", None)
        if callable(get_targets):
            return list(get_targets(only_active=True))
    except Exception:
        pass
    return []


def _normalize_cli_sleeve(sleeve: str) -> SleeveType:
    """Validate and normalize a CLI --sleeve option value."""
    try:
        return _normalize_sleeve(sleeve)
    except ValueError as exc:
        raise typer.BadParameter(str(exc)) from exc


def _compute_market_regime(
    repo: FundRepository,
    target_date: date,
    persist: bool = True,
) -> MarketRegimeResult | None:
    """Compute weekly Market Regime (VSA/Wyckoff) and optionally persist to Supabase."""
    vnindex_prices = repo.get_prices("VNINDEX", end_date=target_date)
    if not vnindex_prices:
        return None
    vn30_prices = repo.get_prices("VN30", end_date=target_date)

    tickers = repo.get_tickers(only_vn100=True)
    if not tickers:
        tickers = repo.get_tickers()
    universe_prices: dict[str, list[dict[str, Any]]] = {}
    for t in tickers:
        sym = str(t["symbol"]).upper()
        if sym in {"VNINDEX", "VN30"}:
            continue
        rows = repo.get_prices(sym, end_date=target_date)
        if rows:
            universe_prices[sym] = rows

    calc = MarketRegimeCalculator()
    result = calc.calculate(
        vnindex_prices=vnindex_prices,
        vn30_prices=vn30_prices,
        universe_prices=universe_prices or None,
        as_of_date=target_date,
    )
    if result is not None and persist:
        repo.upsert_market_regime(result.to_db_dict())
    return result


def _compute_volume_profiles(
    repo: FundRepository,
    symbols: list[str],
    target_date: date,
    lookback_days: int = 250,
    persist: bool = True,
) -> list[VolumeProfileResult]:
    """Compute Volume Profile (POC/VAH/VAL/HVN/LVN) for target symbols and persist."""
    calc = VolumeProfileCalculator(default_lookback_days=lookback_days)
    results: list[VolumeProfileResult] = []
    for sym in dict.fromkeys(s.upper() for s in symbols):
        if sym in {"VNINDEX", "VN30"}:
            continue
        prices = repo.get_prices(sym, end_date=target_date)
        if not prices:
            continue
        res = calc.calculate(
            symbol=sym,
            prices=prices,
            lookback_days=lookback_days,
            as_of_date=target_date,
        )
        if res is not None:
            results.append(res)
    if results and persist:
        repo.upsert_volume_profiles([r.to_db_dict() for r in results])
    return results


def _print_compliance_table(compliance: PortfolioAllocationCompliance) -> None:
    """Render PortfolioAllocationCompliance summary to console."""
    table = Table(title=f"Portfolio Compliance ({compliance.market_regime})")
    table.add_column("Bucket")
    table.add_column("Actual", justify="right")
    table.add_column("Target / Limit", justify="right")
    table.add_column("Status")

    bank_target = (
        "0%"
        if compliance.bank_target_max_pct == 0.0
        else f"{compliance.bank_target_min_pct:.0f}-{compliance.bank_target_max_pct:.0f}%"
    )
    table.add_row(
        f"Core ({compliance.core_symbol})",
        f"{compliance.core_pct:.2f}%",
        f"{compliance.core_target_pct:.0f}%",
        "[green]OK[/green]" if compliance.core_compliant else "[yellow]DRIFT[/yellow]",
    )
    if compliance.core_mode == "BASKET":
        table.add_row(
            "Satellite Sleeve",
            f"{compliance.sat_sleeve_pct:.2f}%",
            f"{compliance.sat_target_pct:.0f}%",
            "[green]OK[/green]" if abs(compliance.sat_sleeve_pct - compliance.sat_target_pct) < 5.0 else "[yellow]DRIFT[/yellow]",
        )
    table.add_row(
        "Banking Watchlist (SAT)",
        f"{compliance.bank_pct:.2f}%",
        bank_target,
        "[green]OK[/green]" if compliance.bank_compliant else "[red]VIOLATION[/red]",
    )
    if compliance.core_mode == "BASKET":
        table.add_row(
            "Total Bank (CORE+SAT, info)",
            f"{compliance.total_bank_pct:.2f}%",
            "-",
            "[cyan]INFO[/cyan]",
        )
    sat_name = compliance.max_single_satellite_symbol or "-"
    table.add_row(
        f"Max Satellite ({sat_name})",
        f"{compliance.max_single_satellite_pct:.2f}%",
        f"<= {compliance.single_satellite_limit_pct:.0f}%",
        "[green]OK[/green]" if compliance.single_satellite_compliant else "[red]VIOLATION[/red]",
    )
    table.add_row(
        "Margin",
        f"{compliance.margin_pct:.2f}%",
        f"<= {compliance.max_margin_allowed_pct:.0f}%",
        "[green]OK[/green]" if compliance.margin_compliant else "[red]VIOLATION[/red]",
    )
    table.add_row("Cash", f"{compliance.cash_pct:.2f}%", "-", "-")
    console.print(table)
    if compliance.violations:
        for v in compliance.violations:
            console.print(f"[red]Compliance violation:[/red] {v}")


@app.command("sync-daily")
def sync_daily(
    as_of: str | None = typer.Option(None, "--date", help="Target date (YYYY-MM-DD)."),
    watchlist: str = typer.Option("IDC", help="Comma-separated extra watchlist tickers."),
    symbols: str | None = typer.Option(None, help="Optional comma-separated symbol subset."),
    no_fundamentals: bool = typer.Option(False, "--no-fundamentals", help="Skip fundamentals sync."),
    mock: bool = typer.Option(False, "--mock", help="Use MockMarketDataProvider."),
    dry_run: bool = typer.Option(False, "--dry-run", help="Run without writing to Supabase."),
) -> None:
    """Sync daily raw Vietcap data to Supabase (no extra calculations or MD reports)."""
    _run_raw_sync(
        as_of=as_of,
        watchlist=watchlist,
        symbols=symbols,
        mock=mock,
        dry_run=dry_run,
        include_fundamentals=not no_fundamentals,
    )


@app.command("sync-fundamentals")
def sync_fundamentals(
    start_year: int | None = typer.Option(
        None,
        "--start-year",
        help="Start year for fundamentals sync (defaults to current year - 1).",
    ),
    watchlist: str = typer.Option("IDC", help="Comma-separated extra watchlist tickers."),
    symbols: str | None = typer.Option(None, help="Optional comma-separated symbol subset."),
    mock: bool = typer.Option(False, "--mock", help="Use MockMarketDataProvider."),
    dry_run: bool = typer.Option(False, "--dry-run", help="Run without writing to Supabase."),
) -> None:
    """Sync quarterly/annual fundamentals data to Supabase."""
    provider = _build_provider(mock=mock)
    repo = _build_repo(dry_run=dry_run)
    collector = DataCollector(provider=provider, repository=repo)
    result = collector.sync_fundamentals(
        start_year=start_year,
        watchlist_symbols=_parse_csv(watchlist),
        symbols=_parse_csv(symbols) or None,
    )
    table = Table(title="Fundamentals Sync")
    table.add_column("Metric")
    table.add_column("Value", justify="right")
    table.add_row("Tickers synced", str(result.tickers_synced))
    table.add_row("Fundamentals synced", str(result.fundamentals_synced))
    table.add_row("Errors", str(len(result.errors)))
    console.print(table)
    if result.errors:
        for err in result.errors[:10]:
            console.print(f"[yellow]Warning:[/yellow] {err}")


@app.command("run-daily")
def run_daily(
    as_of: str | None = typer.Option(None, "--date", help="Target date (YYYY-MM-DD)."),
    watchlist: str = typer.Option("IDC", help="Comma-separated extra watchlist tickers."),
    symbols: str | None = typer.Option(None, help="Optional comma-separated symbol subset."),
    no_fundamentals: bool = typer.Option(False, "--no-fundamentals", help="Skip fundamentals sync."),
    mock: bool = typer.Option(False, "--mock", help="Use MockMarketDataProvider."),
    dry_run: bool = typer.Option(False, "--dry-run", help="Run without writing to Supabase."),
) -> None:
    """Run daily data sync, signals, NAV/margin accounting, compliance check, and daily report."""
    repo, target_date = _run_raw_sync(
        as_of=as_of,
        watchlist=watchlist,
        symbols=symbols,
        mock=mock,
        dry_run=dry_run,
        include_fundamentals=not no_fundamentals,
    )
    sym_filter = _parse_csv(symbols) or None
    try:
        event_collector = DataCollector(
            provider=_build_provider(mock=mock),
            repository=repo,
        )
        synced_events = event_collector.sync_corporate_events(
            symbols=sym_filter,
            from_date=target_date - timedelta(days=30),
        )
        console.print(f"[cyan]Corporate events synced[/cyan]: {synced_events}")
    except Exception as exc:
        console.print(f"[yellow]Warning:[/yellow] Corporate events sync failed: {exc}")

    signals = MarketAnalyzer(repo).analyze_universe(
        as_of_date=target_date,
        symbols=sym_filter,
        persist=True,
    )
    nav_calc = NavCalculator(repo)
    try:
        applied_events = nav_calc.apply_due_corporate_events(target_date)
        if applied_events:
            console.print(
                f"[cyan]Applied due corporate events[/cyan]: {len(applied_events)}"
            )
    except Exception as exc:
        console.print(
            f"[yellow]Warning:[/yellow] Failed to apply due corporate events: {exc}"
        )

    snapshot, sleeve_snapshots = nav_calc.compute_and_save_dual_sleeve_nav(
        nav_date=target_date,
        persist=True,
    )

    latest_regime = repo.get_latest_market_regime()
    regime_label = str((latest_regime or {}).get("regime") or "NEUTRAL")
    banking_symbols = _resolve_banking_symbols(repo)
    core_targets = _resolve_core_targets(repo)
    compliance = nav_calc.check_allocation_compliance(
        snapshot=snapshot,
        banking_symbols=banking_symbols,
        market_regime=regime_label,
        core_targets=core_targets or None,
        sleeve_snapshots=sleeve_snapshots,
    )
    attribution = nav_calc.get_layer_attribution(end_date=target_date)

    corporate_events: list[dict[str, Any]] = []
    try:
        corporate_events = repo.get_corporate_events(
            start_date=target_date - timedelta(days=14),
            end_date=target_date + timedelta(days=14),
        )
    except Exception:
        corporate_events = []

    report_path = ReportGenerator(repo).generate_daily_report(
        report_date=target_date,
        nav_snapshot=snapshot,
        signals=signals,
        market_regime=latest_regime,
        compliance=compliance,
        corporate_events=corporate_events,
        sleeve_snapshots=sleeve_snapshots,
        attribution=attribution,
        core_targets=core_targets or None,
    )
    console.print(
        f"[green]Daily pipeline complete[/green]: "
        f"NAV={snapshot.total_nav:,.0f} VND, signals={len(signals)}, "
        f"regime={regime_label}, compliant={compliance.is_compliant}, "
        f"report={report_path}"
    )


def _snapshot_from_nav_row(row: dict[str, Any] | None, fallback_date: date) -> DailyNavSnapshot:
    """Construct a read-only DailyNavSnapshot from a portfolio_daily_nav DB row."""
    if not row:
        return DailyNavSnapshot(
            nav_date=fallback_date,
            cash_balance=0.0,
            equity_value=0.0,
            total_nav=0.0,
            net_cash_flow=0.0,
            daily_return=0.0,
            twr_cumulative=0.0,
            realized_pnl=0.0,
            unrealized_pnl=0.0,
            vnindex_close=None,
            holdings=[],
        )
    nav_dt_raw = row.get("nav_date")
    nav_dt = date.fromisoformat(str(nav_dt_raw)[:10]) if nav_dt_raw else fallback_date
    vnidx = row.get("vnindex_close")
    bench = row.get("benchmark_vnindex_return")
    return DailyNavSnapshot(
        nav_date=nav_dt,
        cash_balance=float(row.get("cash_balance") or 0.0),
        equity_value=float(row.get("equity_value") or 0.0),
        total_nav=float(row.get("total_nav") or 0.0),
        net_cash_flow=float(row.get("net_cash_flow") or 0.0),
        daily_return=float(row.get("daily_return") or 0.0),
        twr_cumulative=float(row.get("twr_cumulative") or 0.0),
        realized_pnl=float(row.get("realized_pnl") or 0.0),
        unrealized_pnl=float(row.get("unrealized_pnl") or 0.0),
        vnindex_close=float(vnidx) if vnidx is not None else None,
        holdings=[],
        margin_debt=float(row.get("margin_debt") or 0.0),
        daily_margin_interest=float(row.get("daily_margin_interest") or 0.0),
        equity_ratio=float(row.get("equity_ratio") or 0.0),
        benchmark_vnindex_return=float(bench) if bench is not None else None,
    )


@app.command("run-weekly")
def run_weekly(
    as_of: str | None = typer.Option(None, "--date", help="Target date (YYYY-MM-DD)."),
    symbols: str | None = typer.Option(None, help="Optional comma-separated symbol subset."),
    lookback: int = typer.Option(250, "--lookback", help="Volume Profile lookback days (180-500)."),
    dry_run: bool = typer.Option(False, "--dry-run", help="Run without writing to Supabase."),
) -> None:
    """Run weekly Layer 1 pipeline: Market Regime, Volume Profile, Benchmark & Report."""
    target_date = _parse_cli_date(as_of) or date.today()
    repo = _build_repo(dry_run=dry_run)
    sym_filter = _parse_csv(symbols) or None

    regime_result = _compute_market_regime(repo, target_date=target_date, persist=True)

    # Target symbols for Volume Profile: explicit symbols, active watchlist, or VN30
    vp_symbols: list[str] = list(sym_filter or [])
    try:
        vp_symbols.extend(
            str(r["symbol"]).upper() for r in repo.get_watchlist(only_active=True) if r.get("symbol")
        )
    except Exception:
        pass
    if not vp_symbols:
        vp_symbols.extend(
            str(t["symbol"]).upper() for t in repo.get_tickers(only_vn30=True)
        )
    volume_profiles = _compute_volume_profiles(
        repo=repo,
        symbols=vp_symbols,
        target_date=target_date,
        lookback_days=lookback,
        persist=True,
    )

    # Pure P&V Stock Profiles focused on the active watchlist (with full peer-group context)
    watchlist_profiles: list[Any] = []
    previous_stock_profiles: dict[str, Any] = {}
    latest_prices: dict[str, float] = {}
    if vp_symbols:
        profiler = StockProfiler()
        focus_syms = {s.upper() for s in vp_symbols if s}
        universe_syms = set(focus_syms)
        for s in list(focus_syms):
            pg = profiler.get_peer_group(s)
            if pg is not None:
                universe_syms.update(profiler.peer_groups.get(pg, []))
        prof_start = target_date - timedelta(days=450)
        try:
            idx_prices = repo.get_prices("VNINDEX", start_date=prof_start, end_date=target_date)
            universe_prices = {
                s: repo.get_prices(s, start_date=prof_start, end_date=target_date)
                for s in sorted(universe_syms)
            }
            for s in focus_syms:
                rows = universe_prices.get(s) or []
                if rows:
                    last_row = rows[-1]
                    last_close = (
                        last_row.get("close")
                        if isinstance(last_row, dict)
                        else getattr(last_row, "close", None)
                    )
                    if last_close is not None:
                        latest_prices[s] = float(last_close)

            # Capture previous stored profiles strictly before current run's upsert
            try:
                prev_rows = repo.get_latest_stock_profiles()
                for row in prev_rows:
                    sym_u = str(row.get("symbol", "")).upper()
                    if sym_u in focus_syms:
                        previous_stock_profiles[sym_u] = row
            except Exception:
                previous_stock_profiles = {}

            all_profiles = profiler.profile_universe(
                universe_prices=universe_prices,
                index_prices=idx_prices,
                as_of_date=target_date,
                market_regime=(regime_result.regime if regime_result is not None else None),
            )
            watchlist_profiles = [p for p in all_profiles if p.symbol in focus_syms]
            if watchlist_profiles and not dry_run:
                try:
                    repo.upsert_stock_profiles([p.to_db_dict() for p in watchlist_profiles])
                except Exception as exc:
                    console.print(
                        f"[yellow]Skipped persisting stock profiles (apply 011_stock_profiles.sql if missing): {exc}[/yellow]"
                    )
        except Exception as exc:
            console.print(f"[yellow]Skipped Pure P&V watchlist profiling: {exc}[/yellow]")

    nav_calc = NavCalculator(repo)
    core_targets = _resolve_core_targets(repo)
    banking_symbols = _resolve_banking_symbols(repo)
    regime_label = (
        regime_result.regime
        if regime_result is not None
        else str((repo.get_latest_market_regime() or {}).get("regime") or "NEUTRAL")
    )

    try:
        snapshot, live_sleeve_snaps = nav_calc.compute_and_save_dual_sleeve_nav(
            nav_date=target_date,
            persist=False,
        )
        sleeve_snapshots: dict[str, Any] = dict(live_sleeve_snaps)
    except Exception:
        nav_rows = repo.get_daily_nav(end_date=target_date)
        snapshot = _snapshot_from_nav_row(nav_rows[-1] if nav_rows else None, fallback_date=target_date)
        sleeve_snapshots = {}

    if not sleeve_snapshots:
        try:
            get_sleeve_nav = getattr(repo, "get_sleeve_daily_nav", None)
            if callable(get_sleeve_nav):
                slv_rows = get_sleeve_nav(end_date=target_date)
                for row in slv_rows:
                    slv_name = str(row.get("sleeve", "")).upper()
                    if slv_name in ("CORE", "SATELLITE"):
                        sleeve_snapshots[slv_name] = row
        except Exception:
            sleeve_snapshots = {}

    compliance = nav_calc.check_allocation_compliance(
        snapshot=snapshot,
        banking_symbols=banking_symbols,
        market_regime=regime_label,
        core_targets=core_targets or None,
        sleeve_snapshots=sleeve_snapshots or None,
    )

    signals = repo.get_latest_signals()
    if sym_filter:
        allowed = {s.upper() for s in sym_filter}
        signals = [s for s in signals if str(s.get("symbol", "")).upper() in allowed]

    benchmark = nav_calc.compare_with_vnindex(end_date=target_date)
    attribution = nav_calc.get_layer_attribution(end_date=target_date)

    report_path = ReportGenerator(repo).generate_weekly_report(
        report_date=target_date,
        nav_snapshot=snapshot,
        signals=signals,
        market_regime=regime_result,
        compliance=compliance,
        benchmark=benchmark,
        volume_profiles=volume_profiles,
        stock_profiles=watchlist_profiles,
        previous_stock_profiles=previous_stock_profiles or None,
        latest_prices=latest_prices or None,
        sleeve_snapshots=sleeve_snapshots or None,
        attribution=attribution,
        core_targets=core_targets or None,
    )

    if regime_result is not None:
        console.print(
            f"[cyan]Market Regime ({regime_result.week_id})[/cyan]: "
            f"{regime_result.regime} | max_margin={regime_result.max_margin_allowed * 100:.0f}% | "
            f"dist_days={regime_result.distribution_days} | {regime_result.notes}"
        )
    console.print(
        f"[green]Weekly pipeline complete[/green]: "
        f"NAV={snapshot.total_nav:,.0f} VND, volume_profiles={len(volume_profiles)}, "
        f"stock_profiles={len(watchlist_profiles)}, signals={len(signals)}, report={report_path}"
    )


@app.command("check-compliance")
def check_compliance(
    as_of: str | None = typer.Option(None, "--date", help="Target date (YYYY-MM-DD)."),
    regime: str | None = typer.Option(
        None,
        "--regime",
        help="Override market regime (RISK_ON, NEUTRAL, RISK_OFF).",
    ),
    dry_run: bool = typer.Option(False, "--dry-run", help="Run without Supabase."),
) -> None:
    """Check portfolio Core-Satellite & margin compliance against fund rules."""
    target_date = _parse_cli_date(as_of) or date.today()
    repo = _build_repo(dry_run=dry_run)
    nav_calc = NavCalculator(repo)
    snapshot, sleeve_snapshots = nav_calc.compute_and_save_dual_sleeve_nav(
        nav_date=target_date,
        persist=False,
    )

    if regime:
        regime_label = regime.strip().upper()
    else:
        latest = repo.get_latest_market_regime()
        regime_label = str((latest or {}).get("regime") or "NEUTRAL")

    banking_symbols = _resolve_banking_symbols(repo)
    core_targets = _resolve_core_targets(repo)
    compliance = nav_calc.check_allocation_compliance(
        snapshot=snapshot,
        banking_symbols=banking_symbols,
        market_regime=regime_label,
        core_targets=core_targets or None,
        sleeve_snapshots=sleeve_snapshots,
    )
    _print_compliance_table(compliance)


@app.command("cash-in")
def cash_in(
    amount: float = typer.Argument(..., help="Cash amount in VND."),
    tx_date: str | None = typer.Option(None, "--date", help="Transaction date (YYYY-MM-DD)."),
    tx_type: str = typer.Option("DEPOSIT", "--type", help="DEPOSIT, WITHDRAW, DIVIDEND, or FEE."),
    sleeve: str | None = typer.Option(
        None,
        "--sleeve",
        help="Optional sleeve (core|satellite). If omitted on DEPOSIT, auto-splits 40% CORE / 60% SATELLITE.",
    ),
    note: str | None = typer.Option(None, "--note", help="Optional note."),
) -> None:
    """Record a cash deposit, withdrawal, dividend, or fee transaction."""
    target_date = _parse_cli_date(tx_date) or date.today()
    tx_type_upper = tx_type.strip().upper()
    nav_calc = NavCalculator(repository=FundRepository())

    if sleeve is None and tx_type_upper == "DEPOSIT":
        core_amount = round(amount * 0.40, 2)
        sat_amount = round(amount - core_amount, 2)
        base_note = note or "Auto 40/60 deposit split"
        core_rec = nav_calc.record_cash_transaction(
            tx_date=target_date,
            tx_type="DEPOSIT",
            amount=core_amount,
            note=f"{base_note} [CORE 40%]",
            sleeve="CORE",
        )
        sat_rec = nav_calc.record_cash_transaction(
            tx_date=target_date,
            tx_type="DEPOSIT",
            amount=sat_amount,
            note=f"{base_note} [SATELLITE 60%]",
            sleeve="SATELLITE",
        )
        console.print(
            f"[green]Recorded DEPOSIT (40/60 split)[/green]: "
            f"CORE={float(core_rec['amount']):,.0f} VND, "
            f"SATELLITE={float(sat_rec['amount']):,.0f} VND "
            f"(total={amount:,.0f} VND) on {target_date.isoformat()}"
        )
        return

    norm_sleeve = _normalize_cli_sleeve(sleeve) if sleeve is not None else "SATELLITE"
    record = nav_calc.record_cash_transaction(
        tx_date=target_date,
        tx_type=tx_type_upper,  # type: ignore[arg-type]
        amount=amount,
        note=note,
        sleeve=norm_sleeve,
    )
    console.print(
        f"[green]Recorded {record['tx_type']} [{norm_sleeve}][/green]: "
        f"{float(record['amount']):,.0f} VND on {record['tx_date']}"
    )


@app.command("transfer-cash")
def transfer_cash(
    from_sleeve: str = typer.Option(..., "--from", help="Source sleeve (core|satellite)."),
    to_sleeve: str = typer.Option(..., "--to", help="Destination sleeve (core|satellite)."),
    amount: float = typer.Option(..., "--amount", help="Transfer amount in VND."),
    tx_date: str | None = typer.Option(None, "--date", help="Transfer date (YYYY-MM-DD)."),
    note: str | None = typer.Option(None, "--note", help="Optional note."),
) -> None:
    """Record a TWR-neutral internal cash transfer between CORE and SATELLITE."""
    src = _normalize_cli_sleeve(from_sleeve)
    dst = _normalize_cli_sleeve(to_sleeve)
    target_date = _parse_cli_date(tx_date) or date.today()
    nav_calc = NavCalculator(repository=FundRepository())
    out_rec, in_rec = nav_calc.transfer_cash(
        tx_date=target_date,
        from_sleeve=src,
        to_sleeve=dst,
        amount=amount,
        note=note,
    )
    console.print(
        f"[green]Transferred cash {src} -> {dst}[/green]: "
        f"{float(out_rec['amount']):,.0f} VND on {in_rec['tx_date']} (TWR-neutral)"
    )


@app.command()
def trade(
    side: str = typer.Argument(..., help="BUY or SELL."),
    symbol: str = typer.Argument(..., help="Ticker symbol (e.g. IDC, FPT)."),
    quantity: float = typer.Argument(..., help="Number of shares."),
    price: float = typer.Argument(..., help="Execution price in VND."),
    trade_date: str | None = typer.Option(None, "--date", help="Trade date (YYYY-MM-DD)."),
    sleeve: str = typer.Option("satellite", "--sleeve", help="Target sleeve (core|satellite)."),
    fee: float | None = typer.Option(None, "--fee", help="Override brokerage fee (VND)."),
    tax: float | None = typer.Option(None, "--tax", help="Override sell tax (VND)."),
    note: str | None = typer.Option(None, "--note", help="Optional note."),
) -> None:
    """Record a BUY or SELL trade in trade_ledger with Vietnam fee and 0.1% sell tax."""
    target_date = _parse_cli_date(trade_date) or date.today()
    norm_sleeve = _normalize_cli_sleeve(sleeve)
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
        sleeve=norm_sleeve,
    )
    console.print(
        f"[green]Recorded {record['side']} {record['symbol']} [{norm_sleeve}][/green]: "
        f"{float(record['quantity']):,.0f} @ {float(record['price']):,.0f} VND "
        f"(fee={float(record['fee']):,.0f}, tax={float(record['tax']):,.0f}, "
        f"total={float(record['total_amount']):,.0f})"
    )


@app.command(name="sync-events")
def sync_events(
    symbols: str | None = typer.Option(None, help="Optional comma-separated symbol subset."),
    from_date: str | None = typer.Option(None, "--from-date", help="Start date (YYYY-MM-DD)."),
    to_date: str | None = typer.Option(None, "--to-date", help="End date (YYYY-MM-DD)."),
    mock: bool = typer.Option(False, "--mock", help="Use MockMarketDataProvider."),
    dry_run: bool = typer.Option(False, "--dry-run", help="Run without writing to Supabase."),
) -> None:
    """Sync corporate events (dividends, stock issues) to Supabase."""
    provider = _build_provider(mock=mock)
    repo = _build_repo(dry_run=dry_run)
    collector = DataCollector(provider=provider, repository=repo)
    count = collector.sync_corporate_events(
        symbols=_parse_csv(symbols) or None,
        from_date=_parse_cli_date(from_date),
        to_date=_parse_cli_date(to_date),
    )
    console.print(f"[green]Corporate events synced[/green]: {count} events")


@app.command()
def dividend(
    symbol: str = typer.Argument(..., help="Ticker symbol (e.g. FPT, ACB)."),
    amount: float = typer.Argument(..., help="Total cash dividend amount in VND."),
    tx_date: str | None = typer.Option(None, "--date", help="Payment/transaction date (YYYY-MM-DD)."),
    sleeve: str = typer.Option("satellite", "--sleeve", help="Target sleeve (core|satellite)."),
    currency: str = typer.Option("VND", "--currency", help="Currency code."),
    note: str | None = typer.Option(None, "--note", help="Optional note."),
) -> None:
    """Record a cash dividend transaction for a portfolio holding."""
    target_date = _parse_cli_date(tx_date) or date.today()
    norm_sleeve = _normalize_cli_sleeve(sleeve)
    nav_calc = NavCalculator(repository=FundRepository())
    record = nav_calc.record_dividend(
        tx_date=target_date,
        symbol=symbol,
        amount=amount,
        currency=currency,
        note=note,
        sleeve=norm_sleeve,
    )
    console.print(
        f"[green]Recorded DIVIDEND ({symbol.strip().upper()}) [{norm_sleeve}][/green]: "
        f"{float(record['amount']):,.0f} {record.get('currency', currency.upper())} "
        f"on {record['tx_date']}"
    )


@app.command(name="corporate-action")
def corporate_action(
    side: str = typer.Argument(
        ...,
        help="Action type: STOCK_DIVIDEND, BONUS, SPLIT, or RIGHTS_ISSUE.",
    ),
    symbol: str = typer.Argument(..., help="Ticker symbol (e.g. FPT, ACB)."),
    quantity: float = typer.Argument(..., help="Number of additional shares received/subscribed."),
    price: float = typer.Option(
        0.0,
        "--price",
        help="Issue price per share in VND (for RIGHTS_ISSUE; 0 for bonus/split).",
    ),
    trade_date: str | None = typer.Option(None, "--date", help="Execution date (YYYY-MM-DD)."),
    sleeve: str = typer.Option("satellite", "--sleeve", help="Target sleeve (core|satellite)."),
    fee: float | None = typer.Option(None, "--fee", help="Override fee (VND)."),
    tax: float | None = typer.Option(None, "--tax", help="Override tax (VND)."),
    note: str | None = typer.Option(None, "--note", help="Optional note."),
) -> None:
    """Record a stock corporate action (STOCK_DIVIDEND, BONUS, SPLIT, or RIGHTS_ISSUE)."""
    side_upper = side.strip().upper()
    allowed_sides = ("STOCK_DIVIDEND", "BONUS", "SPLIT", "RIGHTS_ISSUE")
    if side_upper not in allowed_sides:
        raise typer.BadParameter(
            f"Invalid side '{side}'. Must be one of: {', '.join(allowed_sides)}."
        )
    target_date = _parse_cli_date(trade_date) or date.today()
    norm_sleeve = _normalize_cli_sleeve(sleeve)
    nav_calc = NavCalculator(repository=FundRepository())
    record = nav_calc.record_corporate_action(
        trade_date=target_date,
        symbol=symbol,
        side=side_upper,  # type: ignore[arg-type]
        quantity=quantity,
        price=price,
        fee=fee,
        tax=tax,
        note=note,
        sleeve=norm_sleeve,
    )
    console.print(
        f"[green]Recorded {record['side']} {record['symbol']} [{norm_sleeve}][/green]: "
        f"{float(record['quantity']):,.0f} @ {float(record['price']):,.0f} VND "
        f"(fee={float(record['fee']):,.0f}, total={float(record['total_amount']):,.0f})"
    )


@app.command(name="sync-core-basket")
def sync_core_basket(
    config: str = typer.Option(
        "config/core_basket.json",
        "--config",
        help="Path to core basket JSON configuration.",
    ),
    dry_run: bool = typer.Option(False, "--dry-run", help="Validate and preview without writing to Supabase."),
) -> None:
    """Sync core basket target weights from JSON config into public.core_basket_targets."""
    cfg_path = Path(config)
    if not cfg_path.exists():
        console.print(f"[red]Config file not found:[/red] {cfg_path}")
        raise typer.Exit(code=1)

    data = json.loads(cfg_path.read_text(encoding="utf-8"))
    basket_id = str(data["basket_id"]).strip()
    effective_from = str(data["effective_from"])[:10]
    holdings = list(data.get("holdings") or [])
    if not holdings:
        console.print("[red]Config contains no holdings.[/red]")
        raise typer.Exit(code=1)

    rows = [
        {
            "basket_id": basket_id,
            "symbol": str(h["symbol"]).strip().upper(),
            "target_weight": float(h["target_weight"]),
            "is_bank": bool(h.get("is_bank", False)),
            "effective_from": effective_from,
            "is_active": True,
        }
        for h in holdings
    ]
    total_w = sum(r["target_weight"] for r in rows)
    if abs(total_w - 1.0) > 1e-4:
        console.print(
            f"[red]Invalid core basket weights:[/red] sum={total_w:.6f} (expected 1.0)"
        )
        raise typer.Exit(code=1)

    repo = _build_repo(dry_run=dry_run)
    synced = repo.upsert_core_basket_targets(rows)

    table = Table(title=f"Core Basket Targets: {basket_id} (effective {effective_from})")
    table.add_column("Symbol")
    table.add_column("Target Weight", justify="right")
    table.add_column("Is Bank")
    for r in rows:
        table.add_row(
            r["symbol"],
            f"{r['target_weight'] * 100:.2f}%",
            "Yes" if r["is_bank"] else "No",
        )
    console.print(table)
    mode = "DRY-RUN" if dry_run else "SYNCED"
    console.print(f"[green]Core basket {mode}[/green]: {synced} rows (sum={total_w * 100:.2f}%)")


@app.command(name="attribution")
def attribution(
    from_date: str | None = typer.Option(None, "--from", help="Start date (YYYY-MM-DD)."),
    to_date: str | None = typer.Option(None, "--to", help="End date (YYYY-MM-DD)."),
    dry_run: bool = typer.Option(False, "--dry-run", help="Run without Supabase."),
) -> None:
    """Display multi-layer attribution across Total, CORE, SATELLITE, VNINDEX, and FUEVFVND."""
    s_date = _parse_cli_date(from_date)
    e_date = _parse_cli_date(to_date)
    repo = _build_repo(dry_run=dry_run)
    summary = NavCalculator(repo).get_layer_attribution(start_date=s_date, end_date=e_date)

    table = Table(title="Multi-Layer Performance Attribution")
    table.add_column("Metric")
    table.add_column("Value", justify="right")
    table.add_row("Observations", str(summary.observations))
    table.add_row("Total Fund TWR", f"{summary.total_twr * 100:+.2f}%")
    table.add_row("CORE TWR", f"{summary.core_twr * 100:+.2f}%")
    table.add_row("SATELLITE TWR", f"{summary.sat_twr * 100:+.2f}%")
    table.add_row("VNINDEX Return", f"{summary.vnindex_return * 100:+.2f}%")
    table.add_row("FUEVFVND (Shadow) Return", f"{summary.fuevfvnd_return * 100:+.2f}%")
    table.add_row("CORE vs VNINDEX", f"{summary.core_vs_vnindex * 100:+.2f}%")
    table.add_row("CORE vs FUEVFVND", f"{summary.core_vs_fuevfvnd * 100:+.2f}%")
    table.add_row("Satellite Value-Add (Total - CORE)", f"{summary.satellite_value_add_twr * 100:+.2f}%")
    table.add_row("CORE Contribution Sum", f"{summary.core_contribution_sum * 100:+.2f}%")
    table.add_row("SATELLITE Contribution Sum", f"{summary.sat_contribution_sum * 100:+.2f}%")
    console.print(table)


@app.command(name="sync-funds")
def sync_funds(
    fund_code: str | None = typer.Option(None, "--fund-code", help="Comma-separated equity fund codes to sync."),
    as_of_date: str | None = typer.Option(None, "--date", help="Target date (YYYY-MM-DD)."),
    from_month: str = typer.Option("2021-01", "--from-month", help="Start month (YYYY-MM) for historical top-10 holdings."),
    to_month: str | None = typer.Option(None, "--to-month", help="End month (YYYY-MM), defaults to current month."),
    current_only: bool = typer.Option(False, "--current-only", help="Only sync latest snapshot via legacy holding endpoint."),
    mock: bool = typer.Option(False, "--mock", help="Use offline mock provider."),
    dry_run: bool = typer.Option(False, "--dry-run", help="Run without writing to Supabase."),
) -> None:
    """Sync institutional equity funds and their monthly top-10 stock holdings history."""
    target_date = _parse_cli_date(as_of_date) or date.today()
    provider = _build_provider(mock=mock)
    repo = _build_repo(dry_run=dry_run)
    collector = InstitutionalFundCollector(provider=provider, repository=repo)
    codes = _parse_csv(fund_code) or None
    result = collector.sync_funds(
        fund_codes=codes,
        as_of_date=target_date,
        history=not current_only,
        from_month=from_month,
        to_month=to_month,
    )

    table = Table(title=f"Institutional Equity Funds Sync ({target_date.isoformat()})")
    table.add_column("Metric")
    table.add_column("Value", justify="right")
    table.add_row("Equity funds synced", str(result.funds_synced))
    table.add_row("Holdings synced", str(result.holdings_synced))
    table.add_row("Errors", str(len(result.errors)))
    console.print(table)
    if result.errors:
        for err in result.errors[:10]:
            console.print(f"[yellow]Warning:[/yellow] {err}")
    if result.auth_error:
        console.print(
            f"[red]Authentication Error:[/red] {result.auth_error}\n"
            "Vui lòng cập nhật VIETCAP_ACCESS_TOKEN mới trong .env hoặc GitHub Secrets."
        )
        raise typer.Exit(code=1)


@app.command(name="fund-holdings")
def fund_holdings(
    fund_code: str | None = typer.Option(None, "--fund-code", help="Filter by fund code (e.g. VESAF)."),
    symbol: str | None = typer.Option(None, "--symbol", help="Filter by stock ticker (e.g. FPT)."),
    limit: int = typer.Option(30, "--limit", help="Maximum rows to display."),
) -> None:
    """Display latest institutional equity fund holdings stored in Supabase."""
    repo = FundRepository()
    rows = repo.get_fund_holdings(fund_code=fund_code, symbol=symbol)
    if not rows:
        console.print("[yellow]No fund holdings found.[/yellow]")
        return

    table = Table(title="Institutional Fund Holdings")
    table.add_column("Fund")
    table.add_column("Symbol")
    table.add_column("Report Date")
    table.add_column("Weight %", justify="right")
    table.add_column("Shares", justify="right")
    table.add_column("Market Value", justify="right")

    for row in rows[:limit]:
        weight = row.get("weight_pct")
        shares = row.get("shares_held")
        mv = row.get("market_value")
        table.add_row(
            str(row.get("fund_code", "")),
            str(row.get("symbol", "")),
            str(row.get("report_date", "")),
            f"{float(weight):.2f}%" if weight is not None else "-",
            f"{float(shares):,.0f}" if shares is not None else "-",
            f"{float(mv):,.0f}" if mv is not None else "-",
        )
    console.print(table)


@app.command(name="profile-stocks")
def profile_stocks(
    as_of: str | None = typer.Option(None, "--as-of", help="Target date (YYYY-MM-DD)."),
    peer_group: str | None = typer.Option(
        None,
        "--peer-group",
        help="Optional peer group filter (e.g. BANKING, SECURITIES, REAL_ESTATE_RESIDENTIAL, REAL_ESTATE_INDUSTRIAL).",
    ),
    dry_run: bool = typer.Option(
        False,
        "--dry-run/--no-dry-run",
        help="Use MockMarketDataProvider and in-memory repository without Supabase.",
    ),
    save_db: bool = typer.Option(
        False,
        "--save-db/--no-save-db",
        help="Persist computed profiles to Supabase (ignored when --dry-run is set).",
    ),
) -> None:
    """Compute Pure P&V behavioral stock profiles and factor metrics."""
    target_date = _parse_cli_date(as_of) or date.today()
    profiler = StockProfiler()

    pg_filter: str | None = None
    if peer_group is not None:
        pg_filter = peer_group.strip().upper()
        if pg_filter not in profiler.peer_groups:
            valid = ", ".join(sorted(profiler.peer_groups.keys()))
            console.print(
                f"[red]Invalid peer group:[/red] {pg_filter} (expected one of: {valid})"
            )
            raise typer.Exit(code=1)

    if pg_filter is not None:
        target_symbols = list(profiler.peer_groups[pg_filter])
    else:
        target_symbols = list(
            dict.fromkeys(
                sym for members in profiler.peer_groups.values() for sym in members
            )
        )

    repo = _build_repo(dry_run=dry_run)
    lookback_start = target_date - timedelta(days=450)
    universe_prices: dict[str, list[Any]] = {}

    if dry_run:
        provider = MockMarketDataProvider()
        index_prices: list[Any] = provider.get_daily_prices(
            "VNINDEX",
            start_date=lookback_start,
            end_date=target_date,
        )
        for sym in target_symbols:
            rows = provider.get_daily_prices(
                sym,
                start_date=lookback_start,
                end_date=target_date,
            )
            if rows:
                universe_prices[sym] = rows
    else:
        index_prices = repo.get_prices(
            "VNINDEX",
            start_date=lookback_start,
            end_date=target_date,
        )
        for sym in target_symbols:
            rows = repo.get_prices(
                sym,
                start_date=lookback_start,
                end_date=target_date,
            )
            if rows:
                universe_prices[sym] = rows

    results = profiler.profile_universe(
        universe_prices=universe_prices,
        index_prices=index_prices,
        as_of_date=target_date,
    )
    if pg_filter is not None:
        results = [r for r in results if r.peer_group == pg_filter]

    if not results:
        console.print("[yellow]No stock profiles computed (insufficient price history).[/yellow]")
        return

    def _fmt(val: float | None, fmt: str) -> str:
        return format(val, fmt) if val is not None else "-"

    table = Table(
        title=f"Stock Behavioral Profiles ({target_date.isoformat()}"
        + (f", {pg_filter}" if pg_filter else "")
        + ")"
    )
    table.add_column("Symbol")
    table.add_column("Peer Group")
    table.add_column("Cluster")
    table.add_column("Vol Tag")
    table.add_column("Shift Alert")
    table.add_column("ADTV Recent (B)", justify="right")
    table.add_column("Amihud Recent", justify="right")
    table.add_column("RS Sector", justify="right")
    table.add_column("Liq Share", justify="right")
    table.add_column("Beta Idx", justify="right")
    table.add_column("Beta Sec Ortho", justify="right")

    for r in results:
        adtv_b = (r.adtv_recent / 1e9) if r.adtv_recent is not None else None
        shift_label = "[red]YES[/red]" if r.regime_shift_alert else "no"
        table.add_row(
            r.symbol,
            r.peer_group or "-",
            r.behavioral_cluster or "-",
            r.volatility_tag or "-",
            shift_label,
            _fmt(adtv_b, ",.2f"),
            _fmt(r.amihud_recent, ".2e"),
            _fmt(r.rs_sector, "+.2%"),
            _fmt(r.liquidity_share, ".2%"),
            _fmt(r.beta_idx, ".2f"),
            _fmt(r.beta_sec_ortho, ".2f"),
        )
    console.print(table)

    if save_db and not dry_run:
        saved = repo.upsert_stock_profiles([r.to_db_dict() for r in results])
        console.print(f"[green]Saved {saved} stock profiles to Supabase.[/green]")
    elif dry_run:
        console.print(
            f"[cyan]Dry-run complete:[/cyan] {len(results)} profiles computed (not written to Supabase)."
        )
    else:
        console.print(
            f"[cyan]Computed {len(results)} profiles[/cyan] (use --save-db to persist to Supabase)."
        )


if __name__ == "__main__":
    app()
