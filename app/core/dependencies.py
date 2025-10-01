"""Dependency injection for FastAPI routes"""

from functools import lru_cache
from app.services.llm_service import LLMService
from app.services.conversation_service import ConversationService


# Singleton instances with caching
@lru_cache()
def get_llm_service() -> LLMService:
    """Get or create LLM service instance"""
    return LLMService()


@lru_cache()
def get_conversation_service() -> ConversationService:
    """Get or create conversation service instance"""
    return ConversationService()
