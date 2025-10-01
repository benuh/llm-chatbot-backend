"""Model information API endpoints"""

from fastapi import APIRouter, Depends
from typing import Dict, Any
from app.services.llm_service import LLMService
from app.core.dependencies import get_llm_service

router = APIRouter(prefix="/models", tags=["models"])


@router.get("", response_model=Dict[str, Dict[str, Any]])
async def get_available_models(
    llm_service: LLMService = Depends(get_llm_service)
):
    """Get all available models organized by provider"""
    return llm_service.get_available_models()
