"""Base provider interface for AI models."""
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from pydantic import BaseModel


class Message(BaseModel):
    """Standard message format."""
    role: str  # 'system', 'user', or 'assistant'
    content: str


class ChatResponse(BaseModel):
    """Standard response format."""
    content: str
    model: str
    usage: Dict[str, int]
    finish_reason: Optional[str] = None


class BaseProvider(ABC):
    """Abstract base class for AI providers."""
    
    def __init__(self, api_key: str, model: str, base_url: str, **kwargs):
        """Initialize provider with credentials."""
        self.api_key = api_key
        self.model = model
        self.base_url = base_url
        self.kwargs = kwargs
    
    @abstractmethod
    async def chat(
        self,
        messages: List[Message],
        temperature: float = 0.7,
        max_tokens: int = 2000,
        **kwargs
    ) -> ChatResponse:
        """Send chat completion request."""
        pass
    
    @abstractmethod
    def validate_credentials(self) -> bool:
        """Validate API credentials."""
        pass
