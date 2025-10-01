from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Dict, Any
import uuid
from datetime import datetime

from models import ChatRequest, ChatResponse, ChatMessage, ModelInfo
from llm_client import LLMClient
from conversation_manager import ConversationManager
from config import AVAILABLE_MODELS

app = FastAPI(title="LLM Chatbot Backend", version="1.0.0")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify allowed origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize global instances
llm_client = LLMClient()
conversation_manager = ConversationManager()

@app.get("/")
async def root():
    return {"message": "LLM Chatbot Backend API", "version": "1.0.0"}

@app.get("/models", response_model=Dict[str, Dict[str, Any]])
async def get_available_models():
    """Get all available models organized by provider"""
    return llm_client.get_available_models()

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """Send a chat message and get AI response"""
    try:
        # Create conversation if not provided
        conversation_id = request.conversation_id or conversation_manager.create_conversation()

        # Add user message to conversation
        user_message = ChatMessage(role="user", content=request.message)
        conversation_manager.add_message(conversation_id, user_message)

        # Get conversation history
        history = conversation_manager.get_recent_messages(conversation_id, limit=20)

        # Get AI response
        ai_response = await llm_client.chat_completion(
            provider=request.model_provider,
            model_name=request.model_name,
            conversation_history=history,
            system_prompt=request.system_prompt
        )

        # Add AI response to conversation
        ai_message = ChatMessage(role="assistant", content=ai_response)
        conversation_manager.add_message(conversation_id, ai_message)

        # Get model info for response
        model_info = llm_client.get_model_info(request.model_provider, request.model_name)
        model_used = f"{request.model_provider}/{request.model_name}"
        if model_info:
            model_used = f"{model_info['name']} ({request.model_provider})"

        return ChatResponse(
            message=ai_response,
            model_used=model_used,
            conversation_id=conversation_id
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/conversation/{conversation_id}")
async def get_conversation(conversation_id: str):
    """Get conversation history"""
    conversation = conversation_manager.get_conversation(conversation_id)
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return conversation

@app.get("/conversations")
async def list_conversations():
    """List all conversations"""
    return {"conversations": conversation_manager.list_conversations()}

@app.post("/conversation")
async def create_conversation():
    """Create a new conversation"""
    conversation_id = conversation_manager.create_conversation()
    return {"conversation_id": conversation_id}

@app.delete("/conversation/{conversation_id}")
async def delete_conversation(conversation_id: str):
    """Delete a conversation"""
    success = conversation_manager.delete_conversation(conversation_id)
    if not success:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return {"message": "Conversation deleted successfully"}

@app.post("/test-chat")
async def test_chat(message: str = "Hello! How are you?", provider: str = "openrouter", model: str = "deepseek-chat"):
    """Test endpoint for quick chatbot testing"""
    try:
        request = ChatRequest(
            message=message,
            model_provider=provider,
            model_name=model,
            system_prompt="You are a helpful AI assistant. Respond concisely and helpfully."
        )
        return await chat(request)
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)