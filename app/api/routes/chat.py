"""Chat-related API endpoints"""

from fastapi import APIRouter, Depends
from app.schemas.chat import ChatRequest, ChatResponse, ChatMessage
from app.services.llm_service import LLMService
from app.services.conversation_service import ConversationService
from app.core.dependencies import get_llm_service, get_conversation_service

router = APIRouter(prefix="/chat", tags=["chat"])


@router.post("", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    llm_service: LLMService = Depends(get_llm_service),
    conversation_service: ConversationService = Depends(get_conversation_service)
):
    """Send a chat message and get AI response"""
    # Create conversation if not provided
    conversation_id = request.conversation_id or conversation_service.create_conversation()

    # Add user message to conversation
    user_message = ChatMessage(role="user", content=request.message)
    conversation_service.add_message(conversation_id, user_message)

    # Get conversation history
    history = conversation_service.get_recent_messages(conversation_id, limit=20)

    # Get AI response
    ai_response = await llm_service.chat_completion(
        provider=request.model_provider,
        model_name=request.model_name,
        conversation_history=history,
        system_prompt=request.system_prompt
    )

    # Add AI response to conversation
    ai_message = ChatMessage(role="assistant", content=ai_response)
    conversation_service.add_message(conversation_id, ai_message)

    # Get model info for response
    model_info = llm_service.get_model_info(request.model_provider, request.model_name)
    model_used = f"{request.model_provider}/{request.model_name}"
    if model_info:
        model_used = f"{model_info['name']} ({request.model_provider})"

    return ChatResponse(
        message=ai_response,
        model_used=model_used,
        conversation_id=conversation_id
    )


@router.post("/test")
async def test_chat(
    message: str = "Hello! How are you?",
    provider: str = "openrouter",
    model: str = "deepseek-chat",
    llm_service: LLMService = Depends(get_llm_service),
    conversation_service: ConversationService = Depends(get_conversation_service)
):
    """Test endpoint for quick chatbot testing"""
    request = ChatRequest(
        message=message,
        model_provider=provider,
        model_name=model,
        system_prompt="You are a helpful AI assistant. Respond concisely and helpfully."
    )
    return await chat(request, llm_service, conversation_service)
