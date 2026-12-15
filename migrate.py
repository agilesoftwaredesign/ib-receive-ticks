"""Bring per-contract SQLite files up to the current schema (see schema.py). Idempotent.

Run automatically at the start of main.py; can also be run on its own:
    python migrate.py [data-dir]        (default: ./data)
"""

import logging
import sqlite3
import sys
from pathlib import Path

from schema import TIMEFRAMES, create_tables

log = logging.getLogger(__name__)


def check_not_legacy(con: sqlite3.Connection, db_path) -> None:
    """Refuse files from before the OHLCV / JSON-`detail` schemas; they cannot be migrated."""
    cols = [r[1] for r in con.execute("PRAGMA table_info(ticks)")]
    if cols and "open" not in cols:
        raise RuntimeError(
            f"{db_path} has an old `ticks` schema (price instead of OHLCV); move or delete it"
        )
    src_cols = [r[1] for r in con.execute("PRAGMA table_info(sources)")]
    if src_cols and src_cols != ["source_id", "detail"]:
        raise RuntimeError(
            f"{db_path} has an old `sources` schema (no JSON `detail` column); move or delete it"
        )


def drop_source_columns(con: sqlite3.Connection) -> None:
    """Remove the `source` column from `ticks` and the compression tables if present."""
    with con:
        if "source" in [r[1] for r in con.execute("PRAGMA table_info(ticks)")]:
            con.execute("DROP INDEX IF EXISTS ix_ticks_src_ts")
            con.execute("ALTER TABLE ticks DROP COLUMN source")
        for table in TIMEFRAMES:
            if "source" not in [r[1] for r in con.execute(f"PRAGMA table_info({table})")]:
                continue
            # `source` is part of the primary key, so the table has to be rebuilt
            con.execute(f"ALTER TABLE {table} RENAME TO {table}_old")
            create_tables(con)  # recreates this table in its current form (the others already exist)
            con.execute(
                f"INSERT OR IGNORE INTO {table} SELECT ts_no_tz,open,high,low,close,volume "
                f"FROM {table}_old ORDER BY source, ts_no_tz"
            )
            con.execute(f"DROP TABLE {table}_old")


def drop_ticks_id(con: sqlite3.Connection) -> None:
    """Rebuild `ticks` without the surrogate `id` column (now keyed by ts_no_tz); on duplicates the newest row wins."""
    if "id" not in [r[1] for r in con.execute("PRAGMA table_info(ticks)")]:
        return
    with con:
        con.execute("DROP INDEX IF EXISTS ix_ticks_src_ts")
        con.execute("ALTER TABLE ticks RENAME TO ticks_old")
        create_tables(con)  # creates the new `ticks`
        con.execute(
            "INSERT OR REPLACE INTO ticks SELECT ts_no_tz,open,high,low,close,volume "
            "FROM ticks_old ORDER BY ts_no_tz, id"
        )
        con.execute("DROP TABLE ticks_old")


def migrate(con: sqlite3.Connection, db_path="database") -> None:
    """Migrate one open database to the current schema, creating missing tables."""
    check_not_legacy(con, db_path)
    drop_source_columns(con)
    drop_ticks_id(con)
    with con:
        create_tables(con)  # missing tables of a new or partly migrated file; no-op otherwise


def migrate_file(db_path) -> None:
    con = sqlite3.connect(db_path, timeout=30)
    try:
        migrate(con, db_path)
    finally:
        con.close()


def migrate_all(data_root) -> int:
    """Migrate every existing <data-root>/*/*.sqlite; returns the number of files migrated.

    A file that cannot be migrated is logged and skipped, so one bad file does not stop the others.
    """
    n = 0
    for db_path in sorted(Path(data_root).glob("*/*.sqlite")):
        try:
            migrate_file(db_path)
            n += 1
        except (RuntimeError, sqlite3.Error) as e:
            log.error(f"Migration of {db_path} failed: {e}")
    log.info(f"Database migration: {n} file(s) up to date")
    return n


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    migrate_all(sys.argv[1] if len(sys.argv) > 1 else "data")
