"""Application configuration loaded from environment variables and .env."""

from datetime import date
from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime settings for vn-solo-fund."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    supabase_url: str = ""
    supabase_key: str = ""
    supabase_db_url: str = ""
    vietcap_rate_limit_sec: float = 0.4
    vietcap_username: str = ""
    vietcap_password: str = ""
    vietcap_access_token: str = ""
    vietcap_refresh_token: str = ""
    backfill_start_date: date = date(2021, 1, 1)
    default_fee_rate: float = 0.0015
    sell_tax_rate: float = 0.001
    reports_dir: Path = Path("reports")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return a cached Settings instance."""
    return Settings()
