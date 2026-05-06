from fastapi import APIRouter
import yfinance as yf
import numpy as np

from backend.core.model import load_lstm, predict_lstm

router = APIRouter()

@router.get("/predict/{symbol}")
def predict(symbol: str):
    try:
        model = load_lstm(symbol)

        if model is None:
            return {"error": "Model not trained. Call /train first."}

        data = yf.download(symbol, period="2y")

        prices = data["Close"].dropna().values

        from sklearn.preprocessing import MinMaxScaler
        scaler = MinMaxScaler()
        scaler.fit(prices.reshape(-1, 1))

        preds = predict_lstm(model, scaler, prices)

        return {
            "symbol": symbol,
            "last_price": float(prices[-1]),
            "predictions": preds
        }

    except Exception as e:
        return {"error": str(e)}