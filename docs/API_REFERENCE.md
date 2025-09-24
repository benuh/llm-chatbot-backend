# API Reference

Complete reference for all endpoints in the LLM Chatbot Backend.

## Base URL

```
http://127.0.0.1:8001  # Local development
```

## Authentication

No authentication required for local development. API keys for LLM providers are configured server-side in the `.env` file.

## Endpoints

### System Endpoints

#### GET /
Health check and system information.

**Response:**
```json
{
  "message": "LLM Chatbot Backend API",
  "version": "1.0.0"
}
```

#### GET /docs
Interactive Swagger UI documentation. Visit in browser for testing endpoints.

---

### Model Endpoints

#### GET /models
Get all available models organized by provider.

**Response:**
```json
{
  "openrouter": {
    "deepseek-chat": {
      "model_id": "deepseek/deepseek-chat",
      "name": "DeepSeek Chat",
      "description": "Excellent coding and reasoning capabilities",
      "context_window": 32768,
      "free": true
    },
    "llama-3.3-70b": {
      "model_id": "meta-llama/llama-3.3-70b-instruct:free",
      "name": "Llama 3.3 70B",
      "description": "High performance general purpose model",
      "context_window": 131072,
      "free": true
    }
  },
  "groq": {
    "llama-3.3-70b": {
      "model_id": "llama-3.3-70b-versatile",
      "name": "Llama 3.3 70B (Groq)",
      "description": "Ultra-fast inference with Groq's LPU",
      "context_window": 131072,
      "free": true
    }
  }
}
```

---

### Chat Endpoints

#### POST /chat
Send a message and get AI response with full conversation context.

**Request Body:**
```json
{
  "message": "Hello! How are you?",
  "model_provider": "openrouter",
  "model_name": "deepseek-chat",
  "conversation_id": "optional-uuid-string",
  "system_prompt": "You are a helpful assistant."
}
```

**Request Parameters:**
- `message` (required): The user's message
- `model_provider` (optional): "openrouter" or "groq", defaults to "openrouter"
- `model_name` (optional): Model to use, defaults to "deepseek-chat"
- `conversation_id` (optional): UUID for existing conversation, creates new if not provided
- `system_prompt` (optional): Custom system prompt for this conversation

**Response:**
```json
{
  "message": "Hello! I'm doing well, thank you for asking. How can I help you today?",
  "model_used": "DeepSeek Chat (openrouter)",
  "conversation_id": "550e8400-e29b-41d4-a716-446655440000",
  "timestamp": "2025-01-15T10:30:45.123456"
}
```

**Error Response:**
```json
{
  "detail": "Provider openrouter not configured or available"
}
```

#### POST /test-chat
Quick test endpoint with minimal parameters.

**Query Parameters:**
- `message` (optional): Message to send, defaults to "Hello! How are you?"
- `provider` (optional): Provider to use, defaults to "openrouter"
- `model` (optional): Model to use, defaults to "deepseek-chat"

**Example:**
```bash
curl -X POST "http://127.0.0.1:8001/test-chat?message=Hello&provider=groq&model=llama-3.3-70b"
```

**Response:**
Same format as `/chat` endpoint.

---

### Conversation Management

#### POST /conversation
Create a new conversation.

**Response:**
```json
{
  "conversation_id": "550e8400-e29b-41d4-a716-446655440000"
}
```

#### GET /conversation/{conversation_id}
Get full conversation history by ID.

**Response:**
```json
{
  "conversation_id": "550e8400-e29b-41d4-a716-446655440000",
  "messages": [
    {
      "role": "user",
      "content": "Hello!",
      "timestamp": "2025-01-15T10:30:45.123456"
    },
    {
      "role": "assistant",
      "content": "Hello! How can I help you?",
      "timestamp": "2025-01-15T10:30:46.789012"
    }
  ],
  "created_at": "2025-01-15T10:30:45.123456",
  "updated_at": "2025-01-15T10:30:46.789012"
}
```

#### GET /conversations
List all conversation IDs.

**Response:**
```json
{
  "conversations": [
    "550e8400-e29b-41d4-a716-446655440000",
    "6ba7b810-9dad-11d1-80b4-00c04fd430c8"
  ]
}
```

#### DELETE /conversation/{conversation_id}
Delete a conversation by ID.

**Response:**
```json
{
  "message": "Conversation deleted successfully"
}
```

**Error Response:**
```json
{
  "detail": "Conversation not found"
}
```

---

## Error Codes

| Status Code | Description |
|-------------|-------------|
| 200 | Success |
| 400 | Bad Request - Invalid input parameters |
| 404 | Not Found - Conversation or endpoint not found |
| 422 | Validation Error - Request body doesn't match expected format |
| 500 | Internal Server Error - Provider API error or server issue |

## Rate Limits

Rate limits are enforced by the LLM providers:

**OpenRouter:**
- 20 requests per minute
- 50 requests per day (free tier)
- 1000 requests per day (with $1+ credit)

**Groq:**
- Varies by model
- Generally more generous than OpenRouter

## Response Times

Typical response times:
- **OpenRouter**: 2-5 seconds
- **Groq**: 0.5-2 seconds (LPU acceleration)

## Model Selection Guide

### For Coding Tasks
```json
{
  "model_provider": "openrouter",
  "model_name": "deepseek-chat"
}
```

### For Fast Responses
```json
{
  "model_provider": "groq",
  "model_name": "llama-3.3-70b"
}
```

### For Long Conversations
```json
{
  "model_provider": "openrouter",
  "model_name": "llama-3.3-70b"
}
```

## Example Client Code

### Python
```python
import requests

# Simple chat
response = requests.post("http://127.0.0.1:8001/chat", json={
    "message": "Explain recursion"
})
print(response.json()["message"])

# With conversation context
conversation_id = requests.post("http://127.0.0.1:8001/conversation").json()["conversation_id"]

response = requests.post("http://127.0.0.1:8001/chat", json={
    "message": "Hello!",
    "conversation_id": conversation_id
})

response = requests.post("http://127.0.0.1:8001/chat", json={
    "message": "What did I just say?",
    "conversation_id": conversation_id
})
```

### JavaScript
```javascript
// Simple chat
const response = await fetch('http://127.0.0.1:8001/chat', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    message: 'Hello!',
    model_provider: 'groq',
    model_name: 'llama-3.3-70b'
  })
});

const data = await response.json();
console.log(data.message);
```

### cURL
```bash
# Basic chat
curl -X POST "http://127.0.0.1:8001/chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "What is machine learning?"}'

# With model selection
curl -X POST "http://127.0.0.1:8001/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Write a Python function",
    "model_provider": "openrouter",
    "model_name": "deepseek-chat",
    "system_prompt": "You are a coding expert."
  }'
```

## WebSocket Support

WebSocket support is not currently implemented but is planned for future releases to enable real-time streaming responses.