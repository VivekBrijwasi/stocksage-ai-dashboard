from fastapi import APIRouter, WebSocket
from streaming.websocket import stream_prices

router = APIRouter()

@router.websocket("/ws/{symbol}")
async def websocket_endpoint(websocket: WebSocket, symbol: str):
    await stream_prices(websocket, symbol)