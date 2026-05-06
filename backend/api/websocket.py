from fastapi import APIRouter, WebSocket
import yfinance as yf
import asyncio
import json

router = APIRouter()

@router.websocket("/ws/{symbol}")
async def websocket_endpoint(websocket: WebSocket, symbol: str):
    await websocket.accept()

    while True:
        try:
            data = yf.download(symbol, period="1d", interval="1m")

            if data.empty:
                await websocket.send_text(json.dumps({"error": "Invalid symbol"}))
                await asyncio.sleep(5)
                continue

            price = float(data["Close"].iloc[-1])

            await websocket.send_text(json.dumps({
                "symbol": symbol,
                "price": price
            }))

            await asyncio.sleep(5)

        except Exception as e:
            await websocket.send_text(json.dumps({"error": str(e)}))
            await asyncio.sleep(5)