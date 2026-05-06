from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# ✅ Import all API modules
from backend.api import (
    train,
    predict,
    websocket,
    metrics,
    signals,
    multi,
    portfolio
)

# ---------------- CREATE APP ----------------
app = FastAPI(
    title="StockSage API",
    version="6.0.0",
    description="AI-powered stock prediction, trading signals & portfolio tracking"
)

# ---------------- CORS ----------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ⚠️ restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------- ROUTES ----------------
app.include_router(train.router, tags=["Training"])
app.include_router(predict.router, tags=["Prediction"])
app.include_router(websocket.router, tags=["WebSocket"])
app.include_router(metrics.router, tags=["Metrics"])
app.include_router(signals.router, tags=["Signals"])
app.include_router(multi.router, tags=["Multi-Stock"])
app.include_router(portfolio.router, tags=["Portfolio"])

# ---------------- ROOT ----------------
@app.get("/")
def home():
    return {
        "message": "🚀 StockSage API Running",
        "version": "6.0.0",
        "features": [
            "LSTM Prediction",
            "Model Metrics (RMSE, MAE)",
            "Buy/Sell Signals",
            "Multi-Stock Dashboard",
            "Portfolio Tracking",
            "WebSocket Live Prices"
        ]
    }

# ---------------- HEALTH CHECK ----------------
@app.get("/health")
def health():
    return {
        "status": "ok"
    }

# ---------------- SYSTEM INFO ----------------
@app.get("/info")
def info():
    return {
        "app": "StockSage",
        "version": "6.0.0",
        "author": "Vivek",
        "status": "Production Ready"
    }