"""Market data collector agent for VNINDEX, VN30, VN100, and watchlist tickers."""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from datetime import date, timedelta
from typing import Iterable

from fund.config import Settings, get_settings
from fund.db.repository import FundRepository
from fund.providers.base import MarketDataProvider, TickerInfo

logger = logging.getLogger(__name__)

DEFAULT_INDICES: tuple[str, ...] = ("VNINDEX", "VN30", "VN100")
DEFAULT_WATCHLIST: tuple[str, ...] = ("FUEVFVND",)


@dataclass(slots=True)
class CollectionResult:
    """Summary of a market data collection run."""

    tickers_synced: int = 0
    prices_synced: int = 0
    fundamentals_synced: int = 0
    errors: list[str] = field(default_factory=list)


class DataCollector:
    """Synchronizes ticker universe, daily OHLCV prices, and fundamentals."""

    def __init__(
        self,
        provider: MarketDataProvider,
        repository: FundRepository,
        settings: Settings | None = None,
    ) -> None:
        self.provider = provider
        self.repository = repository
        self.settings = settings or get_settings()

    def sync_universe(
        self,
        indices: Iterable[str] = DEFAULT_INDICES,
        watchlist_symbols: Iterable[str] = (),
    ) -> list[TickerInfo]:
        """Fetch index members and upsert merged ticker metadata."""
        merged: dict[str, TickerInfo] = {}

        for index_name in indices:
            idx_upper = index_name.upper()
            try:
                members = self.provider.get_index_members(idx_upper)
            except Exception as exc:
                logger.warning("Failed to fetch members for %s: %s", idx_upper, exc)
                continue

            for member in members:
                sym = member.symbol.upper()
                existing = merged.get(sym)
                is_vn30 = member.is_vn30 or idx_upper == "VN30"
                is_vn100 = member.is_vn100 or idx_upper in ("VN30", "VN100")
                is_benchmark = member.is_benchmark or sym == "VNINDEX"

                if existing is None:
                    merged[sym] = TickerInfo(
                        symbol=sym,
                        name=member.name,
                        exchange=member.exchange,
                        sector=member.sector,
                        industry=member.industry,
                        is_vn30=is_vn30,
                        is_vn100=is_vn100,
                        is_watchlist=member.is_watchlist,
                        is_benchmark=is_benchmark,
                    )
                else:
                    merged[sym] = TickerInfo(
                        symbol=sym,
                        name=existing.name or member.name,
                        exchange=existing.exchange or member.exchange,
                        sector=existing.sector or member.sector,
                        industry=existing.industry or member.industry,
                        is_vn30=existing.is_vn30 or is_vn30,
                        is_vn100=existing.is_vn100 or is_vn100,
                        is_watchlist=existing.is_watchlist or member.is_watchlist,
                        is_benchmark=existing.is_benchmark or is_benchmark,
                    )

        # Ensure VN30 benchmark index itself is tracked alongside VNINDEX
        if "VN30" in {i.upper() for i in indices} and "VN30" not in merged:
            merged["VN30"] = TickerInfo(
                symbol="VN30",
                name="VN30 Index Benchmark",
                exchange="HOSE",
                sector="Index",
                industry="Market Index",
                is_vn30=True,
                is_benchmark=True,
            )

        # Preserve existing watchlist tickers and metadata (sector, industry, name, exchange) from DB
        existing_by_sym: dict[str, dict] = {}
        existing_watchlist: list[str] = []
        try:
            for r in self.repository.get_tickers():
                sym = str(r.get("symbol") or "").strip().upper()
                if not sym:
                    continue
                existing_by_sym[sym] = r
                if r.get("is_watchlist"):
                    existing_watchlist.append(sym)
        except Exception as exc:
            logger.debug("Could not load existing tickers: %s", exc)

        for raw_sym in (*DEFAULT_WATCHLIST, *existing_watchlist, *watchlist_symbols):
            sym = raw_sym.strip().upper()
            if not sym:
                continue
            if sym in merged:
                merged[sym] = merged[sym].model_copy(update={"is_watchlist": True})
            elif sym == "FUEVFVND":
                merged[sym] = TickerInfo(
                    symbol=sym,
                    name="Quỹ ETF DCVFMVN DIAMOND",
                    exchange="HOSE",
                    sector="ETF",
                    industry="ETF",
                    is_watchlist=True,
                )
            else:
                merged[sym] = TickerInfo(symbol=sym, is_watchlist=True)

        # Preserve existing non-null metadata so upsert never overwrites them with NULL
        for sym, ticker in list(merged.items()):
            existing = existing_by_sym.get(sym)
            if not existing:
                continue
            updates = {}
            for field in ("name", "exchange", "sector", "industry"):
                if getattr(ticker, field) is None and existing.get(field):
                    updates[field] = existing[field]
            if updates:
                merged[sym] = ticker.model_copy(update=updates)

        tickers = sorted(merged.values(), key=lambda t: t.symbol)
        if tickers:
            self.repository.upsert_tickers([t.model_dump() for t in tickers])
        return tickers

    def _resolve_symbols(
        self,
        tickers: list[TickerInfo],
        symbols: Iterable[str] | None,
    ) -> list[TickerInfo]:
        if symbols is None:
            return tickers
        wanted = {s.strip().upper() for s in symbols if s.strip()}
        by_sym = {t.symbol: t for t in tickers}
        resolved: list[TickerInfo] = []
        for sym in sorted(wanted):
            resolved.append(by_sym.get(sym, TickerInfo(symbol=sym, is_watchlist=True)))
        return resolved

    def backfill(
        self,
        start_date: date | None = None,
        end_date: date | None = None,
        indices: Iterable[str] = DEFAULT_INDICES,
        watchlist_symbols: Iterable[str] = (),
        symbols: Iterable[str] | None = None,
        include_fundamentals: bool = True,
    ) -> CollectionResult:
        """Backfill tickers, daily OHLCV prices, and fundamentals from start_date."""
        effective_start = start_date or self.settings.backfill_start_date
        effective_end = end_date or date.today()

        tickers = self.sync_universe(indices=indices, watchlist_symbols=watchlist_symbols)
        targets = self._resolve_symbols(tickers, symbols)

        result = CollectionResult(tickers_synced=len(tickers))

        for ticker in targets:
            try:
                prices = self.provider.get_daily_prices(
                    ticker.symbol,
                    start_date=effective_start,
                    end_date=effective_end,
                )
                if prices:
                    result.prices_synced += self.repository.upsert_prices(
                        [p.model_dump() for p in prices]
                    )
            except Exception as exc:
                msg = f"prices({ticker.symbol}): {exc}"
                logger.warning("Backfill failed for %s", msg)
                result.errors.append(msg)

            if include_fundamentals and not ticker.is_benchmark:
                if ticker.sector is None and hasattr(self.provider, "get_company_profile"):
                    try:
                        prof = self.provider.get_company_profile(ticker.symbol)
                        if prof and (prof.get("sector") or prof.get("sectorVn")):
                            enriched = ticker.model_copy(
                                update={
                                    "sector": prof.get("sector") or prof.get("sectorVn"),
                                    "industry": prof.get("comGroupCode") or prof.get("sectorVn"),
                                    "name": ticker.name or prof.get("enOrganName") or prof.get("viOrganName"),
                                }
                            )
                            self.repository.upsert_tickers([enriched.model_dump()])
                    except Exception as exc:
                        logger.debug("Profile enrichment failed for %s: %s", ticker.symbol, exc)

                try:
                    fundamentals = self.provider.get_fundamentals(
                        ticker.symbol,
                        start_year=max(2021, effective_start.year),
                    )
                    if fundamentals:
                        result.fundamentals_synced += self.repository.upsert_fundamentals(
                            [f.model_dump() for f in fundamentals]
                        )
                except Exception as exc:
                    msg = f"fundamentals({ticker.symbol}): {exc}"
                    logger.warning("Backfill failed for %s", msg)
                    result.errors.append(msg)

                if hasattr(self.provider, "get_financial_metrics") and ticker.sector != "ETF":
                    try:
                        metrics = self.provider.get_financial_metrics(ticker.symbol)
                        if metrics:
                            self.repository.upsert_financial_metrics(
                                [m.model_dump() for m in metrics]
                            )
                    except Exception as exc:
                        logger.debug("Metrics sync failed for %s: %s", ticker.symbol, exc)

        return result

    def sync_daily(
        self,
        as_of_date: date | None = None,
        lookback_days: int = 7,
        indices: Iterable[str] = DEFAULT_INDICES,
        watchlist_symbols: Iterable[str] = (),
        symbols: Iterable[str] | None = None,
        include_fundamentals: bool = True,
    ) -> CollectionResult:
        """Run incremental daily sync for prices and recent fundamentals."""
        effective_end = as_of_date or date.today()
        fallback_start = max(
            self.settings.backfill_start_date,
            effective_end - timedelta(days=lookback_days),
        )

        tickers = self.sync_universe(indices=indices, watchlist_symbols=watchlist_symbols)
        targets = self._resolve_symbols(tickers, symbols)

        result = CollectionResult(tickers_synced=len(tickers))

        for ticker in targets:
            start_for_symbol = fallback_start
            try:
                existing_prices = self.repository.get_prices(ticker.symbol)
                if existing_prices:
                    latest_str = str(existing_prices[-1]["trade_date"])
                    latest_dt = date.fromisoformat(latest_str[:10])
                    window_start = latest_dt - timedelta(days=2)
                    start_for_symbol = max(
                        self.settings.backfill_start_date,
                        window_start,
                    )
                    if not ticker.is_benchmark and hasattr(self.repository, "get_corporate_events"):
                        try:
                            recent_events = self.repository.get_corporate_events(
                                symbol=ticker.symbol,
                                start_date=window_start,
                                end_date=effective_end,
                            )
                            if recent_events:
                                logger.info(
                                    "Corporate event detected for %s in [%s, %s]; backfilling prices from %s",
                                    ticker.symbol,
                                    window_start,
                                    effective_end,
                                    self.settings.backfill_start_date,
                                )
                                start_for_symbol = self.settings.backfill_start_date
                        except Exception as exc:
                            logger.debug(
                                "Could not check corporate events for %s: %s",
                                ticker.symbol,
                                exc,
                            )
            except Exception as exc:
                logger.debug("Could not read latest price date for %s: %s", ticker.symbol, exc)

            if start_for_symbol <= effective_end:
                try:
                    prices = self.provider.get_daily_prices(
                        ticker.symbol,
                        start_date=start_for_symbol,
                        end_date=effective_end,
                    )
                    if prices:
                        result.prices_synced += self.repository.upsert_prices(
                            [p.model_dump() for p in prices]
                        )
                except Exception as exc:
                    msg = f"prices({ticker.symbol}): {exc}"
                    logger.warning("Daily sync failed for %s", msg)
                    result.errors.append(msg)

            if include_fundamentals and not ticker.is_benchmark:
                try:
                    start_year = max(2021, effective_end.year - 1)
                    fundamentals = self.provider.get_fundamentals(
                        ticker.symbol,
                        start_year=start_year,
                    )
                    if fundamentals:
                        result.fundamentals_synced += self.repository.upsert_fundamentals(
                            [f.model_dump() for f in fundamentals]
                        )
                except Exception as exc:
                    msg = f"fundamentals({ticker.symbol}): {exc}"
                    logger.warning("Daily sync failed for %s", msg)
                    result.errors.append(msg)

        return result

    def sync_fundamentals(
        self,
        start_year: int | None = None,
        indices: Iterable[str] = DEFAULT_INDICES,
        watchlist_symbols: Iterable[str] = (),
        symbols: Iterable[str] | None = None,
    ) -> CollectionResult:
        """Sync quarterly/annual fundamentals data for non-benchmark tickers."""
        effective_year = start_year if start_year is not None else max(2021, date.today().year - 1)
        tickers = self.sync_universe(indices=indices, watchlist_symbols=watchlist_symbols)
        targets = self._resolve_symbols(tickers, symbols)

        result = CollectionResult(tickers_synced=len(tickers))

        for ticker in targets:
            if ticker.is_benchmark:
                continue
            try:
                fundamentals = self.provider.get_fundamentals(
                    ticker.symbol,
                    start_year=effective_year,
                )
                if fundamentals:
                    result.fundamentals_synced += self.repository.upsert_fundamentals(
                        [f.model_dump() for f in fundamentals]
                    )
            except Exception as exc:
                msg = f"fundamentals({ticker.symbol}): {exc}"
                logger.warning("Fundamentals sync failed for %s", msg)
                result.errors.append(msg)

        return result

    def sync_corporate_events(
        self,
        symbols: Iterable[str] | None = None,
        from_date: date | None = None,
        to_date: date | None = None,
    ) -> int:
        """Fetch corporate events for target symbols and upsert into repository."""
        if symbols is not None:
            target_symbols = sorted({s.strip().upper() for s in symbols if s.strip()})
        else:
            rows: list[dict] = []
            try:
                rows = self.repository.get_tickers()
            except Exception as exc:
                logger.debug("Could not load tickers from repository: %s", exc)
            if rows:
                target_symbols = sorted(
                    {
                        str(r["symbol"]).strip().upper()
                        for r in rows
                        if r.get("symbol") and not r.get("is_benchmark")
                    }
                )
            else:
                tickers = self.sync_universe()
                target_symbols = [t.symbol for t in tickers if not t.is_benchmark]

        total_synced = 0
        for sym in target_symbols:
            try:
                events = self.provider.get_corporate_events(
                    sym,
                    from_date=from_date,
                    to_date=to_date,
                )
                if events:
                    deduped: dict[tuple, dict] = {}
                    for e in events:
                        row = e.model_dump()
                        key = (row.get("symbol"), row.get("event_code"), str(row.get("ex_date")))
                        deduped[key] = row
                    total_synced += self.repository.upsert_corporate_events(
                        list(deduped.values())
                    )
            except Exception as exc:
                logger.warning("Corporate event sync failed for %s: %s", sym, exc)
        return total_synced
