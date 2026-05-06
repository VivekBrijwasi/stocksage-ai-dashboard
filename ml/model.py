from sklearn.linear_model import Ridge
from sklearn.ensemble import GradientBoostingRegressor

def get_models():
    return {
        "ridge": Ridge(),
        "gboost": GradientBoostingRegressor()
    }