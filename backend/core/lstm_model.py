import numpy as np
import os

from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import LSTM, Dense
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error

from backend.core.config import SEQ_LENGTH, EPOCHS, BATCH_SIZE, MODEL_DIR


class LSTMModel:
    def __init__(self):
        self.model = None
        self.scaler = MinMaxScaler()

    def prepare_data(self, data):
        scaled = self.scaler.fit_transform(data.reshape(-1, 1))

        X, y = [], []
        for i in range(SEQ_LENGTH, len(scaled)):
            X.append(scaled[i - SEQ_LENGTH:i])
            y.append(scaled[i])

        return np.array(X), np.array(y)

    def build_model(self, input_shape):
        model = Sequential([
            LSTM(50, return_sequences=True, input_shape=input_shape),
            LSTM(50),
            Dense(1)
        ])
        model.compile(optimizer="adam", loss="mse")
        return model

    def train(self, data, symbol):
        X, y = self.prepare_data(data)

        split = int(0.8 * len(X))
        X_train, X_val = X[:split], X[split:]
        y_train, y_val = y[:split], y[split:]

        self.model = self.build_model((X.shape[1], 1))

        self.model.fit(
            X_train, y_train,
            epochs=EPOCHS,
            batch_size=BATCH_SIZE,
            validation_data=(X_val, y_val),
            verbose=0
        )

        # ✅ Accuracy (RMSE)
        preds = self.model.predict(X_val, verbose=0)
        rmse = np.sqrt(mean_squared_error(y_val, preds))

        # ✅ Save model
        if not os.path.exists(MODEL_DIR):
            os.makedirs(MODEL_DIR)

        path = f"{MODEL_DIR}/{symbol}.h5"
        self.model.save(path)

        return rmse

    def load(self, symbol):
        path = f"{MODEL_DIR}/{symbol}.h5"
        if os.path.exists(path):
            self.model = load_model(path)
            return True
        return False

    def predict(self, data, future_steps=10):
        scaled = self.scaler.transform(data.reshape(-1, 1))

        seq = scaled[-SEQ_LENGTH:]
        preds = []

        for _ in range(future_steps):
            p = self.model.predict(seq.reshape(1, SEQ_LENGTH, 1), verbose=0)
            preds.append(p[0][0])
            seq = np.append(seq[1:], p, axis=0)

        return self.scaler.inverse_transform(
            np.array(preds).reshape(-1, 1)
        ).flatten()