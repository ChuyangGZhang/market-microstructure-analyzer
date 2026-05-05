# Architecture — Real-Time Market Microstructure Analyzer

## System Overview

```
┌─────────────────┐    ┌────────────────────────────┐
│  Market Data     │    │       FastAPI Backend       │
│  Feeds           │───▶│  ┌──────────────────────┐  │
│  (Alpaca/Polygon)│    │  │ Microstructure Engine │  │
└─────────────────┘    │  │  • Kyle's Lambda      │  │
                       │  │  • Amihud Illiquidity  │  │
                       │  │  • Roll Spread         │  │
                       │  │  • Order Imbalance     │  │
                       │  └──────────┬───────────┘  │
                       │             │               │
                       │  ┌──────────▼───────────┐  │
                       │  │  WebSocket Manager    │  │
                       │  │  (real-time push)     │  │
                       │  └──────────────────────┘  │
                       └─────────────┬──────────────┘
                                     │
              ┌──────────────────────▼──────────────────┐
              │           TimescaleDB                    │
              │  (hypertables for time-series storage)  │
              └─────────────────────────────────────────┘
```

## Key Metrics
- **Kyle's Lambda**: Price impact coefficient — sensitivity of price to order flow
- **Amihud Illiquidity**: Average daily ratio of absolute return to volume
- **Roll's Spread**: Implied bid-ask spread from serial price covariance
- **Order Imbalance**: (bid_vol - ask_vol) / (bid_vol + ask_vol)
- **VWAP**: Volume-weighted average price for fair value estimation
- **Effective/Realized Spread**: Transaction cost decomposition
