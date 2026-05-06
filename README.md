# 📈 StockSage — AI Stock Dashboard

An AI-powered stock analysis platform with real-time updates, LSTM predictions, and portfolio tracking.

## 🚀 Features

- 📊 LSTM-based stock prediction
- 📈 Buy/Sell signal engine
- 💼 Portfolio tracking system
- ⚡ WebSocket live price updates
- 📊 Multi-stock dashboard
- 🧠 ML metrics (RMSE, MAE)
- 🌙 Dark/Light UI

## 🛠 Tech Stack

- Backend: FastAPI
- ML: TensorFlow (LSTM)
- Database: SQLite
- Frontend: HTML, JS, Chart.js
- Data: Yahoo Finance API

## ▶️ Run Locally

```bash
pip install -r requirements.txt
python -m uvicorn backend.main:app --reload

Frontend:
Open:
http://localhost:5500/frontend/dashboard.html


