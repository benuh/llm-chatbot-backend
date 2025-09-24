#!/usr/bin/env python3
"""
Test script for the LLM Chatbot Backend API
Run this after starting the server with: python main.py
"""

import requests
import json
import time
from typing import Dict, Any

BASE_URL = "http://localhost:8000"

def test_endpoint(endpoint: str, method: str = "GET", data: Dict[Any, Any] = None):
    """Test an API endpoint"""
    print(f"\n🧪 Testing {method} {endpoint}")

    try:
        if method == "GET":
            response = requests.get(f"{BASE_URL}{endpoint}")
        elif method == "POST":
            response = requests.post(f"{BASE_URL}{endpoint}", json=data)
        elif method == "DELETE":
            response = requests.delete(f"{BASE_URL}{endpoint}")

        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"Response: {json.dumps(result, indent=2, default=str)}")
            return result
        else:
            print(f"Error: {response.text}")
            return None

    except requests.exceptions.ConnectionError:
        print("❌ Server not running. Start with: python main.py")
        return None
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def main():
    print("🚀 LLM Chatbot Backend API Test")
    print("=" * 40)

    # Test 1: Check if server is running
    test_endpoint("/")

    # Test 2: Get available models
    models = test_endpoint("/models")
    if not models:
        print("❌ No models available. Check your API keys in .env file")
        return

    # Test 3: Create a conversation
    conversation = test_endpoint("/conversation", "POST")
    if not conversation:
        print("❌ Failed to create conversation")
        return

    conversation_id = conversation.get("conversation_id")
    print(f"✅ Created conversation: {conversation_id}")

    # Test 4: Test chat with different models
    test_messages = [
        "Hello! Can you introduce yourself?",
        "What's 2+2?",
        "Write a simple Python function to reverse a string"
    ]

    # Find available provider and model
    provider = None
    model_name = None

    for prov, model_dict in models.items():
        if model_dict:  # If provider has models
            provider = prov
            model_name = list(model_dict.keys())[0]  # Get first model
            break

    if not provider or not model_name:
        print("❌ No available models found")
        return

    print(f"📡 Using provider: {provider}, model: {model_name}")

    for i, message in enumerate(test_messages, 1):
        print(f"\n🔄 Test {i}: Sending message")
        chat_data = {
            "message": message,
            "model_provider": provider,
            "model_name": model_name,
            "conversation_id": conversation_id,
            "system_prompt": "You are a helpful AI assistant."
        }

        start_time = time.time()
        response = test_endpoint("/chat", "POST", chat_data)
        end_time = time.time()

        if response:
            print(f"⏱️  Response time: {end_time - start_time:.2f}s")
            print(f"🤖 AI: {response['message'][:200]}...")
        else:
            print("❌ Chat failed")

    # Test 5: Get conversation history
    print(f"\n📖 Getting conversation history")
    test_endpoint(f"/conversation/{conversation_id}")

    # Test 6: List all conversations
    test_endpoint("/conversations")

    # Test 7: Test quick chat endpoint
    print(f"\n⚡ Testing quick chat endpoint")
    test_endpoint("/test-chat", "POST", {
        "message": "Tell me a joke",
        "provider": provider,
        "model": model_name
    })

    print(f"\n✅ All tests completed!")
    print(f"💡 Try the interactive docs at: {BASE_URL}/docs")

if __name__ == "__main__":
    main()