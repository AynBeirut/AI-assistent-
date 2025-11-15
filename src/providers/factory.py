"""Provider factory for creating AI provider instances."""
from typing import Dict, Type
from .base import BaseProvider
from .openai_provider import OpenAIProvider
from .anthropic_provider import AnthropicProvider
from .deepseek_provider import DeepSeekProvider


class ProviderFactory:
    """Factory for creating AI provider instances."""
    
    _providers: Dict[str, Type[BaseProvider]] = {
        "openai": OpenAIProvider,
        "anthropic": AnthropicProvider,
        "deepseek": DeepSeekProvider,
        "custom": OpenAIProvider,  # Custom providers use OpenAI-compatible interface
    }
    
    @classmethod
    def create(cls, provider_name: str, config: dict) -> BaseProvider:
        """Create a provider instance based on configuration.
        
        Args:
            provider_name: Name of the provider (openai, anthropic, deepseek, custom)
            config: Provider configuration dict with api_key, model, base_url
            
        Returns:
            Initialized provider instance
            
        Raises:
            ValueError: If provider is not supported or config is invalid
        """
        if provider_name not in cls._providers:
            raise ValueError(
                f"Provider '{provider_name}' not supported. "
                f"Available: {list(cls._providers.keys())}"
            )
        
        provider_class = cls._providers[provider_name]
        
        # Validate required config
        required_keys = ["api_key", "model", "base_url"]
        missing = [k for k in required_keys if not config.get(k)]
        if missing:
            raise ValueError(
                f"Missing required configuration for {provider_name}: {missing}"
            )
        
        return provider_class(**config)
    
    @classmethod
    def register_provider(cls, name: str, provider_class: Type[BaseProvider]):
        """Register a custom provider class.
        
        Args:
            name: Provider name to register
            provider_class: Provider class implementing BaseProvider
        """
        if not issubclass(provider_class, BaseProvider):
            raise TypeError("Provider must inherit from BaseProvider")
        cls._providers[name] = provider_class
