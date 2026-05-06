from fastapi import APIRouter
import yfinance as yf

from backend.core.model import train_lstm

router = APIRouter()

@router.post("/train/{symbol}")
def train(symbol: str):
    try:
        data = yf.download(symbol, period="2y")

        if data.empty:
            return {"error": "Invalid symbol"}

        prices = data["Close"].dropna().values

        model, scaler, metrics = train_lstm(symbol, prices)

        return {
            "message": f"Model trained for {symbol}",
            "metrics": metrics
        }

    except Exception as e:
        return {"error": str(e)}