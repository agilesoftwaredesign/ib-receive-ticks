-- base timeframe: 1 second
CREATE TABLE IF NOT EXISTS ticks (
    ts_no_tz INTEGER NOT NULL,  -- bar start, wall-clock time without timezone; epoch seconds as if UTC
    open REAL NOT NULL,
    high REAL NOT NULL,
    low REAL NOT NULL,
    close REAL NOT NULL,
    volume INTEGER,  -- NULL if unknown
    PRIMARY KEY (ts_no_tz)) WITHOUT ROWID;
