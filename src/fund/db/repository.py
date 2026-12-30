"""Repository layer for reading and writing fund data in Supabase."""

from datetime import date, datetime, timezone
from typing import Any

from supabase import Client

from fund.db.client import get_supabase_client

_DEFAULT_CHUNK_SIZE = 500
_PAGE_SIZE = 1000


def _to_iso_date(value: date | datetime | str | None) -> str | None:
    """Normalize a date/datetime/str value to an ISO YYYY-MM-DD string."""
    if value is None:
        return None
    if isinstance(value, datetime):
        return value.date().isoformat()
    if isinstance(value, date):
        return value.isoformat()
    return str(value)


def _normalize_row_dates(row: dict[str, Any], date_keys: tuple[str, ...]) -> dict[str, Any]:
    """Return a shallow copy of row with specified date fields serialized to ISO."""
    normalized = dict(row)
    for key in date_keys:
        if key in normalized and normalized[key] is not None:
            normalized[key] = _to_iso_date(normalized[key])
    return normalized


class FundRepository:
    """Data access repository backed by Supabase tables."""

    def __init__(self, client: Client | None = None, chunk_size: int = _DEFAULT_CHUNK_SIZE) -> None:
        self._client = client
        self._chunk_size = chunk_size

    @property
    def client(self) -> Client:
        """Lazily initialize and return the Supabase client."""
        if self._client is None:
            self._client = get_supabase_client()
        return self._client

    def _fetch_all_pages(self, query: Any) -> list[dict[str, Any]]:
        """Fetch all rows from a PostgREST query by paginating past the 1,000-row cap."""
        rows: list[dict[str, Any]] = []
        offset = 0
        while True:
            resp = query.range(offset, offset + _PAGE_SIZE - 1).execute()
            batch = list(resp.data or [])
            rows.extend(batch)
            if len(batch) < _PAGE_SIZE:
                break
            offset += _PAGE_SIZE
        return rows

    def _upsert_batches(
        self,
        table: str,
        rows: list[dict[str, Any]],
        on_conflict: str,
        date_keys: tuple[str, ...] = (),
    ) -> int:
        """Upsert rows in chunks and return the total number of rows processed."""
        if not rows:
            return 0
        total = 0
        for idx in range(0, len(rows), self._chunk_size):
            batch = [
                _normalize_row_dates(row, date_keys) if date_keys else dict(row)
                for row in rows[idx : idx + self._chunk_size]
            ]
            self.client.table(table).upsert(batch, on_conflict=on_conflict).execute()
            total += len(batch)
        return total

    def upsert_tickers(self, tickers: list[dict[str, Any]]) -> int:
        """Upsert market_tickers records keyed by symbol."""
        return self._upsert_batches("market_tickers", tickers, on_conflict="symbol")

    def upsert_prices(self, prices: list[dict[str, Any]]) -> int:
        """Upsert market_prices_daily records keyed by (symbol, trade_date)."""
        return self._upsert_batches(
            "market_prices_daily",
            prices,
            on_conflict="symbol,trade_date",
            date_keys=("trade_date",),
        )

    def upsert_fundamentals(self, records: list[dict[str, Any]]) -> int:
        """Upsert financial_fundamentals records keyed by (symbol, period_type, year, quarter)."""
        return self._upsert_batches(
            "financial_fundamentals",
            records,
            on_conflict="symbol,period_type,year,quarter",
            date_keys=("report_date",),
        )

    def upsert_financial_metrics(self, metrics: list[dict[str, Any]]) -> int:
        """Upsert financial_metrics dictionary records keyed by (section, field_code)."""
        return self._upsert_batches(
            "financial_metrics",
            metrics,
            on_conflict="section,field_code",
        )

    def insert_signal(self, signal: dict[str, Any]) -> dict[str, Any]:
        """Upsert an agent_signals record keyed by (symbol, signal_date)."""
        payload = _normalize_row_dates(signal, ("signal_date",))
        resp = (
            self.client.table("agent_signals")
            .upsert(payload, on_conflict="symbol,signal_date")
            .execute()
        )
        return resp.data[0] if resp.data else payload

    def get_tickers(
        self,
        only_vn30: bool = False,
        only_vn100: bool = False,
        only_watchlist: bool = False,
    ) -> list[dict[str, Any]]:
        """Fetch tickers from market_tickers with optional universe filters."""
        query = self.client.table("market_tickers").select("*")
        if only_vn30:
            query = query.eq("is_vn30", True)
        if only_vn100:
            query = query.eq("is_vn100", True)
        if only_watchlist:
            query = query.eq("is_watchlist", True)
        resp = query.order("symbol").execute()
        return list(resp.data or [])

    def get_prices(
        self,
        symbol: str,
        start_date: date | str | None = None,
        end_date: date | str | None = None,
    ) -> list[dict[str, Any]]:
        """Fetch daily OHLCV prices for a symbol ordered by trade_date ascending."""
        query = (
            self.client.table("market_prices_daily")
            .select("*")
            .eq("symbol", symbol)
        )
        start_iso = _to_iso_date(start_date)
        end_iso = _to_iso_date(end_date)
        if start_iso is not None:
            query = query.gte("trade_date", start_iso)
        if end_iso is not None:
            query = query.lte("trade_date", end_iso)
        return self._fetch_all_pages(query.order("trade_date"))

    def get_fundamentals(
        self,
        symbol: str,
        start_year: int = 2021,
    ) -> list[dict[str, Any]]:
        """Fetch financial_fundamentals for a symbol from start_year onward."""
        resp = (
            self.client.table("financial_fundamentals")
            .select("*")
            .eq("symbol", symbol)
            .gte("year", start_year)
            .order("year")
            .order("quarter")
            .execute()
        )
        return list(resp.data or [])

    def get_trades(
        self,
        symbol: str | None = None,
        start_date: date | str | None = None,
        end_date: date | str | None = None,
        sleeve: str | None = None,
    ) -> list[dict[str, Any]]:
        """Fetch trade_ledger entries ordered by trade_date and id ascending."""
        query = self.client.table("trade_ledger").select("*")
        if symbol is not None:
            query = query.eq("symbol", symbol)
        if sleeve is not None:
            query = query.eq("sleeve", sleeve.strip().upper())
        start_iso = _to_iso_date(start_date)
        end_iso = _to_iso_date(end_date)
        if start_iso is not None:
            query = query.gte("trade_date", start_iso)
        if end_iso is not None:
            query = query.lte("trade_date", end_iso)
        resp = query.order("trade_date").order("id").execute()
        return list(resp.data or [])

    def insert_trade(self, trade: dict[str, Any]) -> dict[str, Any]:
        """Insert a trade_ledger record."""
        payload = _normalize_row_dates(trade, ("trade_date",))
        resp = self.client.table("trade_ledger").insert(payload).execute()
        return resp.data[0] if resp.data else payload

    def get_cash_transactions(
        self,
        start_date: date | str | None = None,
        end_date: date | str | None = None,
        sleeve: str | None = None,
    ) -> list[dict[str, Any]]:
        """Fetch cash_transactions ordered by tx_date and id ascending."""
        query = self.client.table("cash_transactions").select("*")
        if sleeve is not None:
            query = query.eq("sleeve", sleeve.strip().upper())
        start_iso = _to_iso_date(start_date)
        end_iso = _to_iso_date(end_date)
        if start_iso is not None:
            query = query.gte("tx_date", start_iso)
        if end_iso is not None:
            query = query.lte("tx_date", end_iso)
        resp = query.order("tx_date").order("id").execute()
        return list(resp.data or [])

    def insert_cash_transaction(self, tx: dict[str, Any]) -> dict[str, Any]:
        """Insert a cash_transactions record."""
        payload = _normalize_row_dates(tx, ("tx_date",))
        resp = self.client.table("cash_transactions").insert(payload).execute()
        return resp.data[0] if resp.data else payload

    def upsert_daily_nav(self, nav: dict[str, Any]) -> dict[str, Any]:
        """Upsert a portfolio_daily_nav record keyed by nav_date."""
        payload = _normalize_row_dates(nav, ("nav_date",))
        resp = (
            self.client.table("portfolio_daily_nav")
            .upsert(payload, on_conflict="nav_date")
            .execute()
        )
        return resp.data[0] if resp.data else payload

    def get_daily_nav(
        self,
        start_date: date | str | None = None,
        end_date: date | str | None = None,
    ) -> list[dict[str, Any]]:
        """Fetch portfolio_daily_nav rows ordered by nav_date ascending."""
        query = self.client.table("portfolio_daily_nav").select("*")
        start_iso = _to_iso_date(start_date)
        end_iso = _to_iso_date(end_date)
        if start_iso is not None:
            query = query.gte("nav_date", start_iso)
        if end_iso is not None:
            query = query.lte("nav_date", end_iso)
        resp = query.order("nav_date").execute()
        return list(resp.data or [])

    def upsert_core_basket_targets(self, targets: list[dict[str, Any]]) -> int:
        """Upsert core_basket_targets records keyed by (basket_id, symbol, effective_from)."""
        return self._upsert_batches(
            "core_basket_targets",
            targets,
            on_conflict="basket_id,symbol,effective_from",
            date_keys=("effective_from",),
        )

    def get_core_basket_targets(
        self,
        basket_id: str | None = None,
        only_active: bool = True,
    ) -> list[dict[str, Any]]:
        """Fetch core_basket_targets ordered by basket_id and symbol."""
        query = self.client.table("core_basket_targets").select("*")
        if basket_id is not None:
            query = query.eq("basket_id", basket_id.strip())
        if only_active:
            query = query.eq("is_active", True)
        resp = query.order("basket_id").order("symbol").execute()
        return list(resp.data or [])

    def upsert_sleeve_daily_nav(self, nav: dict[str, Any]) -> dict[str, Any]:
        """Upsert a portfolio_sleeve_daily_nav record keyed by (nav_date, sleeve)."""
        payload = _normalize_row_dates(nav, ("nav_date",))
        resp = (
            self.client.table("portfolio_sleeve_daily_nav")
            .upsert(payload, on_conflict="nav_date,sleeve")
            .execute()
        )
        return resp.data[0] if resp.data else payload

    def get_sleeve_daily_nav(
        self,
        sleeve: str | None = None,
        start_date: date | str | None = None,
        end_date: date | str | None = None,
    ) -> list[dict[str, Any]]:
        """Fetch portfolio_sleeve_daily_nav rows ordered by nav_date and sleeve ascending."""
        query = self.client.table("portfolio_sleeve_daily_nav").select("*")
        if sleeve is not None:
            query = query.eq("sleeve", sleeve.strip().upper())
        start_iso = _to_iso_date(start_date)
        end_iso = _to_iso_date(end_date)
        if start_iso is not None:
            query = query.gte("nav_date", start_iso)
        if end_iso is not None:
            query = query.lte("nav_date", end_iso)
        resp = query.order("nav_date").order("sleeve").execute()
        return list(resp.data or [])

    def get_latest_signals(
        self,
        signal_date: date | str | None = None,
    ) -> list[dict[str, Any]]:
        """Fetch agent_signals for a given date, or the most recent date if omitted."""
        target_date = _to_iso_date(signal_date)
        if target_date is None:
            latest = (
                self.client.table("agent_signals")
                .select("signal_date")
                .order("signal_date", desc=True)
                .limit(1)
                .execute()
            )
            if not latest.data:
                return []
            target_date = latest.data[0]["signal_date"]
        resp = (
            self.client.table("agent_signals")
            .select("*")
            .eq("signal_date", target_date)
            .order("score", desc=True)
            .execute()
        )
        return list(resp.data or [])

    def upsert_watchlist(self, items: list[dict[str, Any]]) -> int:
        """Upsert watchlist records keyed by symbol."""
        return self._upsert_batches(
            "watchlist",
            items,
            on_conflict="symbol",
            date_keys=("last_quarterly_review",),
        )

    def get_watchlist(
        self,
        group_type: str | None = None,
        only_active: bool = True,
    ) -> list[dict[str, Any]]:
        """Fetch watchlist entries ordered by symbol."""
        query = self.client.table("watchlist").select("*")
        if only_active:
            query = query.eq("is_active", True)
        if group_type is not None:
            query = query.eq("group_type", group_type)
        resp = query.order("symbol").execute()
        return list(resp.data or [])

    def upsert_market_regime(self, regime: dict[str, Any]) -> dict[str, Any]:
        """Upsert a market_regime_weekly record keyed by week_id."""
        payload = _normalize_row_dates(regime, ("as_of_date",))
        resp = (
            self.client.table("market_regime_weekly")
            .upsert(payload, on_conflict="week_id")
            .execute()
        )
        return resp.data[0] if resp.data else payload

    def get_market_regime(
        self,
        week_id: str | None = None,
        limit: int = 12,
    ) -> list[dict[str, Any]]:
        """Fetch market_regime_weekly records ordered by as_of_date descending."""
        query = self.client.table("market_regime_weekly").select("*")
        if week_id is not None:
            query = query.eq("week_id", week_id)
        else:
            query = query.limit(limit)
        resp = query.order("as_of_date", desc=True).execute()
        return list(resp.data or [])

    def get_latest_market_regime(self) -> dict[str, Any] | None:
        """Fetch the most recent market_regime_weekly record, or None if empty."""
        rows = self.get_market_regime(limit=1)
        return rows[0] if rows else None

    def upsert_volume_profiles(self, profiles: list[dict[str, Any]]) -> int:
        """Upsert stock_volume_profile records keyed by (symbol, as_of_date, lookback_days)."""
        return self._upsert_batches(
            "stock_volume_profile",
            profiles,
            on_conflict="symbol,as_of_date,lookback_days",
            date_keys=("as_of_date",),
        )

    def upsert_volume_profile(self, profile: dict[str, Any]) -> dict[str, Any]:
        """Upsert a single stock_volume_profile record keyed by (symbol, as_of_date, lookback_days)."""
        payload = _normalize_row_dates(profile, ("as_of_date",))
        resp = (
            self.client.table("stock_volume_profile")
            .upsert(payload, on_conflict="symbol,as_of_date,lookback_days")
            .execute()
        )
        return resp.data[0] if resp.data else payload

    def get_volume_profile(
        self,
        symbol: str,
        as_of_date: date | str | None = None,
        lookback_days: int | None = None,
    ) -> list[dict[str, Any]]:
        """Fetch stock_volume_profile records for a symbol ordered by as_of_date descending."""
        query = (
            self.client.table("stock_volume_profile")
            .select("*")
            .eq("symbol", symbol)
        )
        as_of_iso = _to_iso_date(as_of_date)
        if as_of_iso is not None:
            query = query.eq("as_of_date", as_of_iso)
        if lookback_days is not None:
            query = query.eq("lookback_days", lookback_days)
        resp = query.order("as_of_date", desc=True).execute()
        return list(resp.data or [])

    def upsert_institutional_funds(self, funds: list[dict[str, Any]]) -> int:
        """Upsert institutional_funds records keyed by fund_code."""
        return self._upsert_batches(
            "institutional_funds",
            funds,
            on_conflict="fund_code",
            date_keys=("as_of_date",),
        )

    def upsert_fund_holdings(self, holdings: list[dict[str, Any]]) -> int:
        """Upsert fund_holdings records keyed by (fund_code, symbol, report_date)."""
        return self._upsert_batches(
            "fund_holdings",
            holdings,
            on_conflict="fund_code,symbol,report_date",
            date_keys=("report_date",),
        )

    def get_institutional_funds(self) -> list[dict[str, Any]]:
        """Fetch institutional_funds records ordered by fund_code."""
        query = self.client.table("institutional_funds").select("*").order("fund_code")
        return self._fetch_all_pages(query)

    def get_fund_holdings(
        self,
        fund_code: str | None = None,
        symbol: str | None = None,
    ) -> list[dict[str, Any]]:
        """Fetch fund_holdings records optionally filtered by fund_code or symbol."""
        query = self.client.table("fund_holdings").select("*")
        if fund_code:
            query = query.eq("fund_code", fund_code.strip().upper())
        if symbol:
            query = query.eq("symbol", symbol.strip().upper())
        query = query.order("report_date", desc=True).order("weight_pct", desc=True)
        return self._fetch_all_pages(query)

    def upsert_corporate_events(self, events: list[dict[str, Any]]) -> int:
        """Upsert corporate_events records keyed by (symbol, event_code, ex_date)."""
        return self._upsert_batches(
            "corporate_events",
            events,
            on_conflict="symbol,event_code,ex_date",
            date_keys=("ex_date", "record_date", "execution_date"),
        )

    def get_corporate_events(
        self,
        symbol: str | None = None,
        start_date: date | str | None = None,
        end_date: date | str | None = None,
        status: str | None = None,
    ) -> list[dict[str, Any]]:
        """Fetch corporate_events ordered by ex_date and id ascending."""
        query = self.client.table("corporate_events").select("*")
        if symbol is not None:
            query = query.eq("symbol", symbol.strip().upper())
        start_iso = _to_iso_date(start_date)
        end_iso = _to_iso_date(end_date)
        if start_iso is not None:
            query = query.gte("ex_date", start_iso)
        if end_iso is not None:
            query = query.lte("ex_date", end_iso)
        if status is not None:
            query = query.eq("status", status)
        resp = query.order("ex_date").order("id").execute()
        return list(resp.data or [])

    def update_corporate_event_status(
        self,
        event_id: int,
        status: str,
    ) -> dict[str, Any]:
        """Update status (and applied_at when APPLIED) for a corporate_events row."""
        payload: dict[str, Any] = {"status": status}
        if status == "APPLIED":
            payload["applied_at"] = datetime.now(timezone.utc).isoformat()
        resp = (
            self.client.table("corporate_events")
            .update(payload)
            .eq("id", event_id)
            .execute()
        )
        return resp.data[0] if resp.data else {"id": event_id, **payload}

    def upsert_stock_profiles(self, rows: list[dict[str, Any]]) -> int:
        """Upsert stock_profiles_daily records keyed by (symbol, profile_date)."""
        return self._upsert_batches(
            "stock_profiles_daily",
            rows,
            on_conflict="symbol,profile_date",
            date_keys=("profile_date",),
        )

    def get_latest_stock_profiles(
        self,
        profile_date: date | str | None = None,
        peer_group: str | None = None,
    ) -> list[dict[str, Any]]:
        """Fetch stock_profiles_daily for a given date, or the most recent date if omitted."""
        target_date = _to_iso_date(profile_date)
        if target_date is None:
            latest = (
                self.client.table("stock_profiles_daily")
                .select("profile_date")
                .order("profile_date", desc=True)
                .limit(1)
                .execute()
            )
            if not latest.data:
                return []
            target_date = latest.data[0]["profile_date"]
        query = (
            self.client.table("stock_profiles_daily")
            .select("*")
            .eq("profile_date", target_date)
        )
        if peer_group is not None:
            query = query.eq("peer_group", peer_group.strip().upper())
        return self._fetch_all_pages(query.order("symbol"))
