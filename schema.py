"""Table definitions of the per-contract SQLite files (see store.py for the file layout).

The DDL itself lives in sql/*.sql so other applications can use the same files. Every statement is
`CREATE ... IF NOT EXISTS`, so applying them repeatedly is safe.
"""

import sqlite3
from pathlib import Path

SQL_DIR = Path(__file__).parent / "sql"
SQL_FILES = ("sources.sql", "ticks.sql", "compression.sql")

# bucket length in seconds of each compression table in sql/compression.sql
TIMEFRAMES = {
    "compression_M1": 60,
    "compression_M15": 15 * 60,
    "compression_M30": 30 * 60,
    "compression_H1": 60 * 60,
    "compression_D1": 24 * 60 * 60,
}


def statements(sql: str):
    """Split a script into single statements; SQLite itself decides where one ends (comments/strings may contain `;`)."""
    buf = ""
    for line in sql.splitlines(keepends=True):
        buf += line
        if sqlite3.complete_statement(buf):
            yield buf
            buf = ""


def create_tables(con: sqlite3.Connection) -> None:
    """Create every table and index that does not exist yet (current schema), inside the caller's transaction."""
    for name in SQL_FILES:
        for stmt in statements((SQL_DIR / name).read_text(encoding="utf-8")):
            con.execute(stmt)
