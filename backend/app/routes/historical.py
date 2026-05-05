from fastapi import APIRouter
from app.models.schemas import HistoricalQuery

router = APIRouter()

@router.post("/query")
async def query_historical(query: HistoricalQuery):
    return {"query": query.model_dump(), "data": [], "count": 0}
