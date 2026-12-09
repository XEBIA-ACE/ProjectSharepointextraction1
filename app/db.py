"""PostgreSQL connection helper; DSN comes from DATABASE_URL."""

import psycopg
from flask import current_app


def get_connection() -> psycopg.Connection:
    """Open a new connection. Caller is responsible for closing it."""
    return psycopg.connect(current_app.config["DATABASE_URL"], connect_timeout=5)


def check_database() -> bool:
    try:
        with get_connection() as conn, conn.cursor() as cur:
            cur.execute("SELECT 1")
            cur.fetchone()
        return True
    except psycopg.Error:
        return False
