"""Conversation management API endpoints"""

from fastapi import APIRouter, Depends
from app.schemas.conversation import (
    ConversationHistory,
    ConversationListResponse,
    ConversationCreateResponse,
    ConversationDeleteResponse
)
from app.services.conversation_service import ConversationService
from app.core.dependencies import get_conversation_service

router = APIRouter(prefix="/conversation", tags=["conversations"])


@router.get("/{conversation_id}", response_model=ConversationHistory)
async def get_conversation(
    conversation_id: str,
    conversation_service: ConversationService = Depends(get_conversation_service)
):
    """Get conversation history by ID"""
    return conversation_service.get_conversation(conversation_id)


@router.get("s", response_model=ConversationListResponse)
async def list_conversations(
    conversation_service: ConversationService = Depends(get_conversation_service)
):
    """List all conversation IDs"""
    return ConversationListResponse(
        conversations=conversation_service.list_conversations()
    )


@router.post("", response_model=ConversationCreateResponse)
async def create_conversation(
    conversation_service: ConversationService = Depends(get_conversation_service)
):
    """Create a new conversation"""
    conversation_id = conversation_service.create_conversation()
    return ConversationCreateResponse(conversation_id=conversation_id)


@router.delete("/{conversation_id}", response_model=ConversationDeleteResponse)
async def delete_conversation(
    conversation_id: str,
    conversation_service: ConversationService = Depends(get_conversation_service)
):
    """Delete a conversation"""
    conversation_service.delete_conversation(conversation_id)
    return ConversationDeleteResponse(message="Conversation deleted successfully")
