from pydantic import BaseModel, Field
from typing import Dict, Any


class ModelInfo(BaseModel):
    """Information about a specific model"""
    model_id: str = Field(..., description="Full model identifier")
    name: str = Field(..., description="Human-readable model name")
    description: str = Field(..., description="Model description")
    context_window: int = Field(..., description="Maximum context window size")
    free: bool = Field(..., description="Whether model is free to use")
    provider: str = Field(..., description="Provider name")


class ModelsResponse(BaseModel):
    """Response model for available models endpoint"""
    models: Dict[str, Dict[str, Any]] = Field(
        ...,
        description="Available models organized by provider"
    )
