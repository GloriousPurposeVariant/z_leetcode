CREATE TABLE IF NOT EXISTS oil_trades (
    trade_id VARCHAR(64) PRIMARY KEY,
    trade_date DATE NOT NULL,
    commodity VARCHAR(64) NOT NULL,
    volume_bbl DECIMAL(20, 6) NOT NULL,
    price_usd DECIMAL(20, 6) NOT NULL,
    counterparty VARCHAR(255) NOT NULL,
    notional DECIMAL(40, 12)
        GENERATED ALWAYS AS (volume_bbl * price_usd) STORED,
    CONSTRAINT positive_volume CHECK (volume_bbl > 0)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_bin;
