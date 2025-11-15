"""Configuration management with secure defaults and validation."""
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, validator
from typing import Literal


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )
    
    # Provider selection
    ai_provider: Literal["openai", "anthropic", "deepseek", "custom"] = "openai"
    
    # OpenAI settings
    openai_api_key: str = ""
    openai_model: str = "gpt-4o-mini"
    openai_base_url: str = "https://api.openai.com/v1"
    
    # Anthropic settings
    anthropic_api_key: str = ""
    anthropic_model: str = "claude-3-5-sonnet-20241022"
    anthropic_base_url: str = "https://api.anthropic.com"
    
    # DeepSeek settings
    deepseek_api_key: str = ""
    deepseek_model: str = "deepseek-chat"
    deepseek_base_url: str = "https://api.deepseek.com/v1"
    
    # Custom provider settings
    custom_api_key: str = ""
    custom_model: str = ""
    custom_base_url: str = ""
    
    # Agent configuration
    max_tokens: int = Field(default=2000, ge=100, le=8000)
    temperature: float = Field(default=0.7, ge=0.0, le=2.0)
    retrieval_top_k: int = Field(default=5, ge=1, le=20)
    retrieval_score_threshold: float = Field(default=0.75, ge=0.0, le=1.0)
    
    # API server configuration
    api_port: int = Field(default=8000, ge=1, le=65535)
    api_host: str = "0.0.0.0"
    api_key: str = "change-this-in-production"
    enable_rate_limit: bool = True
    rate_limit_requests: int = 100
    rate_limit_window: int = 60
    
    # Company-specific
    company_name: str = "AYN BEIRUT"
    company_website: str = "https://aynbeirut.com"
    support_email: str = "support@aynbeirut.com"
    # Email sending (SendGrid)
    sendgrid_api_key: str = ""
    mail_from_email: str = "no-reply@aynbeirut.com"
    mail_from_name: str = "AynBeirut"
    
    # Vector DB configuration
    vector_db_type: str = "chromadb"
    vector_db_path: str = "./data/vectordb"
    embedding_model: str = "text-embedding-3-small"
    
    # Security
    allowed_origins: str = "http://localhost:3000,https://aynbeirut.com"
    log_level: str = "INFO"
    redact_pii: bool = True
    
    @validator("api_key")
    def validate_api_key(cls, v):
        """Warn if using default API key."""
        if v == "change-this-in-production":
            import warnings
            warnings.warn(
                "Using default API_KEY! Change this in production.",
                UserWarning
            )
        return v
    
    def get_provider_config(self) -> dict:
        """Get configuration for the selected provider."""
        configs = {
            "openai": {
                "api_key": self.openai_api_key,
                "model": self.openai_model,
                "base_url": self.openai_base_url,
            },
            "anthropic": {
                "api_key": self.anthropic_api_key,
                "model": self.anthropic_model,
                "base_url": self.anthropic_base_url,
            },
            "deepseek": {
                "api_key": self.deepseek_api_key,
                "model": self.deepseek_model,
                "base_url": self.deepseek_base_url,
            },
            "custom": {
                "api_key": self.custom_api_key,
                "model": self.custom_model,
                "base_url": self.custom_base_url,
            },
        }
        return configs.get(self.ai_provider, configs["openai"])


# Global settings instance
settings = Settings()
