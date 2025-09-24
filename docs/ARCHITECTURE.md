# System Architecture & Design

This document explains how the LLM Chatbot Backend actually works under the hood.

## Why This Architecture?

I built this system after working on an overly complex MiniGPT project that tried to do everything - training, local inference, web UI, and more. This backend focuses on one thing: providing a clean API to high-quality LLM models without the headache of managing infrastructure.

## Core Design Principles

**Simplicity First**: Each file has a clear purpose. No over-engineering.

**Provider Abstraction**: OpenAI-compatible interface means adding new providers is straightforward.

**Conversation Context**: Maintains chat history automatically so you don't lose context mid-conversation.

**Fail Gracefully**: If one provider is down, you can switch to another without changing your client code.

## System Components

### 1. FastAPI Application (`main.py`)

The entry point that handles HTTP requests. FastAPI was chosen because:
- Automatic API documentation (visit /docs when running)
- Built-in request validation
- Async support for handling multiple conversations
- Type hints everywhere for better debugging

### 2. LLM Client (`llm_client.py`)

This is where the magic happens. It:
- Creates OpenAI-compatible clients for different providers
- Translates our internal conversation format to what each provider expects
- Handles API errors and rate limiting
- Supports switching models on the fly

The key insight: all modern LLM APIs follow OpenAI's format, so we can treat them uniformly.

### 3. Conversation Manager (`conversation_manager.py`)

Keeps track of what you've said and what the AI responded with.

**Current Implementation**: In-memory storage (lost when server restarts)
**Production Upgrade**: Would use Redis or PostgreSQL

Why separate this from the LLM client? Because conversation logic and AI inference are different concerns. You might want to implement features like:
- Conversation summarization
- Export to different formats
- User authentication and conversation ownership

### 4. Data Models (`models.py`)

Pydantic models that define exactly what data looks like. This prevents bugs where you accidentally send the wrong fields to an API.

### 5. Configuration (`config.py`)

All the model definitions and API endpoints in one place. Want to add a new model? Just edit the AVAILABLE_MODELS dictionary.

## Data Flow

Here's what happens when you send a message:

1. **Request comes in** to `/chat` endpoint
2. **Validation**: FastAPI checks the request matches our ChatRequest model
3. **Conversation Lookup**: Get existing conversation or create new one
4. **Message Storage**: Add your message to conversation history
5. **AI Call**: LLM Client sends conversation context to chosen provider
6. **Response Storage**: Save AI response to conversation
7. **Return**: Send formatted response back to client

## Provider Integration

### OpenRouter
- **Base URL**: https://openrouter.ai/api/v1
- **Auth**: Bearer token
- **Models**: Multiple free options with `:free` suffix
- **Rate Limits**: 50 requests/day free, 1000/day with credit

### Groq
- **Base URL**: https://api.groq.com/openai/v1
- **Auth**: Bearer token
- **Models**: Focused on ultra-fast inference
- **Rate Limits**: Generous free tier

Adding a new provider is straightforward:
1. Add to `API_BASES` in config.py
2. Add models to `AVAILABLE_MODELS`
3. Update client initialization in `llm_client.py`

## Error Handling Strategy

**Network Issues**: Retry with backoff, then fail gracefully
**API Errors**: Return helpful error messages, don't crash
**Invalid Requests**: Let FastAPI handle validation errors
**Missing API Keys**: Fail fast with clear instructions

## Performance Considerations

**Memory Usage**: Conversations stored in RAM. For production, use Redis with expiration.

**Concurrent Requests**: FastAPI handles multiple conversations simultaneously.

**Response Time**:
- OpenRouter: ~2-5 seconds
- Groq: ~0.5-2 seconds (LPU acceleration)

**Rate Limiting**: Built into provider clients, respects their limits.

## Security Notes

**API Keys**: Stored in environment variables, never logged
**CORS**: Currently allows all origins (development setting)
**Input Validation**: Pydantic models prevent injection attacks
**No Authentication**: This is a backend service, authentication should be added at the gateway level

## Deployment Architecture

### Development
```
[Your Terminal] → [Python Process] → [Provider APIs]
```

### Production Options
```
[Load Balancer] → [Multiple App Instances] → [Redis] → [Provider APIs]
                                        ↘ [Database]
```

## Monitoring & Observability

**Logs**: Console output shows request/response info
**Health Check**: GET / returns system status
**Model Status**: GET /models shows what's available
**Interactive Docs**: /docs endpoint for testing

## Future Improvements

**Database Integration**: Replace in-memory conversation storage
**Caching**: Cache responses for identical questions
**Streaming**: Support real-time response streaming
**Authentication**: Add user management and API keys
**Metrics**: Track usage patterns and model performance
**Rate Limiting**: Implement custom rate limits per user

## Common Issues & Solutions

**Port Already in Use**: Use different port with `--port 8001`
**API Key Issues**: Check .env file and provider dashboards
**Model Not Available**: Some free models have usage caps
**Slow Responses**: Switch to Groq for faster inference

This architecture prioritizes maintainability and clarity over premature optimization. It's designed to be understandable by any developer and extensible as needs grow.