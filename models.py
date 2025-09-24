from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime

class ChatMessage(BaseModel):
    role: str  # "user", "assistant", "system"
    content: str
    timestamp: datetime = datetime.now()

class ChatRequest(BaseModel):
    message: str
    model_provider: str = "openrouter"  # "openrouter", "groq"
    model_name: str = "deepseek-chat"
    conversation_id: Optional[str] = None
    system_prompt: Optional[str] = None

class ChatResponse(BaseModel):
    message: str
    model_used: str
    conversation_id: str
    timestamp: datetime = datetime.now()

class ModelInfo(BaseModel):
    model_id: str
    name: str
    description: str
    context_window: int
    free: bool
    provider: str

class ConversationHistory(BaseModel):
    conversation_id: str
    messages: List[ChatMessage]
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()