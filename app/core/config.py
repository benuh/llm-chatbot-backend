import os
from typing import Dict, List
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()


class Settings(BaseSettings):
    """Application settings and configuration"""

    # API Keys
    openrouter_api_key: str = os.getenv("OPENROUTER_API_KEY", "")
    groq_api_key: str = os.getenv("GROQ_API_KEY", "")
    huggingface_api_key: str = os.getenv("HUGGINGFACE_API_KEY", "")

    # Application settings
    app_name: str = "LLM Chatbot Backend"
    app_version: str = "1.0.0"
    debug: bool = os.getenv("DEBUG", "False").lower() == "true"

    # Server settings
    host: str = os.getenv("HOST", "0.0.0.0")
    port: int = int(os.getenv("PORT", "8000"))

    # CORS settings
    cors_origins: List[str] = os.getenv("CORS_ORIGINS", "*").split(",")

    # API rate limiting (future expansion)
    rate_limit_enabled: bool = False
    rate_limit_requests: int = 100
    rate_limit_window: int = 60  # seconds

    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()


# Available free models with their configurations
AVAILABLE_MODELS = {
    "openrouter": {
        "deepseek-chat": {
            "model_id": "deepseek/deepseek-chat",
            "name": "DeepSeek Chat",
            "description": "Excellent coding and reasoning capabilities",
            "context_window": 32768,
            "free": True
        },
        "llama-3.3-70b": {
            "model_id": "meta-llama/llama-3.3-70b-instruct:free",
            "name": "Llama 3.3 70B",
            "description": "High performance general purpose model",
            "context_window": 131072,
            "free": True
        },
        "gemma-2-9b": {
            "model_id": "google/gemma-2-9b-it:free",
            "name": "Gemma 2 9B",
            "description": "Google's efficient conversational model",
            "context_window": 8192,
            "free": True
        }
    },
    "groq": {
        "llama-3.3-70b": {
            "model_id": "llama-3.3-70b-versatile",
            "name": "Llama 3.3 70B (Groq)",
            "description": "Ultra-fast inference with Groq's LPU",
            "context_window": 131072,
            "free": True
        },
        "mixtral-8x7b": {
            "model_id": "mixtral-8x7b-32768",
            "name": "Mixtral 8x7B",
            "description": "Mixture of experts model, great for complex tasks",
            "context_window": 32768,
            "free": True
        }
    }
}


# Base URLs for different providers
API_BASES = {
    "openrouter": "https://openrouter.ai/api/v1",
    "groq": "https://api.groq.com/openai/v1"
}
