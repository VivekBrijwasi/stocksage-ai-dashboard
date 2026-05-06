from fastapi import APIRouter
from backend.core.db import conn, cursor
import yfinance as yf

router = APIRouter()

# -------- BUY STOCK --------
@router.post("/buy/{symbol}")
def buy(symbol: str, quantity: int):
    data = yf.download(symbol, period="1d")

    price = float(data["Close"].iloc[-1])

    cursor.execute(
        "INSERT INTO portfolio (symbol, quantity, buy_price) VALUES (?, ?, ?)",
        (symbol.upper(), quantity, price)
    )
    conn.commit()

    return {
        "message": "Stock bought",
        "symbol": symbol,
        "price": price
    }


# -------- VIEW PORTFOLIO --------
@router.get("/portfolio")
def view_portfolio():
    cursor.execute("SELECT * FROM portfolio")
    rows = cursor.fetchall()

    result = []

    for row in rows:
        _, symbol, qty, buy_price = row

        data = yf.download(symbol, period="1d")
        current_price = float(data["Close"].iloc[-1])

        profit = (current_price - buy_price) * qty

        result.append({
            "symbol": symbol,
            "quantity": qty,
            "buy_price": buy_price,
            "current_price": current_price,
            "profit": round(profit, 2)
        })

    return {"portfolio": result}