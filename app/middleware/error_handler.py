"""Global error handling middleware"""

from fastapi import Request, status
from fastapi.responses import JSONResponse
from app.core.exceptions import LLMChatbotException
import logging

logger = logging.getLogger(__name__)


async def llm_chatbot_exception_handler(request: Request, exc: LLMChatbotException):
    """Handle custom LLM Chatbot exceptions"""
    logger.error(f"LLMChatbotException: {exc.message}", exc_info=True)
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": exc.__class__.__name__,
            "message": exc.message,
            "status_code": exc.status_code
        }
    )


async def general_exception_handler(request: Request, exc: Exception):
    """Handle all other exceptions"""
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": "InternalServerError",
            "message": "An unexpected error occurred",
            "status_code": 500
        }
    )
