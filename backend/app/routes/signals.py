from fastapi import APIRouter
from app.models.schemas import TradeSignal

router = APIRouter()

@router.get("/{symbol}")
async def get_signals(symbol: str):
    return {"symbol": symbol.upper(), "signals": []}

@router.get("/{symbol}/history")
async def get_signal_history(symbol: str, limit: int = 100):
    return {"symbol": symbol.upper(), "history": [], "limit": limit}
