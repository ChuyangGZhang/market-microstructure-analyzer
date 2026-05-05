from fastapi import APIRouter
from app.models.schemas import OrderBookSnapshot

router = APIRouter()

@router.get("/{symbol}", response_model=OrderBookSnapshot)
async def get_orderbook(symbol: str, depth: int = 10):
    # TODO: Fetch live order book from data feed
    return OrderBookSnapshot(
        symbol=symbol.upper(),
        timestamp="2026-01-01T00:00:00Z",
        bids=[], asks=[], spread=0, mid_price=0,
    )

@router.get("/{symbol}/depth")
async def get_depth_chart(symbol: str, levels: int = 20):
    return {"symbol": symbol.upper(), "levels": levels, "bids": [], "asks": []}
