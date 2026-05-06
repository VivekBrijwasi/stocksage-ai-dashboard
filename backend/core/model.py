import numpy as np
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import LSTM, Dense
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error, mean_absolute_error
import os

MODEL_PATH = "backend/models"
os.makedirs(MODEL_PATH, exist_ok=True)


def create_dataset(data, time_step=60):
    X, y = [], []
    for i in range(len(data) - time_step):
        X.append(data[i:i+time_step])
        y.append(data[i+time_step])
    return np.array(X), np.array(y)


def train_lstm(symbol, prices):
    scaler = MinMaxScaler()
    scaled_data = scaler.fit_transform(prices.reshape(-1, 1))

    X, y = create_dataset(scaled_data)

    X = X.reshape(X.shape[0], X.shape[1], 1)

    # -------- TRAIN/VALIDATION SPLIT --------
    split = int(0.8 * len(X))
    X_train, X_val = X[:split], X[split:]
    y_train, y_val = y[:split], y[split:]

    model = Sequential([
        LSTM(50, return_sequences=True, input_shape=(X.shape[1], 1)),
        LSTM(50),
        Dense(1)
    ])

    model.compile(optimizer='adam', loss='mean_squared_error')

    model.fit(X_train, y_train, epochs=5, batch_size=32, verbose=0)

    # -------- VALIDATION --------
    preds = model.predict(X_val, verbose=0)

    # inverse scale
    y_val_inv = scaler.inverse_transform(y_val)
    preds_inv = scaler.inverse_transform(preds)

    rmse = np.sqrt(mean_squared_error(y_val_inv, preds_inv))
    mae = mean_absolute_error(y_val_inv, preds_inv)

    # -------- SAVE MODEL --------
    model.save(f"{MODEL_PATH}/{symbol}.h5")

    return model, scaler, {
        "rmse": float(rmse),
        "mae": float(mae)
    }


def load_lstm(symbol):
    path = f"{MODEL_PATH}/{symbol}.h5"
    if os.path.exists(path):
        return load_model(path)
    return None


def predict_lstm(model, scaler, prices, steps=10):
    data = scaler.transform(prices.reshape(-1, 1))

    last_seq = data[-60:]
    preds = []

    for _ in range(steps):
        x = last_seq.reshape(1, 60, 1)
        pred = model.predict(x, verbose=0)
        preds.append(pred[0][0])
        last_seq = np.append(last_seq[1:], pred, axis=0)

    preds = scaler.inverse_transform(np.array(preds).reshape(-1, 1))
    return preds.flatten().tolist()