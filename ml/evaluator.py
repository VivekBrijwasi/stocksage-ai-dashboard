from sklearn.metrics import mean_squared_error, r2_score

def evaluate(model, X, y):
    preds = model.predict(X)

    return {
        "mse": mean_squared_error(y, preds),
        "r2": r2_score(y, preds)
    }