from fastapi import APIRouter
from backend.core.registry import metrics

router = APIRouter()

@router.get("/metrics")
def get_metrics():
    return metrics