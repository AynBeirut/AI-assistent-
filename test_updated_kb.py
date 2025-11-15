"""Test updated knowledge base with both AI agents and web services."""
import requests

API_URL = "http://127.0.0.1:8000"
API_KEY = "your-secure-api-key-change-this-in-production"

headers = {
    "X-API-Key": API_KEY,
    "Content-Type": "application/json"
}

def ask(question):
    """Ask a question and print the response."""
    print(f"\n{'='*70}")
    print(f"Q: {question}")
    print(f"{'='*70}")
    
    try:
        response = requests.post(
            f"{API_URL}/chat",
            headers=headers,
            json={"message": question},
            timeout=30
        )
        response.raise_for_status()
        result = response.json()
        
        print(f"\nA: {result['content']}\n")
        return result
        
    except Exception as e:
        print(f"❌ Error: {e}\n")
        return None

if __name__ == "__main__":
    print("\n" + "🎯 "*25)
    print(" AYN BEIRUT - Updated Knowledge Base Test")
    print(" Testing: AI Agents + Web Services Combined")
    print("🎯 "*25 + "\n")
    
    # Test 1: What services do you offer
    ask("What services does AYN BEIRUT offer?")
    input("⏸️  Press Enter to continue...")
    
    # Test 2: Website request
    ask("I need a website for my restaurant in Beirut")
    input("⏸️  Press Enter to continue...")
    
    # Test 3: E-commerce request
    ask("I want to sell products online. What do you have?")
    input("⏸️  Press Enter to continue...")
    
    # Test 4: AI automation request
    ask("I get too many WhatsApp messages. Can you help?")
    input("⏸️  Press Enter to continue...")
    
    # Test 5: Mobile app request
    ask("How much for a mobile app in Kuwait?")
    input("⏸️  Press Enter to continue...")
    
    # Test 6: Combo request
    ask("I'm starting a new business. I need everything - website, social media, customer service")
    input("⏸️  Press Enter to continue...")
    
    # Test 7: E-commerce + automation
    ask("I want an online store with automated order management")
    input("⏸️  Press Enter to continue...")
    
    print("\n" + "✅ "*25)
    print(" Test Complete!")
    print("✅ "*25 + "\n")
    
    print("\n📊 Verification Checklist:")
    print("  □ Agent offers BOTH AI agents AND web services")
    print("  □ Asks for location before pricing")
    print("  □ Recommends appropriate solutions")
    print("  □ Suggests combos when relevant")
    print("  □ Provides accurate pricing ranges")
    print("  □ Explains benefits clearly")
    print("\n")
