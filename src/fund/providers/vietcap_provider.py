"""Live Vietcap market data provider using verified trading & IQ endpoints."""

from __future__ import annotations

import base64
import json
import logging
import re
import time
from datetime import date, datetime, time as dt_time, timezone
from typing import Any

import httpx

from fund.providers.base import (
    CorporateEvent,
    DailyPrice,
    FinancialMetric,
    FundHoldingRecord,
    FundamentalRecord,
    InstitutionalFund,
    MarketDataProvider,
    TickerInfo,
)

logger = logging.getLogger(__name__)


class VietcapAuthError(RuntimeError):
    """Raised when Vietcap IQ rejects or lacks a valid access token."""

TRADING_BASE_URL = "https://trading.vietcap.com.vn/api"
IQ_BASE_URL = "https://iq.vietcap.com.vn/api/iq-insight-service/v1"

DEFAULT_HEADERS: dict[str, str] = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json, text/plain, */*",
    "Origin": "https://trading.vietcap.com.vn",
    "Referer": "https://trading.vietcap.com.vn/",
}


def _to_float(val: Any) -> float | None:
    if val is None or val == "":
        return None
    try:
        return float(val)
    except (TypeError, ValueError):
        return None


def _to_int(val: Any, default: int = 0) -> int:
    if val is None or val == "":
        return default
    try:
        return int(float(val))
    except (TypeError, ValueError):
        return default


def _quarter_end_date(year: int, period_type: str, quarter: int) -> date:
    if period_type == "Y" or quarter == 0:
        return date(year, 12, 31)
    month = quarter * 3
    day = 30 if month in (6, 9) else 31
    return date(year, month, day)


class VietcapProvider(MarketDataProvider):
    """Market data provider backed by Vietcap public trading and IQ APIs.

    Verified endpoints:
    - GET  https://trading.vietcap.com.vn/api/price/symbols/getByGroup?group={VN30|VN100}
    - GET  https://trading.vietcap.com.vn/api/price/symbols/getAll
    - POST https://trading.vietcap.com.vn/api/chart/OHLCChart/gap-chart
    - GET  https://iq.vietcap.com.vn/api/iq-insight-service/v1/company/{symbol}
    - GET  https://iq.vietcap.com.vn/api/iq-insight-service/v1/company/{symbol}/financial-statement?section=INCOME_STATEMENT
    - GET  https://iq.vietcap.com.vn/api/iq-insight-service/v1/company/{symbol}/statistics-financial
    """

    def __init__(
        self,
        rate_limit_sec: float = 0.4,
        timeout_sec: float = 20.0,
        max_retries: int = 3,
        backoff_base: float = 0.5,
        client: httpx.Client | None = None,
        access_token: str | None = None,
        refresh_token: str | None = None,
        username: str | None = None,
        password: str | None = None,
    ) -> None:
        self.rate_limit_sec = max(0.0, rate_limit_sec)
        self.max_retries = max(1, max_retries)
        self.backoff_base = max(0.0, backoff_base)
        self._owns_client = client is None
        headers = dict(DEFAULT_HEADERS)
        cleaned_token = self._clean_bearer_token(access_token)
        if cleaned_token:
            headers["Authorization"] = f"Bearer {cleaned_token}"
        self._client = client or httpx.Client(
            headers=headers,
            timeout=timeout_sec,
            follow_redirects=True,
        )
        self._access_token = cleaned_token
        self._refresh_token = refresh_token or ""
        self._username = username or ""
        self._password = password or ""
        self._last_request_ts: float = 0.0
        self._all_symbols_cache: dict[str, dict[str, Any]] | None = None
        self._group_cache: dict[str, set[str]] = {}

    def close(self) -> None:
        """Close the underlying HTTP client if owned by this instance."""
        if self._owns_client:
            self._client.close()

    def __enter__(self) -> VietcapProvider:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()

    def _throttle(self) -> None:
        if self.rate_limit_sec <= 0:
            return
        elapsed = time.monotonic() - self._last_request_ts
        if elapsed < self.rate_limit_sec:
            time.sleep(self.rate_limit_sec - elapsed)

    def _request_json(
        self,
        method: str,
        url: str,
        *,
        params: dict[str, Any] | None = None,
        json_body: dict[str, Any] | None = None,
    ) -> Any:
        last_exc: Exception | None = None
        for attempt in range(self.max_retries):
            self._throttle()
            try:
                self._last_request_ts = time.monotonic()
                resp = self._client.request(
                    method,
                    url,
                    params=params,
                    json=json_body,
                )
                if resp.status_code in (429, 500, 502, 503, 504):
                    resp.raise_for_status()
                resp.raise_for_status()
                return resp.json()
            except (httpx.RequestError, httpx.HTTPStatusError) as exc:
                last_exc = exc
                status = getattr(getattr(exc, "response", None), "status_code", None)
                if status is not None and status < 500 and status != 429:
                    resp = getattr(exc, "response", None)
                    body_preview = ""
                    if resp is not None:
                        try:
                            body_preview = resp.text[:300].replace("\n", " ")
                        except Exception:
                            body_preview = ""
                    if body_preview:
                        logger.warning(
                            "Vietcap %d response (%s %s): %s",
                            status,
                            method,
                            url,
                            body_preview,
                        )
                    raise
                if attempt + 1 < self.max_retries:
                    delay = self.backoff_base * (2**attempt)
                    logger.warning(
                        "Vietcap request failed (%s %s, attempt %d/%d): %s; retrying in %.2fs",
                        method,
                        url,
                        attempt + 1,
                        self.max_retries,
                        exc,
                        delay,
                    )
                    if delay > 0:
                        time.sleep(delay)
        assert last_exc is not None
        raise last_exc

    def _get_group_symbols(self, group: str) -> set[str]:
        key = group.strip().upper()
        if key not in self._group_cache:
            data = self._request_json(
                "GET",
                f"{TRADING_BASE_URL}/price/symbols/getByGroup",
                params={"group": key},
            )
            self._group_cache[key] = {
                str(item["symbol"]).strip().upper()
                for item in (data or [])
                if item.get("symbol")
            }
        return self._group_cache[key]

    def _get_all_symbols_map(self) -> dict[str, dict[str, Any]]:
        if self._all_symbols_cache is None:
            data = self._request_json("GET", f"{TRADING_BASE_URL}/price/symbols/getAll")
            self._all_symbols_cache = {
                str(item["symbol"]).strip().upper(): item
                for item in (data or [])
                if item.get("symbol")
            }
        return self._all_symbols_cache

    def _build_ticker_info(
        self,
        symbol: str,
        meta: dict[str, Any] | None,
        vn30: set[str],
        vn100: set[str],
    ) -> TickerInfo:
        meta = meta or {}
        name = meta.get("enOrganName") or meta.get("organName") or meta.get("enOrganShortName")
        return TickerInfo(
            symbol=symbol,
            name=name,
            exchange=meta.get("board"),
            is_vn30=symbol in vn30,
            is_vn100=symbol in vn100,
            is_benchmark=False,
        )

    def get_index_members(self, index_name: str) -> list[TickerInfo]:
        key = index_name.strip().upper()
        if key not in {"VNINDEX", "VN30", "VN100"}:
            raise ValueError(f"Unsupported index_name: {index_name}")

        vn30 = self._get_group_symbols("VN30")
        vn100 = self._get_group_symbols("VN100")
        all_map = self._get_all_symbols_map()

        if key in {"VN30", "VN100"}:
            target = vn30 if key == "VN30" else vn100
            return [
                self._build_ticker_info(sym, all_map.get(sym), vn30, vn100)
                for sym in sorted(target)
            ]

        # VNINDEX: benchmark index record + all HOSE-listed stocks
        members: list[TickerInfo] = [
            TickerInfo(
                symbol="VNINDEX",
                name="VN-Index Benchmark",
                exchange="HOSE",
                sector="Index",
                industry="Market Index",
                is_benchmark=True,
            )
        ]
        for sym in sorted(all_map):
            meta = all_map[sym]
            if meta.get("board") == "HOSE" and meta.get("type") == "STOCK":
                members.append(self._build_ticker_info(sym, meta, vn30, vn100))
        return members

    def get_company_profile(self, symbol: str) -> dict[str, Any]:
        """Fetch company overview metadata (sector, industry, organName) from Vietcap IQ."""
        sym = symbol.strip().upper()
        payload = self._request_json("GET", f"{IQ_BASE_URL}/company/{sym}")
        return payload.get("data") or {}

    def _parse_iq_price_item(self, sym: str, item: dict[str, Any]) -> DailyPrice | None:
        raw_date = (item.get("tradingDate") or "")[:10]
        if not raw_date:
            return None
        try:
            trade_dt = date.fromisoformat(raw_date)
        except ValueError:
            return None

        close_px = _to_float(
            item.get("closePrice")
            if item.get("closePrice") is not None
            else item.get("closeIndex")
        )
        if close_px is None:
            return None

        adj_close = _to_float(item.get("closePriceAdjusted"))
        return DailyPrice(
            symbol=sym,
            trade_date=trade_dt,
            open=_to_float(
                item.get("openPrice") if item.get("openPrice") is not None else item.get("openIndex")
            ),
            high=_to_float(
                item.get("highestPrice") if item.get("highestPrice") is not None else item.get("highestIndex")
            ),
            low=_to_float(
                item.get("lowestPrice") if item.get("lowestPrice") is not None else item.get("lowestIndex")
            ),
            close=close_px,
            volume=_to_int(item.get("totalVolume"), 0),
            value=_to_float(item.get("totalValue")),
            adj_close=adj_close if adj_close is not None else close_px,
            market_cap=_to_float(item.get("marketCap")),
            total_shares=_to_float(item.get("totalShares")),
            ceiling_price=_to_float(item.get("ceilingPrice")),
            floor_price=_to_float(item.get("floorPrice")),
            reference_price=_to_float(item.get("referencePrice")),
            match_price=_to_float(item.get("matchPrice")),
            price_change=_to_float(
                item.get("priceChange") if item.get("priceChange") is not None else item.get("indexChange")
            ),
            percent_price_change=_to_float(
                item.get("percentPriceChange")
                if item.get("percentPriceChange") is not None
                else item.get("percentIndexChange")
            ),
            average_price=_to_float(item.get("averagePrice")),
            reference_price_adjusted=_to_float(item.get("referencePriceAdjusted")),
            open_price_adjusted=_to_float(item.get("openPriceAdjusted")),
            close_price_adjusted=adj_close,
            highest_price_adjusted=_to_float(item.get("highestPriceAdjusted")),
            lowest_price_adjusted=_to_float(item.get("lowestPriceAdjusted")),
            average_price_adjusted=_to_float(item.get("averagePriceAdjusted")),
            price_change_adjusted=_to_float(item.get("priceChangeAdjusted")),
            percent_price_change_adjusted=_to_float(item.get("percentPriceChangeAdjusted")),
            total_match_volume=_to_float(item.get("totalMatchVolume")),
            total_match_value=_to_float(item.get("totalMatchValue")),
            total_deal_volume=_to_float(item.get("totalDealVolume")),
            total_deal_value=_to_float(item.get("totalDealValue")),
            total_buy_trade=_to_float(item.get("totalBuyTrade")),
            total_buy_trade_volume=_to_float(item.get("totalBuyTradeVolume")),
            total_sell_trade=_to_float(item.get("totalSellTrade")),
            total_sell_trade_volume=_to_float(item.get("totalSellTradeVolume")),
            total_buy_unmatched_volume=_to_float(item.get("totalBuyUnmatchedVolume")),
            total_sell_unmatched_volume=_to_float(item.get("totalSellUnmatchedVolume")),
            foreign_buy_volume_total=_to_float(item.get("foreignBuyVolumeTotal")),
            foreign_buy_value_total=_to_float(item.get("foreignBuyValueTotal")),
            foreign_sell_volume_total=_to_float(item.get("foreignSellVolumeTotal")),
            foreign_sell_value_total=_to_float(item.get("foreignSellValueTotal")),
            foreign_net_volume_total=_to_float(item.get("foreignNetVolumeTotal")),
            foreign_net_value_total=_to_float(item.get("foreignNetValueTotal")),
            foreign_owned_percentage=_to_float(item.get("foreignOwnedPercentage")),
        )

    def _get_daily_prices_iq(
        self,
        sym: str,
        start_date: date,
        end: date,
    ) -> list[DailyPrice]:
        """Fetch full 40+ field daily trading history from Vietcap IQ paginated endpoints."""
        from_str = start_date.strftime("%Y%m%d")
        to_str = end.strftime("%Y%m%d")
        is_index = sym in {"VNINDEX", "VN30", "HNXINDEX", "UPCOMINDEX"}
        bars: dict[date, DailyPrice] = {}
        page = 0

        while True:
            if is_index:
                url = f"{IQ_BASE_URL}/market-indices/history"
                params: dict[str, Any] = {
                    "index": sym,
                    "fromDate": from_str,
                    "toDate": to_str,
                    "page": page,
                    "size": 250,
                }
            else:
                url = f"{IQ_BASE_URL}/company/{sym}/price-history"
                params = {
                    "fromDate": from_str,
                    "toDate": to_str,
                    "page": page,
                    "size": 250,
                }

            payload = self._request_json("GET", url, params=params)
            data = (payload or {}).get("data") or {}
            content = data.get("content") or []
            if not content:
                break

            for item in content:
                bar = self._parse_iq_price_item(sym, item)
                if bar is not None and start_date <= bar.trade_date <= end:
                    bars[bar.trade_date] = bar

            total_pages = _to_int(data.get("totalPages"), 0)
            page += 1
            if page >= total_pages:
                break

        return [bars[d] for d in sorted(bars)]

    def get_daily_prices(
        self,
        symbol: str,
        start_date: date,
        end_date: date | None = None,
    ) -> list[DailyPrice]:
        sym = symbol.strip().upper()
        end = end_date or date.today()
        if start_date > end:
            return []

        try:
            iq_bars = self._get_daily_prices_iq(sym, start_date, end)
            if iq_bars:
                return iq_bars
        except httpx.HTTPStatusError as exc:
            status = exc.response.status_code if exc.response is not None else None
            if status != 404:
                logger.debug("IQ price-history unavailable for %s (%s), falling back to gap-chart", sym, exc)
        except Exception as exc:
            logger.debug("IQ price-history error for %s (%s), falling back to gap-chart", sym, exc)

        end_dt = datetime.combine(end, dt_time(23, 59, 59), tzinfo=timezone.utc)
        calendar_days = max(1, (end - start_date).days + 1)
        # Trading days are ~5/7 of calendar days; request a generous buffer so start_date is covered.
        count_back = max(30, int(calendar_days * 0.8) + 60)

        payload = self._request_json(
            "POST",
            f"{TRADING_BASE_URL}/chart/OHLCChart/gap-chart",
            json_body={
                "timeFrame": "ONE_DAY",
                "symbols": [sym],
                "to": int(end_dt.timestamp()),
                "countBack": count_back,
            },
        )
        if not payload:
            return []

        series = payload[0]
        timestamps = series.get("t") or []
        opens = series.get("o") or []
        highs = series.get("h") or []
        lows = series.get("l") or []
        closes = series.get("c") or []
        volumes = series.get("v") or []
        values = series.get("accumulatedValue") or []

        bars: dict[date, DailyPrice] = {}
        for idx, raw_ts in enumerate(timestamps):
            ts = _to_int(raw_ts, -1)
            if ts < 0 or idx >= len(closes):
                continue
            close_px = _to_float(closes[idx])
            if close_px is None:
                continue
            trade_dt = datetime.fromtimestamp(ts, tz=timezone.utc).date()
            if trade_dt < start_date or trade_dt > end:
                continue

            bars[trade_dt] = DailyPrice(
                symbol=sym,
                trade_date=trade_dt,
                open=_to_float(opens[idx]) if idx < len(opens) else None,
                high=_to_float(highs[idx]) if idx < len(highs) else None,
                low=_to_float(lows[idx]) if idx < len(lows) else None,
                close=close_px,
                volume=_to_int(volumes[idx]) if idx < len(volumes) else 0,
                value=_to_float(values[idx]) if idx < len(values) else None,
                adj_close=close_px,
            )

        return [bars[d] for d in sorted(bars)]

    def get_financial_metrics(self, symbol: str) -> list[FinancialMetric]:
        """Fetch financial statement field_code -> Vietnamese/English label dictionary."""
        sym = symbol.strip().upper()
        payload = self._request_json("GET", f"{IQ_BASE_URL}/company/{sym}/financial-statement/metrics")
        data = (payload or {}).get("data") or {}
        metrics: list[FinancialMetric] = []
        for section in ("BALANCE_SHEET", "INCOME_STATEMENT", "CASH_FLOW", "NOTE"):
            for item in data.get(section) or []:
                field_code = item.get("field")
                if not field_code:
                    continue
                metrics.append(
                    FinancialMetric(
                        section=section,
                        field_code=str(field_code),
                        title_vi=item.get("titleVi") or item.get("fullTitleVi"),
                        title_en=item.get("titleEn") or item.get("fullTitleEn"),
                        level=item.get("level"),
                        parent=item.get("parent"),
                    )
                )
        return metrics

    def get_fundamentals(
        self,
        symbol: str,
        start_year: int = 2021,
    ) -> list[FundamentalRecord]:
        sym = symbol.strip().upper()
        min_year = max(start_year, 2021)

        sections_map: dict[str, dict[tuple[str, int, int], dict[str, Any]]] = {}
        for section, raw_key in (
            ("INCOME_STATEMENT", "income_statement"),
            ("BALANCE_SHEET", "balance_sheet"),
            ("CASH_FLOW", "cash_flow"),
            ("NOTE", "note"),
        ):
            try:
                resp = self._request_json(
                    "GET",
                    f"{IQ_BASE_URL}/company/{sym}/financial-statement",
                    params={"section": section},
                )
            except Exception as exc:
                logger.warning("Failed to fetch %s for %s: %s", section, sym, exc)
                sections_map[raw_key] = {}
                continue

            fs_data = (resp or {}).get("data") or {}
            parsed: dict[tuple[str, int, int], dict[str, Any]] = {}
            for ptype, rows in (("Q", fs_data.get("quarters") or []), ("Y", fs_data.get("years") or [])):
                for row in rows:
                    yr = _to_int(row.get("yearReport"), 0)
                    if yr < min_year:
                        continue
                    length_rep = _to_int(row.get("lengthReport"), 0)
                    if ptype == "Y":
                        quarter = 0
                    elif 1 <= length_rep <= 4:
                        quarter = length_rep
                    else:
                        continue
                    parsed[(ptype, yr, quarter)] = row
            sections_map[raw_key] = parsed

        stats_resp = self._request_json(
            "GET",
            f"{IQ_BASE_URL}/company/{sym}/statistics-financial",
        )

        # Index statistics-financial by (period_type, year, quarter)
        stats_by_period: dict[tuple[str, int, int], dict[str, Any]] = {}
        for row in (stats_resp or {}).get("data") or []:
            yr = _to_int(row.get("yearReport") or row.get("year"), 0)
            q_raw = _to_int(row.get("quarter"), -1)
            if yr < min_year or q_raw < 0:
                continue
            if q_raw == 5:
                key = ("Y", yr, 0)
            elif 1 <= q_raw <= 4:
                key = ("Q", yr, q_raw)
            else:
                continue
            stats_by_period[key] = row

        all_keys: set[tuple[str, int, int]] = set(stats_by_period)
        for sec_dict in sections_map.values():
            all_keys.update(sec_dict)

        records: list[FundamentalRecord] = []
        for key in sorted(all_keys, key=lambda item: (item[1], item[0], item[2])):
            period_type, yr, quarter = key
            inc = sections_map["income_statement"].get(key, {})
            bs = sections_map["balance_sheet"].get(key, {})
            cf = sections_map["cash_flow"].get(key, {})
            note = sections_map["note"].get(key, {})
            st = stats_by_period.get(key, {})

            revenue = _to_float(inc.get("isa3"))
            net_income = _to_float(inc.get("isa22"))
            if net_income is None:
                net_income = _to_float(inc.get("isa20"))

            total_assets = _to_float(bs.get("bsa53"))
            total_equity = _to_float(bs.get("bsa78")) or _to_float(bs.get("bsa79"))
            st_debt = _to_float(bs.get("bsa56"))
            lt_debt = _to_float(bs.get("bsa71"))
            if st_debt is not None or lt_debt is not None:
                total_debt: float | None = (st_debt or 0.0) + (lt_debt or 0.0)
            else:
                total_debt = _to_float(bs.get("bsa54"))
            cfo = _to_float(cf.get("cfa18"))

            raw_json: dict[str, Any] = {}
            if inc:
                raw_json["income_statement"] = inc
            if bs:
                raw_json["balance_sheet"] = bs
            if cf:
                raw_json["cash_flow"] = cf
            if note:
                raw_json["note"] = note
            if st:
                raw_json["statistics"] = st

            records.append(
                FundamentalRecord(
                    symbol=sym,
                    period_type=period_type,  # type: ignore[arg-type]
                    year=yr,
                    quarter=quarter,
                    report_date=_quarter_end_date(yr, period_type, quarter),
                    revenue=revenue,
                    net_income=net_income,
                    total_assets=total_assets,
                    total_equity=total_equity,
                    total_debt=total_debt,
                    cfo=cfo,
                    eps=_to_float(inc.get("isa23")),
                    pe=_to_float(st.get("pe")),
                    pb=_to_float(st.get("pb")),
                    roe=_to_float(st.get("roe")),
                    roa=_to_float(st.get("roa")),
                    debt_to_equity=_to_float(st.get("debtToEquity")),
                    gross_margin=_to_float(st.get("grossMargin")),
                    net_margin=_to_float(st.get("afterTaxProfitMargin")),
                    raw_json=raw_json or None,
                )
            )

        return records

    @staticmethod
    def _parse_iso_date(val: Any) -> date | None:
        if val is None or val == "":
            return None
        text = str(val).strip()
        if not text:
            return None
        try:
            return date.fromisoformat(text[:10])
        except ValueError:
            return None

    @staticmethod
    def _is_bond_fund(
        *,
        fund_structure: str | None = None,
        fund_name_vi: str | None = None,
        fund_name_en: str | None = None,
        ticker: str | None = None,
    ) -> bool:
        """Return True when a fund is a bond/fixed-income fund to exclude from equity collection."""
        structure = (fund_structure or "").strip().lower()
        if structure in {"bond", "bond fund", "trái phiếu", "trai phieu"}:
            return True

        combined = " ".join(
            part.strip().lower()
            for part in (fund_name_vi or "", fund_name_en or "", ticker or "")
            if part
        )
        bond_keywords = (
            "trái phiếu",
            "trai phieu",
            "bond fund",
            "fixed income",
            "quỹ đầu tư tp ",
            "đầu tư tp ",
            "tp mở",
        )
        return any(kw in combined for kw in bond_keywords)

    @staticmethod
    def _clean_bearer_token(token: str | None) -> str:
        cleaned = (token or "").strip()
        if cleaned.lower().startswith("bearer "):
            cleaned = cleaned[7:].strip()
        return cleaned

    @staticmethod
    def _is_valid_stock_symbol(symbol: str) -> bool:
        return bool(re.fullmatch(r"[A-Z0-9]{1,10}", symbol)) and symbol not in {"OTHER", "OTHERS"}

    @staticmethod
    def _is_jwt_expired(token: str) -> bool:
        parts = token.split(".")
        if len(parts) != 3:
            return False
        try:
            padded = parts[1] + "=" * (-len(parts[1]) % 4)
            claims = json.loads(base64.urlsafe_b64decode(padded.encode("ascii")).decode("utf-8"))
        except Exception:
            return False
        exp = claims.get("exp")
        if isinstance(exp, (int, float)):
            return float(exp) <= time.time()
        return False

    def set_access_token(self, token: str) -> None:
        """Update Bearer token on the underlying HTTP client."""
        cleaned = self._clean_bearer_token(token)
        self._access_token = cleaned
        if cleaned:
            self._client.headers["Authorization"] = f"Bearer {cleaned}"
        else:
            self._client.headers.pop("Authorization", None)

    def get_fund_nav_latest(self, organ_code: str) -> tuple[float | None, date | None]:
        """Fetch latest NAV per unit and trading date for a fund organCode."""
        url = f"{IQ_BASE_URL}/funds/{organ_code}/nav-history"
        payload = self._request_json("GET", url, params={"lengthReport": 1})
        rows = payload.get("data") if isinstance(payload, dict) else None
        if not isinstance(rows, list) or not rows:
            return None, None
        latest = rows[0] if isinstance(rows[0], dict) else {}
        nav = _to_float(latest.get("navPerShare") or latest.get("nav"))
        as_of = self._parse_iso_date(latest.get("tradingDate") or latest.get("date"))
        return nav, as_of

    def get_institutional_funds(self, *, equity_only: bool = True) -> list[InstitutionalFund]:
        """Fetch institutional funds list from Vietcap IQ, excluding bond funds by default."""
        payload = self._request_json("GET", f"{IQ_BASE_URL}/funds")
        rows = payload.get("data") if isinstance(payload, dict) else None
        if not isinstance(rows, list):
            return []

        funds: list[InstitutionalFund] = []
        for item in rows:
            if not isinstance(item, dict):
                continue
            fund_code = str(item.get("ticker") or item.get("tag") or item.get("organCode") or "").strip().upper()
            if not fund_code:
                continue
            organ_code = str(item.get("organCode") or "").strip() or None
            name_vi = item.get("organNameVi") or item.get("viOrganName")
            name_en = item.get("organNameEn") or item.get("enOrganName")
            fund_structure = item.get("fundStructure") or item.get("structureName")
            fund_type = item.get("fundType") or item.get("typeName")

            if equity_only and self._is_bond_fund(
                fund_structure=str(fund_structure) if fund_structure else None,
                fund_name_vi=str(name_vi) if name_vi else None,
                fund_name_en=str(name_en) if name_en else None,
                ticker=fund_code,
            ):
                continue

            if not fund_structure:
                fund_structure = "Equity"

            funds.append(
                InstitutionalFund(
                    fund_code=fund_code,
                    organ_code=organ_code,
                    fund_name=str(name_vi).strip() if name_vi else None,
                    fund_name_en=str(name_en).strip() if name_en else None,
                    fund_type=str(fund_type).strip() if fund_type else None,
                    fund_structure=str(fund_structure).strip(),
                    management_company=(
                        str(item.get("managementCompany")).strip()
                        if item.get("managementCompany")
                        else None
                    ),
                    nav_per_unit=_to_float(item.get("navPerShare") or item.get("nav")),
                    total_nav=_to_float(item.get("totalNav")),
                    as_of_date=self._parse_iso_date(item.get("asOfDate") or item.get("tradingDate")),
                    raw_json=item,
                )
            )
        return funds

    def get_holdings_summary(self) -> list[dict[str, Any]]:
        """Fetch aggregated stock holdings across funds (`?tab=holdings`)."""
        url = f"{IQ_BASE_URL}/funds/holding"
        payload = self._request_json("POST", url, json_body={})
        rows = payload.get("data") if isinstance(payload, dict) else None
        return [r for r in rows if isinstance(r, dict)] if isinstance(rows, list) else []

    def _resolve_fund_codes(
        self,
        fund_code: str | None,
        organ_code: str | None,
    ) -> tuple[str, str] | None:
        """Resolve (organ_code, fund_code) pair for Vietcap fund endpoints."""
        target_organ = (organ_code or "").strip()
        target_code = (fund_code or "").strip().upper()
        if not target_organ:
            if not target_code:
                raise ValueError("Either organ_code or fund_code must be provided.")
            funds = self.get_institutional_funds(equity_only=False)
            match = next((f for f in funds if f.fund_code == target_code), None)
            if match is None or not match.organ_code:
                return None
            target_organ = match.organ_code
        if not target_code:
            target_code = target_organ
        return target_organ, target_code

    def get_fund_holdings(
        self,
        fund_code: str | None = None,
        organ_code: str | None = None,
        as_of_date: date | None = None,
    ) -> list[FundHoldingRecord]:
        """Fetch latest stock holdings snapshot for a specific institutional fund."""
        resolved = self._resolve_fund_codes(fund_code, organ_code)
        if resolved is None:
            return []
        target_organ, target_code = resolved

        url = f"{IQ_BASE_URL}/funds/{target_organ}/holding"
        payload = self._request_json("POST", url, json_body={})
        rows = payload.get("data") if isinstance(payload, dict) else None
        if not isinstance(rows, list):
            return []

        fallback_date = as_of_date or date.today()
        records: list[FundHoldingRecord] = []
        for item in rows:
            if not isinstance(item, dict):
                continue
            sym = str(item.get("assetTicker") or item.get("ticker") or "").strip().upper()
            if not sym:
                continue
            rep_date = (
                self._parse_iso_date(
                    item.get("endDate") or item.get("reportDate") or item.get("tradingDate")
                )
                or fallback_date
            )
            portfolio_weight = _to_float(item.get("portfolioWeight"))
            weight_pct = (
                round(portfolio_weight * 100.0, 4)
                if portfolio_weight is not None
                else _to_float(
                    item.get("percentHolding")
                    or item.get("weight")
                    or item.get("proportion")
                    or item.get("percent")
                )
            )
            records.append(
                FundHoldingRecord(
                    fund_code=target_code,
                    symbol=sym,
                    report_date=rep_date,
                    weight_pct=weight_pct,
                    shares_held=_to_float(
                        item.get("quantity")
                        or item.get("holdingVolume")
                        or item.get("shares")
                    ),
                    market_value=_to_float(
                        item.get("marketValue") or item.get("holdingValue")
                    ),
                    change_shares=_to_float(
                        item.get("changeVolume") or item.get("changeShares")
                    ),
                    change_weight_pct=_to_float(
                        item.get("changePercent") or item.get("changeWeight")
                    ),
                    market_price=_to_float(item.get("marketPrice")),
                    icb_code=(
                        str(item.get("assetIcbCodeLv2")).strip()
                        if item.get("assetIcbCodeLv2") is not None
                        else None
                    ),
                    raw_json=item,
                )
            )
        return records

    def get_fund_holdings_history(
        self,
        fund_code: str | None = None,
        organ_code: str | None = None,
        from_month: str = "2021-01",
        to_month: str | None = None,
    ) -> list[FundHoldingRecord]:
        """Fetch historical monthly top-10 stock holdings for a specific institutional fund."""
        if not self._access_token:
            raise VietcapAuthError("VIETCAP_ACCESS_TOKEN is missing; cannot fetch holding/history details.")
        if self._is_jwt_expired(self._access_token):
            raise VietcapAuthError("VIETCAP_ACCESS_TOKEN has expired; please refresh the token.")

        resolved = self._resolve_fund_codes(fund_code, organ_code)
        if resolved is None:
            return []
        target_organ, target_code = resolved

        target_to_month = (to_month or date.today().strftime("%Y-%m")).strip()
        url = f"{IQ_BASE_URL}/funds/{target_organ}/holding/history"
        payload = self._request_json(
            "GET",
            url,
            params={
                "language": 1,
                "fromMonth": from_month.strip(),
                "toMonth": target_to_month,
                "type": 1,
            },
        )
        if isinstance(payload, dict) and payload.get("successful") is False:
            status = payload.get("status")
            err_msg = str(payload.get("exception") or payload.get("msg") or "Unknown error")
            if status == 401 or payload.get("code") == 100 or "token" in err_msg.lower():
                raise VietcapAuthError(
                    f"Vietcap IQ authentication failed for {target_code} ({target_organ}): "
                    f"status={status} msg={err_msg}"
                )
            logger.warning(
                "Vietcap holding/history failed for %s (%s): status=%s msg=%s",
                target_code,
                target_organ,
                status,
                err_msg,
            )
            return []

        data_block = payload.get("data") if isinstance(payload, dict) else None
        rows = data_block.get("data") if isinstance(data_block, dict) else None
        if not isinstance(rows, list):
            return []

        records: list[FundHoldingRecord] = []
        for entry in rows:
            if not isinstance(entry, dict):
                continue
            rep_date = self._parse_iso_date(entry.get("date"))
            holdings_map = entry.get("holdings")
            if rep_date is None or not isinstance(holdings_map, dict):
                continue
            for raw_sym, item in holdings_map.items():
                if not isinstance(item, dict):
                    continue
                sym = str(raw_sym).strip().upper()
                if not self._is_valid_stock_symbol(sym):
                    continue
                portfolio_weight = _to_float(item.get("portfolioWeight"))
                weight_pct = (
                    round(portfolio_weight * 100.0, 4)
                    if portfolio_weight is not None
                    else None
                )
                records.append(
                    FundHoldingRecord(
                        fund_code=target_code,
                        symbol=sym,
                        report_date=rep_date,
                        weight_pct=weight_pct,
                        shares_held=_to_float(item.get("quantity")),
                        market_value=_to_float(item.get("marketValue")),
                        raw_json={
                            "date": entry.get("date"),
                            "assetTicker": sym,
                            **item,
                        },
                    )
                )
        return records

    @staticmethod
    def _parse_event_date(val: Any) -> date | None:
        if val is None or val == "":
            return None
        if isinstance(val, datetime):
            return val.date()
        if isinstance(val, date):
            return val
        if isinstance(val, (int, float)):
            ts = float(val)
            if ts > 1e12:
                ts /= 1000.0
            try:
                return datetime.fromtimestamp(ts, tz=timezone.utc).date()
            except (OverflowError, OSError, ValueError):
                return None
        text = str(val).strip()
        if not text:
            return None
        if len(text) == 8 and text.isdigit():
            try:
                return datetime.strptime(text, "%Y%m%d").date()
            except ValueError:
                return None
        try:
            return date.fromisoformat(text[:10])
        except ValueError:
            pass
        for fmt in ("%d/%m/%Y", "%Y/%m/%d"):
            try:
                return datetime.strptime(text[:10], fmt).date()
            except ValueError:
                continue
        return None

    @staticmethod
    def _parse_ratio(val: Any) -> float:
        if val is None or val == "":
            return 0.0
        if isinstance(val, (int, float)):
            return float(val)
        text = str(val).strip()
        if not text:
            return 0.0
        if text.endswith("%"):
            num = _to_float(text[:-1])
            return (num / 100.0) if num is not None else 0.0
        if ":" in text:
            left, right = text.split(":", 1)
            base = _to_float(left.strip())
            new = _to_float(right.strip())
            if base is not None and new is not None and base > 0:
                return new / base
            return 0.0
        num = _to_float(text)
        return num if num is not None else 0.0

    @staticmethod
    def _extract_event_rows(payload: Any) -> list[dict[str, Any]]:
        if isinstance(payload, list):
            return [r for r in payload if isinstance(r, dict)]
        if not isinstance(payload, dict):
            return []
        data = payload.get("data")
        if isinstance(data, list):
            return [r for r in data if isinstance(r, dict)]
        if isinstance(data, dict):
            for key in ("content", "items", "rows", "events", "list"):
                nested = data.get(key)
                if isinstance(nested, list):
                    return [r for r in nested if isinstance(r, dict)]
        for key in ("content", "items", "rows", "events"):
            nested = payload.get(key)
            if isinstance(nested, list):
                return [r for r in nested if isinstance(r, dict)]
        return []

    @staticmethod
    def _first_present(item: dict[str, Any], *keys: str) -> Any:
        for key in keys:
            val = item.get(key)
            if val is not None and val != "":
                return val
        return None

    def get_corporate_events(
        self,
        symbol: str,
        from_date: date | None = None,
        to_date: date | None = None,
        event_codes: tuple[str, ...] = ("DIV", "ISS"),
    ) -> list[CorporateEvent]:
        """Fetch corporate events (dividends, issues, splits) from Vietcap IQ."""
        sym = symbol.strip().upper()
        if not sym:
            return []

        # Vietcap IQ /events returns 400 "Invalid datetime" if fromDate/toDate are omitted.
        effective_from = from_date or date(2021, 1, 1)
        effective_to = to_date or date(date.today().year + 1, 12, 31)

        base_params: dict[str, Any] = {
            "ticker": sym,
            "size": 100,
            "fromDate": effective_from.strftime("%Y%m%d"),
            "toDate": effective_to.strftime("%Y%m%d"),
        }
        if event_codes:
            codes = ",".join(c.strip().upper() for c in event_codes if c.strip())
            if codes:
                base_params["eventCode"] = codes

        rows: list[dict[str, Any]] = []
        page = 0
        total_pages = 1
        while page < total_pages:
            params = {**base_params, "page": page}
            try:
                payload = self._request_json("GET", f"{IQ_BASE_URL}/events", params=params)
            except Exception as exc:
                logger.warning("Failed to fetch corporate events for %s (page %d): %s", sym, page, exc)
                break
            page_rows = self._extract_event_rows(payload)
            if not page_rows:
                break
            rows.extend(page_rows)
            if isinstance(payload, dict) and isinstance(payload.get("data"), dict):
                tp = _to_int(payload["data"].get("totalPages"), default=1)
                total_pages = max(tp, 1)
            page += 1

        if not rows:
            return []

        events: list[CorporateEvent] = []
        for item in rows:
            try:
                ex_dt = self._parse_event_date(
                    self._first_present(item, "exrightDate", "exDate", "exRightDate", "exDividendDate")
                )
                if ex_dt is None:
                    continue
                if from_date is not None and ex_dt < from_date:
                    continue
                if to_date is not None and ex_dt > to_date:
                    continue

                item_sym = str(
                    self._first_present(item, "ticker", "symbol") or sym
                ).strip().upper() or sym
                event_code = str(
                    self._first_present(item, "eventCode", "eventType", "code") or "OTHER"
                ).strip().upper() or "OTHER"
                raw_name = self._first_present(
                    item,
                    "eventTitleVi",
                    "eventName",
                    "eventTitleEn",
                    "eventTitle",
                    "eventNameVi",
                    "eventNameEn",
                    "name",
                    "title",
                    "description",
                )
                event_name = str(raw_name).strip() if raw_name is not None else None

                record_dt = self._parse_event_date(
                    self._first_present(item, "recordDate", "lastRegisterDate")
                )
                exec_dt = self._parse_event_date(
                    self._first_present(
                        item,
                        "payoutDate",
                        "listingDate",
                        "executionDate",
                        "issueDate",
                        "payDate",
                        "paymentDate",
                    )
                )

                cash_keys = ("cashDividendPerShare", "cashDividend", "dividendPerShare", "cashPerShare")
                if event_code == "DIV":
                    cash_keys = (*cash_keys, "valuePerShare")
                cash_val = _to_float(self._first_present(item, *cash_keys))
                cash_dividend = float(cash_val) if cash_val is not None else 0.0

                ratio_keys = (
                    "stockRatio",
                    "stockDividendRatio",
                    "bonusRatio",
                    "issueRatio",
                    "rightRatio",
                    "shareRatio",
                )
                if event_code != "DIV":
                    # Vietcap IQ includes exerciseRatio on DIV rows as % of par value, not a stock ratio.
                    ratio_keys = (*ratio_keys, "exerciseRatio")
                stock_ratio = self._parse_ratio(self._first_present(item, *ratio_keys))

                issue_price = _to_float(
                    self._first_present(item, "issuePrice", "subscriptionPrice", "price")
                )

                events.append(
                    CorporateEvent(
                        symbol=item_sym,
                        event_code=event_code,
                        event_name=event_name or None,
                        ex_date=ex_dt,
                        record_date=record_dt,
                        execution_date=exec_dt,
                        cash_dividend_per_share=cash_dividend,
                        stock_ratio=stock_ratio,
                        issue_price=issue_price,
                        raw_json=item,
                    )
                )
            except Exception as exc:
                logger.debug("Skipping malformed corporate event item for %s: %s", sym, exc)
                continue

        return events
