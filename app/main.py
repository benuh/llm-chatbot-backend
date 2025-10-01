"""Main FastAPI application with clean architecture"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.exceptions import LLMChatbotException
from app.middleware.error_handler import (
    llm_chatbot_exception_handler,
    general_exception_handler
)
from app.api.router import api_router


def create_application() -> FastAPI:
    """Application factory pattern for better testability"""
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        debug=settings.debug
    )

    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Register exception handlers
    app.add_exception_handler(LLMChatbotException, llm_chatbot_exception_handler)
    app.add_exception_handler(Exception, general_exception_handler)

    # Include API router
    app.include_router(api_router)

    # Root endpoint
    @app.get("/")
    async def root():
        return {
            "message": f"{settings.app_name} API",
            "version": settings.app_version,
            "status": "running"
        }

    # Health check endpoint
    @app.get("/health")
    async def health_check():
        return {"status": "healthy"}

    return app


app = create_application()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )
