#!/usr/bin/env python3
"""
Interactive Chat Client for LLM Chatbot Backend
Run this to have a natural conversation with your AI models
"""

import requests
import json
import sys
from typing import Optional

class ChatClient:
    def __init__(self, base_url: str = "http://127.0.0.1:8001"):
        self.base_url = base_url
        self.conversation_id: Optional[str] = None
        self.available_models = {}
        self.current_provider = "openrouter"
        self.current_model = "deepseek-chat"

    def check_server(self) -> bool:
        """Check if server is running"""
        try:
            response = requests.get(f"{self.base_url}/")
            return response.status_code == 200
        except requests.exceptions.ConnectionError:
            return False

    def load_models(self):
        """Load available models from server"""
        try:
            response = requests.get(f"{self.base_url}/models")
            if response.status_code == 200:
                self.available_models = response.json()
                return True
        except Exception as e:
            print(f"Error loading models: {e}")
        return False

    def display_models(self):
        """Display available models for selection"""
        print("\n🤖 Available Models:")
        print("=" * 40)

        model_count = 1
        model_list = []

        for provider, models in self.available_models.items():
            for model_name, model_info in models.items():
                print(f"{model_count:2d}. {model_info['name']} ({provider})")
                print(f"    📝 {model_info['description']}")
                if model_info.get('free'):
                    print(f"    💰 FREE")
                print()
                model_list.append((provider, model_name, model_info))
                model_count += 1

        return model_list

    def select_model(self):
        """Let user select a model"""
        model_list = self.display_models()

        if not model_list:
            print("❌ No models available")
            return

        while True:
            try:
                choice = input(f"Select model (1-{len(model_list)}) or press Enter for current: ").strip()

                if not choice:  # Keep current model
                    break

                choice_num = int(choice)
                if 1 <= choice_num <= len(model_list):
                    provider, model_name, model_info = model_list[choice_num - 1]
                    self.current_provider = provider
                    self.current_model = model_name
                    print(f"✅ Selected: {model_info['name']} ({provider})")
                    break
                else:
                    print(f"Please enter a number between 1 and {len(model_list)}")

            except ValueError:
                print("Please enter a valid number")
            except KeyboardInterrupt:
                return

    def send_message(self, message: str) -> Optional[dict]:
        """Send message to chatbot"""
        try:
            data = {
                "message": message,
                "model_provider": self.current_provider,
                "model_name": self.current_model,
                "conversation_id": self.conversation_id,
                "system_prompt": "You are a helpful AI assistant. Be conversational and friendly."
            }

            response = requests.post(f"{self.base_url}/chat", json=data)

            if response.status_code == 200:
                result = response.json()
                if not self.conversation_id:
                    self.conversation_id = result["conversation_id"]
                return result
            else:
                print(f"❌ Error: {response.status_code} - {response.text}")

        except Exception as e:
            print(f"❌ Error sending message: {e}")

        return None

    def display_help(self):
        """Display available commands"""
        print("\n💡 Available Commands:")
        print("  /help     - Show this help")
        print("  /models   - Change AI model")
        print("  /new      - Start new conversation")
        print("  /quit     - Exit chat")
        print("  /q        - Exit chat")
        print()

    def chat_loop(self):
        """Main interactive chat loop"""
        print("🚀 LLM Chatbot - Interactive Mode")
        print("=" * 40)

        if not self.check_server():
            print("❌ Server not running!")
            print("Start server with: python main.py")
            return

        if not self.load_models():
            print("❌ Could not load models. Check your API keys in .env")
            return

        # Show current model
        current_model_info = self.available_models.get(self.current_provider, {}).get(self.current_model, {})
        model_name = current_model_info.get('name', f"{self.current_provider}/{self.current_model}")
        print(f"🤖 Using: {model_name}")
        print(f"💡 Type /help for commands, /quit to exit")
        print()

        while True:
            try:
                # Get user input
                user_input = input("You: ").strip()

                if not user_input:
                    continue

                # Handle commands
                if user_input.startswith('/'):
                    command = user_input.lower()

                    if command in ['/quit', '/q']:
                        print("👋 Goodbye!")
                        break
                    elif command == '/help':
                        self.display_help()
                        continue
                    elif command == '/models':
                        self.select_model()
                        continue
                    elif command == '/new':
                        self.conversation_id = None
                        print("🆕 Started new conversation")
                        continue
                    else:
                        print("❓ Unknown command. Type /help for available commands.")
                        continue

                # Send message to AI
                print("🤖 AI: ", end="", flush=True)

                result = self.send_message(user_input)

                if result:
                    print(result["message"])
                else:
                    print("Sorry, I couldn't process your message. Please try again.")

                print()  # Add spacing

            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except EOFError:
                print("\n👋 Goodbye!")
                break

def main():
    """Main entry point"""
    client = ChatClient()
    client.chat_loop()

if __name__ == "__main__":
    main()