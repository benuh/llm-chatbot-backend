"""Main API router that combines all route modules"""

from fastapi import APIRouter
from app.api.routes import chat, conversations, models

api_router = APIRouter()

# Include all route modules
api_router.include_router(chat.router)
api_router.include_router(conversations.router)
api_router.include_router(models.router)
