from fastapi import APIRouter

from src.ai import services as ai_services

ai_router = APIRouter(prefix="/ai", tags=["AI Services"])


@ai_router.post("/scoring")
def score(prompt: str):
    return ai_services.score(prompt=prompt)
