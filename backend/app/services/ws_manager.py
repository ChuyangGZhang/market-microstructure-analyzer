"""WebSocket connection manager for real-time data streaming."""
from fastapi import WebSocket
import json

class ConnectionManager:
    def __init__(self):
        self.active_connections: dict[str, list[WebSocket]] = {}

    async def connect(self, websocket: WebSocket, symbol: str):
        await websocket.accept()
        if symbol not in self.active_connections:
            self.active_connections[symbol] = []
        self.active_connections[symbol].append(websocket)

    def disconnect(self, websocket: WebSocket, symbol: str):
        if symbol in self.active_connections:
            self.active_connections[symbol].remove(websocket)
            if not self.active_connections[symbol]:
                del self.active_connections[symbol]

    async def broadcast(self, symbol: str, data: dict):
        if symbol in self.active_connections:
            message = json.dumps(data)
            for ws in self.active_connections[symbol]:
                try:
                    await ws.send_text(message)
                except Exception:
                    self.disconnect(ws, symbol)

    async def handle_message(self, websocket: WebSocket, symbol: str, data: str):
        msg = json.loads(data)
        cmd = msg.get("command")
        if cmd == "subscribe":
            await websocket.send_text(json.dumps({"status": "subscribed", "symbol": symbol}))
        elif cmd == "ping":
            await websocket.send_text(json.dumps({"pong": True}))
