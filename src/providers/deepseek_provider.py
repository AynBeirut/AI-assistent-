"""DeepSeek provider implementation (OpenAI-compatible API)."""
from typing import List
from openai import AsyncOpenAI
from .base import BaseProvider, Message, ChatResponse


class DeepSeekProvider(BaseProvider):
    """DeepSeek API provider (uses OpenAI-compatible endpoint)."""
    
    def __init__(self, api_key: str, model: str, base_url: str, **kwargs):
        super().__init__(api_key, model, base_url, **kwargs)
        self.client = AsyncOpenAI(
            api_key=api_key,
            base_url=base_url
        )
    
    async def chat(
        self,
        messages: List[Message],
        temperature: float = 0.7,
        max_tokens: int = 2000,
        **kwargs
    ) -> ChatResponse:
        """Send chat completion request to DeepSeek."""
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": m.role, "content": m.content} for m in messages],
            temperature=temperature,
            max_tokens=max_tokens,
            **kwargs
        )
        
        return ChatResponse(
            content=response.choices[0].message.content,
            model=response.model,
            usage={
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
                "total_tokens": response.usage.total_tokens,
            },
            finish_reason=response.choices[0].finish_reason
        )
    
    def validate_credentials(self) -> bool:
        """Validate DeepSeek API key."""
        return bool(self.api_key and len(self.api_key) > 10)
