from fastapi import APIRouter

from src.ai.routers import ai_router

router_root = APIRouter(prefix="/api")
router_root.include_router(ai_router)
