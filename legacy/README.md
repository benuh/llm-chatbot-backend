# Legacy Files

This directory contains the original flat-file structure of the application.

These files have been refactored into the new `app/` directory structure with improved organization:

- `main.py` → `app/main.py` (refactored with application factory pattern)
- `models.py` → `app/schemas/` (split into chat.py, conversation.py, model.py)
- `llm_client.py` → `app/services/llm_service.py`
- `conversation_manager.py` → `app/services/conversation_service.py`
- `config.py` → `app/core/config.py` (enhanced with more settings)

## Why these files are preserved

These files are kept for reference during the transition period. Once you've verified the new structure works correctly, you can safely delete this directory.

## Testing the new structure

Run the application with:
```bash
python main.py
```

Or with uvicorn:
```bash
uvicorn main:app --reload
```
