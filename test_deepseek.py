"""Test DeepSeek chat directly."""
import asyncio
from src.agent import AIAgent

async def test_chat():
    print("\n=== Testing DeepSeek Chat ===\n")
    
    try:
        agent = AIAgent()
        print(f"✓ Agent initialized with: {agent.get_current_provider()}\n")
        
        response = await agent.chat(
            user_message="Hello! Tell me about AynBeirut in one sentence.",
            temperature=0.7,
            max_tokens=100
        )
        
        print(f"✓ Chat successful!")
        print(f"\nModel: {response.model}")
        print(f"Response: {response.content}")
        print(f"Tokens: {response.usage['total_tokens']}")
        
    except Exception as e:
        print(f"✗ Error: {type(e).__name__}")
        print(f"Message: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(test_chat())
