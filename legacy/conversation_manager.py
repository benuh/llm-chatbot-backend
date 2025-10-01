import uuid
from typing import Dict, List, Optional
from datetime import datetime
from models import ChatMessage, ConversationHistory

class ConversationManager:
    def __init__(self):
        # In-memory storage for conversations
        # In production, you'd use a database like PostgreSQL or Redis
        self.conversations: Dict[str, ConversationHistory] = {}

    def create_conversation(self) -> str:
        """Create a new conversation and return its ID"""
        conversation_id = str(uuid.uuid4())
        self.conversations[conversation_id] = ConversationHistory(
            conversation_id=conversation_id,
            messages=[]
        )
        return conversation_id

    def get_conversation(self, conversation_id: str) -> Optional[ConversationHistory]:
        """Get conversation by ID"""
        return self.conversations.get(conversation_id)

    def add_message(self, conversation_id: str, message: ChatMessage):
        """Add a message to a conversation"""
        if conversation_id not in self.conversations:
            self.conversations[conversation_id] = ConversationHistory(
                conversation_id=conversation_id,
                messages=[]
            )

        conversation = self.conversations[conversation_id]
        conversation.messages.append(message)
        conversation.updated_at = datetime.now()

    def get_conversation_history(self, conversation_id: str) -> List[ChatMessage]:
        """Get all messages in a conversation"""
        conversation = self.get_conversation(conversation_id)
        return conversation.messages if conversation else []

    def get_recent_messages(self, conversation_id: str, limit: int = 10) -> List[ChatMessage]:
        """Get the most recent messages from a conversation"""
        messages = self.get_conversation_history(conversation_id)
        return messages[-limit:] if messages else []

    def list_conversations(self) -> List[str]:
        """List all conversation IDs"""
        return list(self.conversations.keys())

    def delete_conversation(self, conversation_id: str) -> bool:
        """Delete a conversation"""
        if conversation_id in self.conversations:
            del self.conversations[conversation_id]
            return True
        return False

    def clear_all_conversations(self):
        """Clear all conversations (useful for testing)"""
        self.conversations.clear()