CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS timescaledb;

CREATE TABLE orderbook_snapshots (
    time TIMESTAMPTZ NOT NULL,
    symbol TEXT NOT NULL,
    bids JSONB NOT NULL,
    asks JSONB NOT NULL,
    spread DOUBLE PRECISION,
    mid_price DOUBLE PRECISION
);
SELECT create_hypertable('orderbook_snapshots', 'time');

CREATE TABLE trades (
    time TIMESTAMPTZ NOT NULL,
    symbol TEXT NOT NULL,
    price DOUBLE PRECISION NOT NULL,
    size DOUBLE PRECISION NOT NULL,
    side TEXT,
    exchange TEXT
);
SELECT create_hypertable('trades', 'time');

CREATE TABLE microstructure_metrics (
    time TIMESTAMPTZ NOT NULL,
    symbol TEXT NOT NULL,
    bid_ask_spread DOUBLE PRECISION,
    effective_spread DOUBLE PRECISION,
    realized_spread DOUBLE PRECISION,
    price_impact DOUBLE PRECISION,
    order_imbalance DOUBLE PRECISION,
    vwap DOUBLE PRECISION,
    kyle_lambda DOUBLE PRECISION,
    amihud_illiquidity DOUBLE PRECISION,
    roll_spread DOUBLE PRECISION
);
SELECT create_hypertable('microstructure_metrics', 'time');

CREATE TABLE trade_signals (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    symbol TEXT NOT NULL,
    signal_type TEXT NOT NULL,
    direction TEXT NOT NULL,
    strength DOUBLE PRECISION,
    confidence DOUBLE PRECISION,
    metadata JSONB DEFAULT '{}',
    generated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_trades_symbol_time ON trades(symbol, time DESC);
CREATE INDEX idx_metrics_symbol_time ON microstructure_metrics(symbol, time DESC);
CREATE INDEX idx_signals_symbol ON trade_signals(symbol, generated_at DESC);
