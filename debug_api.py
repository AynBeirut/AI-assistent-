#!/usr/bin/env python3
"""
Debug script to test the AI Agent API directly.
This helps identify issues with the chat endpoint.
"""

import requests
import json
import sys
import traceback

def test_health():
    """Test the health endpoint."""
    print("=== Testing Health Endpoint ===")
    try:
        response = requests.get("http://localhost:8000/health")
        print(f"Status: {response.status_code}")
        print(f"Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        return False

def test_chat_basic():
    """Test basic chat functionality."""
    print("\n=== Testing Basic Chat ===")
    try:
        payload = {
            "message": "Hello, can you help me?",
            "html_email": False
        }
        response = requests.post(
            "http://localhost:8000/chat",
            json=payload,
            headers={"Content-Type": "application/json"}
        )
        print(f"Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"Response keys: {list(data.keys())}")
            print(f"Content preview: {data.get('content', '')[:100]}...")
        else:
            print(f"Error response: {response.text}")
        return response.status_code == 200
    except Exception as e:
        print(f"Error: {e}")
        traceback.print_exc()
        return False

def test_agent_direct():
    """Test the agent directly without the API."""
    print("\n=== Testing Agent Directly ===")
    try:
        import asyncio
        from src.agent import AIAgent

        async def test():
            agent = AIAgent()
            response = await agent.chat("Hello, test message")
            print(f"Agent response: {response.content[:100]}...")
            return True

        result = asyncio.run(test())
        return result
    except Exception as e:
        print(f"Agent error: {e}")
        traceback.print_exc()
        return False

def test_config():
    """Test configuration loading."""
    print("\n=== Testing Configuration ===")
    try:
        from src.config import settings
        print(f"Provider: {settings.ai_provider}")
        print(f"DeepSeek Key: {settings.deepseek_api_key[:10]}... (length: {len(settings.deepseek_api_key)})")
        print(f"DeepSeek Model: {settings.deepseek_model}")
        print(f"DeepSeek URL: {settings.deepseek_base_url}")

        # Test direct API call
        from openai import OpenAI
        client = OpenAI(
            api_key=settings.deepseek_api_key,
            base_url=settings.deepseek_base_url
        )
        response = client.chat.completions.create(
            model=settings.deepseek_model,
            messages=[{"role": "user", "content": "Hello"}],
            max_tokens=10
        )
        print(f"Direct API test: SUCCESS - {response.choices[0].message.content}")
        return True
    except Exception as e:
        print(f"Config/API error: {e}")
        traceback.print_exc()
        return False

def main():
    """Run all tests."""
    print("AI Agent Debug Script")
    print("=" * 50)

    results = []

    # Test configuration first
    results.append(("Config", test_config()))

    # Test health endpoint
    results.append(("Health", test_health()))

    # Test agent directly
    results.append(("Agent Direct", test_agent_direct()))

    # Test chat API
    results.append(("Chat API", test_chat_basic()))

    print("\n" + "=" * 50)
    print("SUMMARY:")
    for test_name, success in results:
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{test_name}: {status}")

if __name__ == "__main__":
    main()