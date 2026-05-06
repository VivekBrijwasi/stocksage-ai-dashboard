from backend.ml.models import get_models
from backend.ml.evaluator import evaluate
import joblib

def train_and_compare(X, y):

    models = get_models()
    results = {}

    best_model = None
    best_score = float("-inf")

    for name, model in models.items():
        model.fit(X, y)

        metrics = evaluate(model, X, y)
        results[name] = metrics

        if metrics["r2"] > best_score:
            best_score = metrics["r2"]
            best_model = name

        joblib.dump(model, f"backend/saved_models/{name}.pkl")

    return {
        "results": results,
        "best_model": best_model,
        "accuracy": best_score
    }