from fastapi import APIRouter, Query
import yfinance as yf
import json

# ✅ cache layer
from backend.core.cache import get_cache, set_cache

router = APIRouter()

@router.get("/multi")
def multi_stock(
    symbols: str = Query(..., description="Comma separated symbols e.g. AAPL,MSFT")
):
    try:
        # ---------------- CLEAN INPUT ----------------
        symbols_list = [s.strip().upper() for s in symbols.split(",") if s.strip()]

        if not symbols_list:
            return {"error": "No valid symbols provided"}

        cache_key = f"multi:{','.join(symbols_list)}"

        # ---------------- CACHE CHECK ----------------
        cached = get_cache(cache_key)
        if cached:
            return json.loads(cached)

        # ---------------- BULK FETCH ----------------
        data = yf.download(
            tickers=" ".join(symbols_list),
            period="5d",
            interval="1d",
            group_by="ticker",
            threads=True
        )

        result = []

        # ---------------- PROCESS DATA ----------------
        for symbol in symbols_list:
            try:
                stock_data = data[symbol] if len(symbols_list) > 1 else data

                if stock_data.empty:
                    continue

                close = stock_data["Close"]

                last_price = float(close.iloc[-1])
                prev_price = float(close.iloc[-2]) if len(close) > 1 else last_price

                change = last_price - prev_price
                change_percent = (change / prev_price) * 100 if prev_price != 0 else 0

                result.append({
                    "symbol": symbol,
                    "price": round(last_price, 2),
                    "change": round(change, 2),
                    "change_percent": round(change_percent, 2)
                })

            except Exception:
                continue

        response = {"stocks": result}

        # ---------------- CACHE SAVE ----------------
        set_cache(cache_key, json.dumps(response), expire=30)

        return response

    except Exception as e:
        return {"error": str(e)}