import asyncio
from src.config import settings
from src.agent import AIAgent

async def main():
    print("\n=== Testing Agent Directly ===\n")
    agent = AIAgent()
    print(f"Provider: {agent.get_current_provider()}")
    
    print("\nSending message...")
    response = await agent.chat("What AI services does AynBeirut offer?")
    
    print(f"\n[SUCCESS]")
    print(f"Model: {response.model}")
    print(f"Response: {response.content[:200]}...")
    print(f"Tokens: {response.usage['total_tokens']}")

if __name__ == "__main__":
    asyncio.run(main())
