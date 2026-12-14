from typing import Any
from fastapi import APIRouter
from app.core.config import settings
from app.llm.client import get_llm_client

router = APIRouter(tags=["Жүйе"])


@router.get("/health")
@router.get("/api/health")
async def health_check() -> dict[str, Any]:
    llm_client = get_llm_client()
    llm_status = await llm_client.status()
    return {
        "status": "ok",
        "environment": settings.ENVIRONMENT,
        "services": {
            "llm": llm_status,
        },
    }
