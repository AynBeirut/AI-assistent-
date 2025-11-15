"""Quick test script to verify agent functionality, including branding."""
import asyncio
import sys
from pathlib import Path

# Ensure src in path
sys.path.insert(0, str(Path(__file__).parent))

from src.agent import AIAgent
from src.providers import Message
from src.branding import load_palette


async def main():
    print("=== AI Agent Quick Test ===\n")

    # Test 1: Initialize agent
    print("1. Initializing agent...")
    try:
        agent = AIAgent()
        print(f"   ✓ Agent initialized with {agent.get_current_provider()} provider\n")
    except Exception as e:
        print(f"   ✗ Initialization failed: {e}")
        return

    # Test 2: Simple chat
    print("2. Testing simple chat...")
    try:
        response = await agent.chat(
            user_message="Hello! Can you help me find a gold bracelet?",
        )
        print(f"   ✓ Response received: {response.content[:100]}...")
        print(f"   ✓ Tokens used: {response.usage['total_tokens']}\n")
    except Exception as e:
        print(f"   ✗ Chat failed: {e}\n")
        return

    # Test 3: Chat with context
    print("3. Testing chat with context...")
    try:
        context = """
        Product: Gold Bracelet SKU-123\nPrice: $150\nDescription: 18K gold bracelet, elegant design
        """
        response = await agent.chat(
            user_message="What's the price of SKU-123?",
            context=context
        )
        print(f"   ✓ Response: {response.content[:100]}...")
        print(f"   ✓ Tokens used: {response.usage['total_tokens']}\n")
    except Exception as e:
        print(f"   ✗ Context chat failed: {e}\n")
        return

    # Test 4: Conversation history
    print("4. Testing conversation history...")
    try:
        history = [
            Message(role="user", content="I'm looking for a gift"),
            Message(role="assistant", content="I'd be happy to help! What's the occasion?"),
        ]
        response = await agent.chat(
            user_message="It's for a wedding",
            conversation_history=history
        )
        print(f"   ✓ Response: {response.content[:100]}...")
        print(f"   ✓ Tokens used: {response.usage['total_tokens']}\n")
    except Exception as e:
        print(f"   ✗ History chat failed: {e}\n")
        return

    # Test 5: Branding palette load
    print("5. Testing branding palette load...")
    try:
        palette = load_palette()
        assert isinstance(palette, dict) and 'primary' in palette
        print(f"   ✓ Branding primary color: {palette.get('primary')}\n")
    except Exception as e:
        print(f"   ✗ Branding load failed: {e}\n")
        return

    print("=== All Tests Passed! ===")
    print("\nNext steps:")
    print("1. Start the API server: npm run dev")
    print("2. Test the API: curl http://localhost:8000/health")
    print("3. Open docs: http://localhost:8000/docs")


if __name__ == "__main__":
    asyncio.run(main())
