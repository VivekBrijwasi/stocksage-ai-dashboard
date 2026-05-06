from fastapi import APIRouter
import yfinance as yf

router = APIRouter()

@router.get("/signal/{symbol}")
def get_signal(symbol: str):
    try:
        symbol = symbol.upper()

        # -------- FETCH DATA --------
        data = yf.download(symbol, period="60d", interval="1d")

        # -------- VALIDATION --------
        if data is None or data.empty:
            return {"error": "Invalid symbol or no data"}

        # -------- EXTRACT CLOSE SAFELY --------
        if "Close" not in data:
            return {"error": "Close price not found"}

        close = data["Close"].dropna()

        if len(close) < 20:
            return {"error": "Not enough data"}

        # -------- MOVING AVERAGES --------
        ma_short = close.rolling(window=5).mean().iloc[-1]
        ma_long = close.rolling(window=20).mean().iloc[-1]

        # -------- FORCE FLOAT (IMPORTANT FIX) --------
        ma_short = float(ma_short)
        ma_long = float(ma_long)

        # -------- SIGNAL LOGIC --------
        if ma_short > ma_long:
            signal = "BUY"
        elif ma_short < ma_long:
            signal = "SELL"
        else:
            signal = "HOLD"

        return {
            "symbol": symbol,
            "signal": signal,
            "ma_short": round(ma_short, 2),
            "ma_long": round(ma_long, 2)
        }

    except Exception as e:
        return {"error": str(e)}