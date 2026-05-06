import yfinance as yf
import time

cache = {}

def get_data(symbol):
    now = time.time()

    if symbol in cache and now - cache[symbol]["time"] < 60:
        return cache[symbol]["data"]

    df = yf.download(symbol, period="1d", interval="1m")

    cache[symbol] = {
        "data": df,
        "time": now
    }

    return df