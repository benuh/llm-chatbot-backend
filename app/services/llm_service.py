import openai
from typing import List, Dict, Any, Optional
from app.core.config import settings, AVAILABLE_MODELS, API_BASES
from app.core.exceptions import (
    ProviderNotConfiguredError,
    ModelNotAvailableError,
    LLMProviderError
)
from app.schemas.chat import ChatMessage


class LLMService:
    """Service for managing LLM provider clients and chat completions"""

    def __init__(self):
        self.clients = {}
        self._initialize_clients()

    def _initialize_clients(self):
        """Initialize OpenAI-compatible clients for different providers"""
        if settings.openrouter_api_key:
            self.clients["openrouter"] = openai.OpenAI(
                api_key=settings.openrouter_api_key,
                base_url=API_BASES["openrouter"]
            )

        if settings.groq_api_key:
            self.clients["groq"] = openai.OpenAI(
                api_key=settings.groq_api_key,
                base_url=API_BASES["groq"]
            )

    def get_available_models(self) -> Dict[str, Dict[str, Any]]:
        """Get all available models organized by provider"""
        available = {}
        for provider, client in self.clients.items():
            if provider in AVAILABLE_MODELS:
                available[provider] = AVAILABLE_MODELS[provider]
        return available

    def _prepare_messages(
        self,
        conversation_history: List[ChatMessage],
        system_prompt: Optional[str] = None
    ) -> List[Dict[str, str]]:
        """Convert conversation history to OpenAI format"""
        messages = []

        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})

        for msg in conversation_history:
            messages.append({
                "role": msg.role,
                "content": msg.content
            })

        return messages

    async def chat_completion(
        self,
        provider: str,
        model_name: str,
        conversation_history: List[ChatMessage],
        system_prompt: Optional[str] = None,
        max_tokens: int = 1024,
        temperature: float = 0.7
    ) -> str:
        """Send chat completion request to specified provider"""

        if provider not in self.clients:
            raise ProviderNotConfiguredError(provider)

        if provider not in AVAILABLE_MODELS or model_name not in AVAILABLE_MODELS[provider]:
            raise ModelNotAvailableError(provider, model_name)

        client = self.clients[provider]
        model_config = AVAILABLE_MODELS[provider][model_name]

        messages = self._prepare_messages(conversation_history, system_prompt)

        try:
            response = client.chat.completions.create(
                model=model_config["model_id"],
                messages=messages,
                max_tokens=max_tokens,
                temperature=temperature
            )

            return response.choices[0].message.content

        except Exception as e:
            raise LLMProviderError(provider, str(e))

    def get_model_info(self, provider: str, model_name: str) -> Optional[Dict[str, Any]]:
        """Get information about a specific model"""
        if provider in AVAILABLE_MODELS and model_name in AVAILABLE_MODELS[provider]:
            model_info = AVAILABLE_MODELS[provider][model_name].copy()
            model_info["provider"] = provider
            return model_info
        return None
