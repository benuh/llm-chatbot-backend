# Project Structure

This document explains the new organized structure of the LLM Chatbot Backend.

## Directory Structure

```
llm-chatbot-backend/
├── app/                          # Main application package
│   ├── __init__.py
│   ├── main.py                   # FastAPI app factory and setup
│   │
│   ├── api/                      # API layer
│   │   ├── __init__.py
│   │   ├── router.py             # Main router combining all routes
│   │   └── routes/               # Individual route modules
│   │       ├── __init__.py
│   │       ├── chat.py           # Chat endpoints
│   │       ├── conversations.py  # Conversation management
│   │       └── models.py         # Model information
│   │
│   ├── core/                     # Core configuration and utilities
│   │   ├── __init__.py
│   │   ├── config.py             # Settings and configuration
│   │   ├── dependencies.py       # Dependency injection
│   │   └── exceptions.py         # Custom exceptions
│   │
│   ├── schemas/                  # Pydantic models (request/response)
│   │   ├── __init__.py
│   │   ├── chat.py               # Chat-related schemas
│   │   ├── conversation.py       # Conversation schemas
│   │   └── model.py              # Model info schemas
│   │
│   ├── services/                 # Business logic layer
│   │   ├── __init__.py
│   │   ├── llm_service.py        # LLM provider management
│   │   └── conversation_service.py  # Conversation management
│   │
│   ├── middleware/               # Custom middleware
│   │   ├── __init__.py
│   │   └── error_handler.py      # Global error handling
│   │
│   └── db/                       # Database layer (future expansion)
│       └── __init__.py
│
├── legacy/                       # Old flat-file structure (for reference)
│   ├── main.py
│   ├── models.py
│   ├── llm_client.py
│   ├── conversation_manager.py
│   └── config.py
│
├── main.py                       # Application entry point
├── chat_client.py                # Interactive CLI client
├── test_api.py                   # API tests
├── requirements.txt
├── .env
└── README.md
```

## Architecture Layers

### 1. **API Layer** (`app/api/`)
- Handles HTTP requests/responses
- Route definitions and endpoint logic
- Uses dependency injection for services
- Organized by domain (chat, conversations, models)

### 2. **Service Layer** (`app/services/`)
- Contains business logic
- Manages interactions with external APIs (OpenRouter, Groq)
- Handles conversation state
- Independent of HTTP/framework concerns

### 3. **Schema Layer** (`app/schemas/`)
- Pydantic models for validation
- Request/response models
- Data transfer objects (DTOs)
- Type safety and documentation

### 4. **Core Layer** (`app/core/`)
- Application configuration
- Dependency injection setup
- Custom exceptions
- Shared utilities

### 5. **Middleware Layer** (`app/middleware/`)
- Request/response processing
- Error handling
- Logging (future)
- Authentication (future)

### 6. **Database Layer** (`app/db/`)
- Database models (future)
- Repository patterns (future)
- Currently uses in-memory storage

## Key Design Patterns

### 1. **Application Factory Pattern**
- `create_application()` function in `app/main.py`
- Better testability and configuration management
- Allows multiple app instances with different configs

### 2. **Dependency Injection**
- Services injected via FastAPI's `Depends()`
- Singleton services with `@lru_cache()`
- Easy to mock for testing

### 3. **Repository Pattern** (Ready for expansion)
- Service layer abstracts data access
- Easy to swap in-memory storage with database
- `ConversationService` ready for database backend

### 4. **Custom Exception Hierarchy**
- Base `LLMChatbotException`
- Specific exceptions for different error cases
- Centralized error handling in middleware

### 5. **Router Composition**
- Routes organized by domain
- Main router combines all sub-routers
- Easy to add new route modules

## Benefits of This Structure

### 1. **Separation of Concerns**
- Each layer has a single responsibility
- Business logic separated from HTTP handling
- Easy to understand and maintain

### 2. **Testability**
- Services can be tested independently
- Dependency injection makes mocking easy
- Application factory allows test configurations

### 3. **Scalability**
- Easy to add new features
- Clear place for new code
- Ready for database integration

### 4. **Maintainability**
- Code organized by domain and function
- Consistent patterns throughout
- Easy to find and modify code

### 5. **Future Expansion Ready**
- Database layer prepared
- Authentication can be added to middleware
- Rate limiting ready in config
- Logging structure in place

## Running the Application

### Development mode:
```bash
python main.py
```

### Production mode:
```bash
uvicorn main:app --host 0.0.0.0 --port 8000
```

### With custom settings:
```bash
# Edit .env file
DEBUG=true
HOST=localhost
PORT=8080

python main.py
```

## Adding New Features

### Adding a new endpoint:
1. Create schema in `app/schemas/`
2. Add business logic in `app/services/`
3. Create route in `app/api/routes/`
4. Include route in `app/api/router.py`

### Adding a new LLM provider:
1. Add configuration to `app/core/config.py`
2. Update `LLMService._initialize_clients()`
3. Add provider to `AVAILABLE_MODELS`

### Adding database support:
1. Create models in `app/db/models.py`
2. Create repository in `app/db/repositories/`
3. Update services to use repositories
4. Add database dependency in `app/core/dependencies.py`

## Migration from Legacy

The old flat structure has been reorganized:

| Old File | New Location | Changes |
|----------|-------------|---------|
| `main.py` | `app/main.py` | Application factory pattern |
| `models.py` | `app/schemas/*.py` | Split by domain |
| `llm_client.py` | `app/services/llm_service.py` | Service pattern |
| `conversation_manager.py` | `app/services/conversation_service.py` | Service pattern |
| `config.py` | `app/core/config.py` | Enhanced settings |

All old files are preserved in `legacy/` for reference.
