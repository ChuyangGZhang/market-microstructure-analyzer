from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from app.routes import orderbook, analytics, signals, historical
from app.services.ws_manager import ConnectionManager

app = FastAPI(
    title="Market Microstructure Analyzer",
    version="0.1.0",
    description="Real-time order book analysis and market microstructure metrics",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(orderbook.router, prefix="/api/v1/orderbook", tags=["orderbook"])
app.include_router(analytics.router, prefix="/api/v1/analytics", tags=["analytics"])
app.include_router(signals.router, prefix="/api/v1/signals", tags=["signals"])
app.include_router(historical.router, prefix="/api/v1/historical", tags=["historical"])

manager = ConnectionManager()

@app.websocket("/ws/{symbol}")
async def websocket_endpoint(websocket: WebSocket, symbol: str):
    await manager.connect(websocket, symbol)
    try:
        while True:
            data = await websocket.receive_text()
            # Handle client commands (subscribe, unsubscribe, etc.)
            await manager.handle_message(websocket, symbol, data)
    except WebSocketDisconnect:
        manager.disconnect(websocket, symbol)

@app.get("/health")
async def health():
    return {"status": "healthy", "service": "market-microstructure-analyzer"}
