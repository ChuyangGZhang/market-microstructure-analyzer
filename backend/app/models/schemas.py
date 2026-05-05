from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime
from enum import Enum

class Side(str, Enum):
    BID = "bid"
    ASK = "ask"

class OrderBookLevel(BaseModel):
    price: float
    size: float
    count: int = 1

class OrderBookSnapshot(BaseModel):
    symbol: str
    timestamp: datetime
    bids: list[OrderBookLevel]
    asks: list[OrderBookLevel]
    spread: float = 0.0
    mid_price: float = 0.0

class MicrostructureMetrics(BaseModel):
    symbol: str
    timestamp: datetime
    bid_ask_spread: float
    effective_spread: float
    realized_spread: float
    price_impact: float
    order_imbalance: float
    vwap: float
    kyle_lambda: Optional[float] = None
    amihud_illiquidity: Optional[float] = None
    roll_spread: Optional[float] = None
    depth_at_best: dict = Field(default_factory=dict)

class TradeSignal(BaseModel):
    symbol: str
    signal_type: str  # "momentum", "mean_reversion", "imbalance", "spread_widening"
    direction: str  # "long", "short", "neutral"
    strength: float = Field(ge=0, le=1)
    confidence: float = Field(ge=0, le=1)
    metadata: dict = Field(default_factory=dict)
    generated_at: datetime

class HistoricalQuery(BaseModel):
    symbol: str
    start: datetime
    end: datetime
    interval: str = "1min"  # 1min, 5min, 15min, 1h, 1d
    metrics: list[str] = ["spread", "volume", "vwap"]
