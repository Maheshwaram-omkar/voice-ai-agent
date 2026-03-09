import os

import psycopg2


def _get_port() -> int:
    raw_port = os.getenv("POSTGRES_PORT", "5432")
    try:
        return int(raw_port)
    except (TypeError, ValueError):
        return 5432


def get_connection():
    return psycopg2.connect(
        dbname=os.getenv("POSTGRES_DB"),
        user=os.getenv("POSTGRES_USER"),
        password=os.getenv("POSTGRES_PASSWORD"),
        host=os.getenv("POSTGRES_HOST"),
        port=_get_port(),
    )


try:
    conn = get_connection()
    cursor = conn.cursor()
except Exception as e:
    print(f"Database connection failed: {e}")
    conn = None
    cursor = None
