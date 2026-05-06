from pydantic import BaseModel
from typing import List, Dict, Optional


# =========================
# TRAIN RESPONSE
# =========================
class TrainResponse(BaseModel):
    symbol: str
    best_model: str
    metrics: Dict[str, float]
    train_samples: int
    test_samples: int
    message: str


# =========================
# PREDICT RESPONSE
# =========================
class PredictResponse(BaseModel):
    symbol: str
    model_used: str
    horizon: int
    predictions: List[float]


# =========================
# STREAM RESPONSE
# =========================
class StreamResponse(BaseModel):
    symbol: str
    price: float
    timestamp: str


# =========================
# MODEL LIST RESPONSE
# =========================
class ModelInfo(BaseModel):
    model_name: str
    symbol: str
    metrics: Dict[str, float]
    created_at: str


class ModelListResponse(BaseModel):
    models: List[ModelInfo]


# =========================
# HEALTH RESPONSE
# =========================
class HealthResponse(BaseModel):
    status: str


# =========================
# ERROR RESPONSE (OPTIONAL)
# =========================
class ErrorResponse(BaseModel):
    error: str
    detail: Optional[str] = None