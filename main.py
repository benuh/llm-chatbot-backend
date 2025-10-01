"""Entry point for the LLM Chatbot Backend application"""

from app.main import app

# This allows running with `python main.py` or `uvicorn main:app`
if __name__ == "__main__":
    import uvicorn
    from app.core.config import settings

    uvicorn.run(
        "main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )
