"""Custom exceptions for the application"""


class LLMChatbotException(Exception):
    """Base exception for all chatbot errors"""
    def __init__(self, message: str, status_code: int = 500):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class ProviderNotConfiguredError(LLMChatbotException):
    """Raised when a provider is not properly configured"""
    def __init__(self, provider: str):
        super().__init__(
            f"Provider '{provider}' is not configured or available",
            status_code=400
        )


class ModelNotAvailableError(LLMChatbotException):
    """Raised when a model is not available for the specified provider"""
    def __init__(self, provider: str, model: str):
        super().__init__(
            f"Model '{model}' is not available for provider '{provider}'",
            status_code=400
        )


class ConversationNotFoundError(LLMChatbotException):
    """Raised when a conversation is not found"""
    def __init__(self, conversation_id: str):
        super().__init__(
            f"Conversation with ID '{conversation_id}' not found",
            status_code=404
        )


class LLMProviderError(LLMChatbotException):
    """Raised when an LLM provider API call fails"""
    def __init__(self, provider: str, original_error: str):
        super().__init__(
            f"Error calling {provider} API: {original_error}",
            status_code=502
        )
