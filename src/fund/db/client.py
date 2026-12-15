"""Supabase REST and direct PostgreSQL connection helpers."""

import psycopg
from supabase import Client, create_client

from fund.config import Settings, get_settings


def get_supabase_client(settings: Settings | None = None) -> Client:
    """Create a Supabase client from application settings."""
    cfg = settings or get_settings()
    if not cfg.supabase_url or not cfg.supabase_key:
        raise ValueError(
            "SUPABASE_URL and SUPABASE_KEY must be set in environment or .env."
        )
    return create_client(cfg.supabase_url, cfg.supabase_key)


def get_pg_connection(settings: Settings | None = None) -> psycopg.Connection:
    """Open a direct psycopg connection using SUPABASE_DB_URL."""
    cfg = settings or get_settings()
    if not cfg.supabase_db_url:
        raise ValueError(
            "SUPABASE_DB_URL must be set in environment or .env."
        )
    return psycopg.connect(cfg.supabase_db_url)
