"""Institutional equity fund & holdings collector agent."""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from datetime import date
from typing import Iterable

from fund.config import Settings, get_settings
from fund.db.repository import FundRepository
from fund.providers.base import FundHoldingRecord, InstitutionalFund, MarketDataProvider
from fund.providers.vietcap_provider import VietcapAuthError

logger = logging.getLogger(__name__)


@dataclass(slots=True)
class FundCollectionResult:
    """Summary of an institutional fund holdings collection run."""

    funds_synced: int = 0
    holdings_synced: int = 0
    auth_error: str | None = None
    errors: list[str] = field(default_factory=list)


class InstitutionalFundCollector:
    """Synchronizes equity mutual/ETF funds and their stock holdings into Supabase."""

    def __init__(
        self,
        provider: MarketDataProvider,
        repository: FundRepository,
        settings: Settings | None = None,
    ) -> None:
        self.provider = provider
        self.repository = repository
        self.settings = settings or get_settings()

    def sync_funds(
        self,
        *,
        fund_codes: Iterable[str] | None = None,
        as_of_date: date | None = None,
        include_nav: bool = True,
        history: bool = True,
        from_month: str = "2021-01",
        to_month: str | None = None,
    ) -> FundCollectionResult:
        """Fetch equity funds and their monthly top-10 stock holdings history (or latest snapshot)."""
        result = FundCollectionResult()
        target_date = as_of_date or date.today()

        try:
            funds = self.provider.get_institutional_funds(equity_only=True)
        except Exception as exc:
            msg = f"Failed to fetch institutional funds list: {exc}"
            logger.error(msg)
            result.errors.append(msg)
            return result

        if fund_codes is not None:
            wanted = {c.strip().upper() for c in fund_codes if c.strip()}
            funds = [f for f in funds if f.fund_code.upper() in wanted]

        if not funds:
            return result

        enriched_funds: list[InstitutionalFund] = []
        for fund in funds:
            if include_nav and fund.nav_per_unit is None and fund.organ_code and hasattr(self.provider, "get_fund_nav_latest"):
                try:
                    nav, nav_date = self.provider.get_fund_nav_latest(fund.organ_code)
                    fund = fund.model_copy(
                        update={
                            "nav_per_unit": nav if nav is not None else fund.nav_per_unit,
                            "as_of_date": nav_date or fund.as_of_date,
                        }
                    )
                except Exception as exc:
                    logger.debug("Could not fetch NAV for %s: %s", fund.fund_code, exc)
            enriched_funds.append(fund)

        try:
            dedup_funds = {f.fund_code: f for f in enriched_funds}
            enriched_funds = list(dedup_funds.values())
            result.funds_synced = self.repository.upsert_institutional_funds(
                [f.model_dump() for f in enriched_funds]
            )
        except Exception as exc:
            msg = f"Failed to upsert institutional funds: {exc}"
            logger.error(msg)
            result.errors.append(msg)
            return result

        all_holdings: list[FundHoldingRecord] = []
        for fund in enriched_funds:
            try:
                holdings: list[FundHoldingRecord] = []
                if history and hasattr(self.provider, "get_fund_holdings_history"):
                    holdings = self.provider.get_fund_holdings_history(
                        fund_code=fund.fund_code,
                        organ_code=fund.organ_code,
                        from_month=from_month,
                        to_month=to_month,
                    )
                if not holdings:
                    holdings = self.provider.get_fund_holdings(
                        fund_code=fund.fund_code,
                        organ_code=fund.organ_code,
                        as_of_date=fund.as_of_date or target_date,
                    )
                all_holdings.extend(holdings)
            except VietcapAuthError as exc:
                msg = str(exc)
                logger.error("Aborting fund holdings sync due to auth error: %s", msg)
                result.auth_error = msg
                result.errors.append(msg)
                break
            except Exception as exc:
                msg = f"Failed to fetch holdings for {fund.fund_code}: {exc}"
                logger.warning(msg)
                result.errors.append(msg)

        if all_holdings:
            try:
                dedup_holdings = {
                    (h.fund_code, h.symbol, h.report_date): h for h in all_holdings
                }
                result.holdings_synced = self.repository.upsert_fund_holdings(
                    [h.model_dump() for h in dedup_holdings.values()]
                )
            except Exception as exc:
                msg = f"Failed to upsert fund holdings: {exc}"
                logger.error(msg)
                result.errors.append(msg)

        return result
