-- compressions of `ticks`; buckets are aligned to the wall clock, ts_no_tz is the bucket start

-- 1 minute
CREATE TABLE IF NOT EXISTS compression_M1 (
    ts_no_tz INTEGER NOT NULL,  -- bucket start, same encoding as ticks.ts_no_tz
    open REAL NOT NULL,
    high REAL NOT NULL,
    low REAL NOT NULL,
    close REAL NOT NULL,
    volume INTEGER,  -- NULL if all underlying volumes are unknown
    PRIMARY KEY (ts_no_tz)) WITHOUT ROWID;

-- 15 minutes
CREATE TABLE IF NOT EXISTS compression_M15 (
    ts_no_tz INTEGER NOT NULL,  -- bucket start, same encoding as ticks.ts_no_tz
    open REAL NOT NULL,
    high REAL NOT NULL,
    low REAL NOT NULL,
    close REAL NOT NULL,
    volume INTEGER,  -- NULL if all underlying volumes are unknown
    PRIMARY KEY (ts_no_tz)) WITHOUT ROWID;

-- 30 minutes
CREATE TABLE IF NOT EXISTS compression_M30 (
    ts_no_tz INTEGER NOT NULL,  -- bucket start, same encoding as ticks.ts_no_tz
    open REAL NOT NULL,
    high REAL NOT NULL,
    low REAL NOT NULL,
    close REAL NOT NULL,
    volume INTEGER,  -- NULL if all underlying volumes are unknown
    PRIMARY KEY (ts_no_tz)) WITHOUT ROWID;

-- 1 hour
CREATE TABLE IF NOT EXISTS compression_H1 (
    ts_no_tz INTEGER NOT NULL,  -- bucket start, same encoding as ticks.ts_no_tz
    open REAL NOT NULL,
    high REAL NOT NULL,
    low REAL NOT NULL,
    close REAL NOT NULL,
    volume INTEGER,  -- NULL if all underlying volumes are unknown
    PRIMARY KEY (ts_no_tz)) WITHOUT ROWID;

-- 1 day
CREATE TABLE IF NOT EXISTS compression_D1 (
    ts_no_tz INTEGER NOT NULL,  -- bucket start, same encoding as ticks.ts_no_tz
    open REAL NOT NULL,
    high REAL NOT NULL,
    low REAL NOT NULL,
    close REAL NOT NULL,
    volume INTEGER,  -- NULL if all underlying volumes are unknown
    PRIMARY KEY (ts_no_tz)) WITHOUT ROWID;
