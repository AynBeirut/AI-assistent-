"""Check DeepSeek configuration."""
from src.config import settings

print("\n=== Configuration Check ===")
print(f"Provider: {settings.ai_provider}")
print(f"DeepSeek Model: {settings.deepseek_model}")
print(f"DeepSeek Base URL: {settings.deepseek_base_url}")
print(f"DeepSeek API Key starts with: {settings.deepseek_api_key[:10]}..." if len(settings.deepseek_api_key) > 10 else "Key too short or missing")

# Test provider initialization
try:
    from src.agent import AIAgent
    agent = AIAgent()
    print(f"\n✓ Agent initialized successfully with: {agent.get_current_provider()}")
except Exception as e:
    print(f"\n✗ Error initializing agent: {e}")
