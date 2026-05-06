import os
import json
import joblib
from datetime import datetime

MODEL_DIR = "backend/saved_models"
REGISTRY_FILE = f"{MODEL_DIR}/registry.json"

# Ensure directory exists
os.makedirs(MODEL_DIR, exist_ok=True)


def _load_registry():
    if not os.path.exists(REGISTRY_FILE):
        return {}

    with open(REGISTRY_FILE, "r") as f:
        return json.load(f)


def _save_registry(registry):
    with open(REGISTRY_FILE, "w") as f:
        json.dump(registry, f, indent=4)


def register_model(model, model_name, metrics, symbol):
    """
    Save model + register metadata
    """

    registry = _load_registry()

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    version = f"{model_name}_{timestamp}"

    model_path = f"{MODEL_DIR}/{version}.pkl"

    # Save model
    joblib.dump(model, model_path)

    # Save metadata
    registry[version] = {
        "model_name": model_name,
        "symbol": symbol,
        "metrics": metrics,
        "path": model_path,
        "created_at": timestamp
    }

    _save_registry(registry)

    return version


def get_best_model(symbol=None):
    """
    Return best model based on R² score
    """

    registry = _load_registry()

    best_model = None
    best_score = float("-inf")

    for version, meta in registry.items():

        if symbol and meta["symbol"] != symbol:
            continue

        score = meta["metrics"].get("r2", 0)

        if score > best_score:
            best_score = score
            best_model = meta

    if not best_model:
        raise Exception("No trained model found")

    model = joblib.load(best_model["path"])

    return model, best_model


def list_models():
    """
    Return all registered models
    """
    return _load_registry()