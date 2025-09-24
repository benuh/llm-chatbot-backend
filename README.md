# LLM Chatbot Backend

A professional, production-ready backend API for chatbot interactions using free, high-quality LLM models. Built with FastAPI, this system provides clean abstractions over multiple AI providers without the complexity of local model training.

## 🚀 Quick Start Guide

### Prerequisites
- Python 3.9+
- At least one API key from supported providers

### Installation & Setup

1. **Clone and navigate to project:**
   ```bash
   git clone <your-repo>
   cd llm-chatbot-backend
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure API keys:**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys (see API Keys section below)
   ```

4. **Start the server:**
   ```bash
   # Method 1: Direct Python
   python main.py

   # Method 2: Using uvicorn directly
   python -c "import uvicorn; from main import app; uvicorn.run(app, host='127.0.0.1', port=8001)"
   ```

5. **Start interactive chat:**
   ```bash
   python chat_client.py
   ```

## 🎯 Features

### Core Capabilities
- **Multiple Free LLM Providers**: OpenRouter, Groq integration
- **High-Quality Models**: DeepSeek Chat, Llama 3.3 70B, Gemma 2, Mixtral
- **Conversation Management**: Persistent memory and context preservation
- **Model Selection**: Runtime switching between different models and providers
- **RESTful API**: Clean FastAPI-based endpoints with automatic documentation
- **Interactive Client**: Built-in chat interface for easy testing

### Performance & Reliability
- **Ultra-fast Inference**: Groq's LPU provides 300+ tokens/second
- **Error Handling**: Comprehensive error management and logging
- **Rate Limiting**: Built-in respect for provider rate limits
- **CORS Support**: Ready for frontend integration

## 📋 API Reference

### Chat Endpoints
- `POST /chat` - Send message and get AI response
- `POST /test-chat` - Quick test endpoint with minimal parameters
- `GET /models` - List all available models and their capabilities

### Conversation Management
- `GET /conversation/{id}` - Get conversation history by ID
- `GET /conversations` - List all conversation IDs
- `POST /conversation` - Create new conversation (returns ID)
- `DELETE /conversation/{id}` - Delete conversation by ID

### System
- `GET /` - Health check and API info
- `GET /docs` - Interactive API documentation (Swagger UI)

## 🤖 Available Models

### OpenRouter (Free Tier - Recommended)
| Model | Description | Context | Best For |
|-------|-------------|---------|----------|
| **DeepSeek Chat** | Excellent coding & reasoning | 32K tokens | Programming, logic |
| **Llama 3.3 70B** | High performance general purpose | 128K tokens | Complex conversations |
| **Gemma 2 9B** | Google's efficient model | 8K tokens | Quick responses |

### Groq (Free Tier - Ultra-Fast)
| Model | Description | Context | Speed |
|-------|-------------|---------|-------|
| **Llama 3.3 70B** | Same model, LPU acceleration | 128K tokens | 300+ tokens/sec |
| **Mixtral 8x7B** | Mixture of experts | 32K tokens | 200+ tokens/sec |

## 🔑 API Keys Setup

### Required (Choose at least one):

**OpenRouter (Recommended)**
- Get it: https://openrouter.ai → Sign up → Keys section
- Free models: DeepSeek Chat, Llama 3.3 70B, Gemma 2
- Usage: 50 requests/day free, 1000/day after $1 credit

**Groq (Optional)**
- Get it: https://console.groq.com → Sign up → API Keys
- Free models: Llama 3.3 70B, Mixtral 8x7B
- Usage: Generous free tier with rate limits

### Configuration
Add to `.env` file:
```env
OPENROUTER_API_KEY=sk-or-v1-your-key-here
GROQ_API_KEY=your-groq-key-here
```

## 💻 Usage Examples

### Interactive Chat (Recommended)
```bash
python chat_client.py

# Features:
# - Natural conversation flow
# - /models - switch AI models
# - /new - start fresh conversation
# - /quit - exit gracefully
```

### API Usage
```python
import requests

# Simple chat
response = requests.post("http://127.0.0.1:8001/test-chat", json={
    "message": "Hello! Explain recursion simply."
})

# Advanced chat with model selection
response = requests.post("http://127.0.0.1:8001/chat", json={
    "message": "Write a Python function to find prime numbers",
    "model_provider": "openrouter",
    "model_name": "deepseek-chat",
    "system_prompt": "You are a helpful coding assistant."
})

print(response.json()["message"])
```

### cURL Examples
```bash
# Quick test
curl -X POST "http://127.0.0.1:8001/test-chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello!"}'

# Get available models
curl "http://127.0.0.1:8001/models"

# Full chat with conversation
curl -X POST "http://127.0.0.1:8001/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What is machine learning?",
    "model_provider": "openrouter",
    "model_name": "llama-3.3-70b",
    "conversation_id": "optional-conversation-id"
  }'
```

## 🏗️ Architecture Overview

### File Structure
```
llm-chatbot-backend/
├── main.py                 # FastAPI application & routes
├── llm_client.py          # LLM provider integrations
├── conversation_manager.py # Conversation memory management
├── models.py              # Pydantic data models
├── config.py              # Configuration & model definitions
├── chat_client.py         # Interactive CLI client
├── test_api.py           # API testing utilities
├── requirements.txt       # Python dependencies
├── .env.example          # Environment template
└── docs/                 # Additional documentation
```

### Core Components
- **FastAPI App**: RESTful API with automatic documentation
- **LLM Client**: Unified interface for multiple AI providers
- **Conversation Manager**: In-memory conversation persistence
- **Data Models**: Type-safe request/response structures
- **Interactive Client**: User-friendly chat interface

## 🔧 Development

### Running Tests
```bash
python test_api.py  # Comprehensive API testing
```

### Adding New Models
1. Edit `config.py` → `AVAILABLE_MODELS`
2. Add provider configuration
3. Test with `/models` endpoint

### Customization
- **System Prompts**: Modify default behavior in chat requests
- **Rate Limiting**: Implement custom limits in `llm_client.py`
- **Persistence**: Replace in-memory storage with database
- **Authentication**: Add API key validation layer

## 🚀 Deployment

### Local Development
```bash
python main.py  # Development server
```

### Production
```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

### Docker (Optional)
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 📊 Monitoring & Debugging

- **Health Check**: `GET /` endpoint
- **Interactive Docs**: Visit `http://127.0.0.1:8001/docs`
- **Server Logs**: Monitor console output for request/response logs
- **Model Status**: Use `/models` to verify provider availability

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/new-feature`)
3. Commit changes (`git commit -am 'Add new feature'`)
4. Push branch (`git push origin feature/new-feature`)
5. Create Pull Request

## 📄 License

MIT License - see LICENSE file for details

---

**Built for simplicity, designed for scale.** This backend focuses on what matters: quality AI conversations without the complexity of model training or local infrastructure.