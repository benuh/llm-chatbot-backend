# Quick Start - Get Chatting in 5 Minutes

This guide gets you from zero to chatting with AI as fast as possible.

## Step 1: Get the Code

```bash
git clone <your-repo-url>
cd llm-chatbot-backend
```

## Step 2: Install Dependencies

```bash
pip install -r requirements.txt
```

If you get permission errors:
```bash
pip install --user -r requirements.txt
```

## Step 3: Get an API Key (2 minutes)

**Option A: OpenRouter (Recommended)**
1. Go to https://openrouter.ai
2. Click "Sign Up" (it's free)
3. Go to "Keys" tab
4. Click "Create Key"
5. Copy the key (starts with `sk-or-v1-...`)

**Option B: Groq (Faster responses)**
1. Go to https://console.groq.com
2. Sign up (free)
3. Go to "API Keys"
4. Create new key
5. Copy it

## Step 4: Configure API Key

```bash
cp .env.example .env
```

Edit `.env` file:
```
OPENROUTER_API_KEY=sk-or-v1-your-actual-key-here
```

## Step 5: Start the Server

```bash
python main.py
```

If port 8000 is busy:
```bash
python -c "import uvicorn; from main import app; uvicorn.run(app, host='127.0.0.1', port=8001)"
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8001
```

## Step 6: Start Chatting!

**Interactive Chat (Recommended)**:
```bash
python chat_client.py
```

**Quick API Test**:
```bash
curl -X POST "http://127.0.0.1:8001/test-chat" \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello!"}'
```

## Common Issues

**"Port already in use"**
→ Try a different port: add `--port 8002` to your start command

**"Module not found"**
→ Make sure you're in the right directory and ran `pip install -r requirements.txt`

**"API key invalid"**
→ Check your `.env` file has the correct key from the provider

**"No response from AI"**
→ Check your internet connection and try a different model with `/models`

## What's Next?

- Try different models: type `/models` in the chat
- Check out the API docs: visit http://127.0.0.1:8001/docs
- Read the full documentation in `README.md`

That's it! You're now chatting with state-of-the-art AI models for free.