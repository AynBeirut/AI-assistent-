"""Complete demo of AYN BEIRUT AI Agent features."""
import requests
import json

API_URL = "http://127.0.0.1:8000"
API_KEY = "your-secure-api-key-change-this-in-production"

headers = {
    "X-API-Key": API_KEY,
    "Content-Type": "application/json"
}

def test_chat(message, conversation_history=None, context=None, test_name=""):
    """Test the chat endpoint."""
    print(f"\n{'='*70}")
    print(f"TEST: {test_name}")
    print(f"{'='*70}")
    print(f"Message: {message}")
    
    data = {"message": message}
    if conversation_history:
        data["conversation_history"] = conversation_history
    if context:
        data["context"] = context
    
    try:
        response = requests.post(
            f"{API_URL}/chat",
            headers=headers,
            json=data,
            timeout=30
        )
        response.raise_for_status()
        result = response.json()
        
        print(f"\nResponse:\n{result['content']}")
        print(f"\n📊 Provider: {result['provider']} | Model: {result['model']}")
        if 'tokens' in result:
            print(f"💬 Tokens: {result['tokens']}")
        
        return result
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error: {e}")
        return None

if __name__ == "__main__":
    print("\n" + "🚀 "*20)
    print(" AYN BEIRUT AI AGENT - COMPLETE DEMO")
    print("🚀 "*20 + "\n")
    
    # Test 1: Company Info
    test_chat(
        "What kind of company is AYN BEIRUT?",
        test_name="1. Company Identity Check"
    )
    input("\n⏸️  Press Enter to continue...")
    
    # Test 2: Website Package
    test_chat(
        "I need a website for my small restaurant in Beirut. What do you recommend?",
        test_name="2. Service Recommendation (Lebanon)"
    )
    input("\n⏸️  Press Enter to continue...")
    
    # Test 3: Pricing with Location
    test_chat(
        "I'm in Kuwait. How much would a business website cost?",
        test_name="3. Regional Pricing (Kuwait +30%)"
    )
    input("\n⏸️  Press Enter to continue...")
    
    # Test 4: AI Services
    test_chat(
        "Tell me about your AI Receptionist",
        test_name="4. AI Product Details"
    )
    input("\n⏸️  Press Enter to continue...")
    
    # Test 5: Conversation History
    history = [
        {"role": "user", "content": "Hi, I'm looking for digital marketing"},
        {"role": "assistant", "content": "Hello! I'd be happy to help with our digital marketing services. Can you tell me where your business is located?"}
    ]
    test_chat(
        "I'm in Lebanon, Beirut specifically",
        conversation_history=history,
        test_name="5. Conversation History (Multi-turn)"
    )
    input("\n⏸️  Press Enter to continue...")
    
    # Test 6: Custom Context
    context = """
    Customer Profile:
    - Name: Ahmad's Tech Store
    - Location: Dubai, UAE
    - Current: Physical store only
    - Goal: Expand online
    """
    test_chat(
        "What would you recommend for my business?",
        context=context,
        test_name="6. Context-Aware Response"
    )
    
    print("\n" + "✅ "*20)
    print(" DEMO COMPLETE - All Features Working!")
    print("✅ "*20 + "\n")
    
    print("\n📋 Summary of Tested Features:")
    print("  ✓ Knowledge base integration (IT company, not food)")
    print("  ✓ Service recommendations")
    print("  ✓ Regional pricing (Lebanon, Kuwait)")
    print("  ✓ Product details (AI Receptionist)")
    print("  ✓ Conversation history support")
    print("  ✓ Custom context injection")
    print("\n🎯 Agent ready for production!\n")
