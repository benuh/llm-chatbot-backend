from pydantic import BaseModel, Field
from typing import List
from datetime import datetime
from .chat import ChatMessage


class ConversationHistory(BaseModel):
    """Represents a complete conversation with all messages"""
    conversation_id: str = Field(..., description="Unique conversation identifier")
    messages: List[ChatMessage] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)


class ConversationListResponse(BaseModel):
    """Response model for listing conversations"""
    conversations: List[str] = Field(..., description="List of conversation IDs")


class ConversationCreateResponse(BaseModel):
    """Response model for creating a conversation"""
    conversation_id: str = Field(..., description="Newly created conversation ID")


class ConversationDeleteResponse(BaseModel):
    """Response model for deleting a conversation"""
    message: str = Field(..., description="Success message")
