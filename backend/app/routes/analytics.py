from fastapi import APIRouter
from app.models.schemas import MicrostructureMetrics
from app.services.microstructure import compute_metrics

router = APIRouter()

@router.get("/{symbol}/metrics", response_model=MicrostructureMetrics)
async def get_microstructure_metrics(symbol: str):
    metrics = await compute_metrics(symbol)
    return metrics

@router.get("/{symbol}/liquidity")
async def get_liquidity_profile(symbol: str):
    return {"symbol": symbol, "profile": "Liquidity analysis not yet connected"}
