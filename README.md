<div align="center">

# 📈 Real-Time Market Microstructure Analyzer

**Order book analysis, liquidity metrics, and trade signal generation with WebSocket streaming.**

[![CI](https://github.com/your-username/market-microstructure-analyzer/actions/workflows/ci.yml/badge.svg)](https://github.com/your-username/market-microstructure-analyzer/actions)
[![Python 3.11](https://img.shields.io/badge/python-3.11-blue.svg)](https://python.org)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

[Features](#features) · [Architecture](#architecture) · [Quick Start](#quick-start) · [Metrics](#microstructure-metrics) · [Roadmap](#roadmap)

</div>

---

## Features

- **Real-Time Order Book** — WebSocket-based streaming of bid/ask levels with depth visualization
- **Microstructure Metrics** — Kyle's Lambda, Amihud Illiquidity, Roll's Spread, Order Imbalance, VWAP
- **Trade Signal Engine** — Momentum, mean-reversion, imbalance, and spread-widening signals
- **Technical Indicators** — EMA, Bollinger Bands, VWAP with efficient NumPy implementations
- **TimescaleDB Storage** — Hypertable-based time-series storage for high-frequency data
- **Multi-Feed Support** — Alpaca Markets and Polygon.io data feed integrations

## Tech Stack

| Layer | Technologies |
|-------|-------------|
| **Backend** | FastAPI, WebSockets, NumPy, SciPy, pandas, statsmodels |
| **Frontend** | Next.js 14, React 18, Tailwind CSS, Lightweight Charts |
| **Database** | TimescaleDB (PostgreSQL), Redis |
| **Data Feeds** | Alpaca Markets, Polygon.io |
| **Infra** | Docker Compose, Google Cloud Run, GitHub Actions CI |

## Microstructure Metrics

| Metric | Description | Formula |
|--------|-------------|---------|
| **Kyle's Lambda** | Price impact coefficient | Cov(ΔP, SignedVol) / Var(SignedVol) |
| **Amihud Illiquidity** | Average abs return per dollar volume | E[\|rₜ\| / Volₜ] |
| **Roll's Spread** | Implied bid-ask spread | 2√(-Cov(ΔPₜ, ΔPₜ₋₁)) |
| **Order Imbalance** | Directional pressure | (BidVol - AskVol) / (BidVol + AskVol) |
| **VWAP** | Fair value estimate | Σ(Pᵢ × Vᵢ) / Σ(Vᵢ) |
| **Effective Spread** | Actual transaction cost | 2 × \|Pₜᵣₐ𝒹ₑ - Midₜ\| |

## Quick Start

### Prerequisites

- Python 3.11+, Node.js 20+, Docker & Docker Compose
- Alpaca or Polygon API keys

### 1. Clone & Configure

```bash
git clone https://github.com/your-username/market-microstructure-analyzer.git
cd market-microstructure-analyzer
cp .env.example .env
# Fill in ALPACA_API_KEY, POLYGON_API_KEY
```

### 2. Run with Docker Compose

```bash
docker compose up --build
```

| Service | URL |
|---------|-----|
| Frontend | http://localhost:3000 |
| Backend API | http://localhost:8000 |
| WebSocket | ws://localhost:8000/ws/{SYMBOL} |
| API Docs | http://localhost:8000/docs |

### 3. Run Tests

```bash
pytest tests/ -v --cov=backend/app
```

## API Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/api/v1/orderbook/{symbol}` | Live order book snapshot |
| `GET` | `/api/v1/analytics/{symbol}/metrics` | Microstructure metrics |
| `GET` | `/api/v1/signals/{symbol}` | Active trade signals |
| `POST` | `/api/v1/historical/query` | Historical data query |
| `WS` | `/ws/{symbol}` | Real-time data stream |

## Roadmap

- [x] Core microstructure metric computations
- [x] WebSocket connection manager
- [x] Order book and metrics dashboard
- [x] Technical indicator library (EMA, Bollinger, VWAP)
- [x] TimescaleDB hypertable schema
- [ ] Alpaca/Polygon WebSocket feed integration
- [ ] Trade signal backtesting module
- [ ] Market impact model (Almgren-Chriss)
- [ ] Toxicity detection (VPIN, PIN models)
- [ ] Multi-exchange latency arbitrage detection
- [ ] Real-time alerting via WebSocket push

## License

[MIT](LICENSE) — built by Hanxing Zhang
