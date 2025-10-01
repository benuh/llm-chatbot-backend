from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ChatMessage(BaseModel):
    """Represents a single chat message"""
    role: str = Field(..., description="Role: 'user', 'assistant', or 'system'")
    content: str = Field(..., description="Message content")
    timestamp: datetime = Field(default_factory=datetime.now)


class ChatRequest(BaseModel):
    """Request model for chat endpoint"""
    message: str = Field(..., description="User message")
    model_provider: str = Field(
        default="openrouter",
        description="LLM provider (openrouter, groq)"
    )
    model_name: str = Field(
        default="deepseek-chat",
        description="Model name/identifier"
    )
    conversation_id: Optional[str] = Field(
        default=None,
        description="Conversation ID for context (creates new if not provided)"
    )
    system_prompt: Optional[str] = Field(
        default=None,
        description="Optional system prompt to guide model behavior"
    )


class ChatResponse(BaseModel):
    """Response model for chat endpoint"""
    message: str = Field(..., description="AI assistant response")
    model_used: str = Field(..., description="Full model identifier used")
    conversation_id: str = Field(..., description="Conversation ID")
    timestamp: datetime = Field(default_factory=datetime.now)
