CREATE TABLE IF NOT EXISTS sources (
    source_id INTEGER PRIMARY KEY,
    detail    TEXT NOT NULL CHECK (json_valid(detail)));  -- JSON object: symbol, exchange, instrument_type, expiry,
                                                          -- contract-id, imported_at (last update time, UTC ISO 8601), ib (all non-empty fields of IB's ContractDetails,
                                                          -- with the Contract nested under ib.contract)
