"""Anthropic (Claude) provider implementation."""
from typing import List
from anthropic import AsyncAnthropic
from .base import BaseProvider, Message, ChatResponse


class AnthropicProvider(BaseProvider):
    """Anthropic Claude API provider."""
    
    def __init__(self, api_key: str, model: str, base_url: str, **kwargs):
        super().__init__(api_key, model, base_url, **kwargs)
        self.client = AsyncAnthropic(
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
        """Send chat completion request to Anthropic."""
        # Anthropic requires system message separate
        system_msg = None
        user_messages = []
        
        for msg in messages:
            if msg.role == "system":
                system_msg = msg.content
            else:
                user_messages.append({"role": msg.role, "content": msg.content})
        
        response = await self.client.messages.create(
            model=self.model,
            messages=user_messages,
            system=system_msg,
            temperature=temperature,
            max_tokens=max_tokens,
            **kwargs
        )
        
        return ChatResponse(
            content=response.content[0].text,
            model=response.model,
            usage={
                "prompt_tokens": response.usage.input_tokens,
                "completion_tokens": response.usage.output_tokens,
                "total_tokens": response.usage.input_tokens + response.usage.output_tokens,
            },
            finish_reason=response.stop_reason
        )
    
    def validate_credentials(self) -> bool:
        """Validate Anthropic API key."""
        return bool(self.api_key and self.api_key.startswith("sk-ant-"))
