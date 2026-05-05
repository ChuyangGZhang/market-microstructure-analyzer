# API Documentation — Market Microstructure Analyzer

## REST Endpoints
| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/v1/orderbook/{symbol}` | Live order book snapshot |
| GET | `/api/v1/orderbook/{symbol}/depth` | Depth chart data |
| GET | `/api/v1/analytics/{symbol}/metrics` | Microstructure metrics |
| GET | `/api/v1/analytics/{symbol}/liquidity` | Liquidity profile |
| GET | `/api/v1/signals/{symbol}` | Active trade signals |
| GET | `/api/v1/signals/{symbol}/history` | Signal history |
| POST | `/api/v1/historical/query` | Historical data query |

## WebSocket
Connect to `ws://localhost:8000/ws/{SYMBOL}` for real-time streaming.

### Commands
```json
{"command": "subscribe"}
{"command": "ping"}
```
