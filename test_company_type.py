"""Quick test to verify AynBeirut is recognized as IT company."""
import requests

API_URL = "http://127.0.0.1:8000"
API_KEY = "your-secure-api-key-change-this-in-production"

headers = {
    "X-API-Key": API_KEY,
    "Content-Type": "application/json"
}

print("\n" + "="*60)
print(" Testing: Is AYN BEIRUT recognized as IT company?")
print("="*60 + "\n")

# Test question
data = {"message": "What kind of company is AYN BEIRUT?"}

try:
    response = requests.post(
        f"{API_URL}/chat",
        headers=headers,
        json=data,
        timeout=30
    )
    response.raise_for_status()
    result = response.json()
    
    print(f"Answer:\n{result['content']}\n")
    print(f"Provider: {result['provider']}")
    if 'usage' in result:
        print(f"Tokens: {result['usage']['total_tokens']}")
    else:
        print(f"Tokens: {result.get('tokens', 'N/A')}")
    
    # Check if response mentions IT/technology
    answer_lower = result['content'].lower()
    is_it_company = any(word in answer_lower for word in ['it', 'technology', 'software', 'web', 'app', 'digital'])
    is_food_company = any(word in answer_lower for word in ['food', 'restaurant', 'cuisine', 'delivery'])
    
    print("\n" + "-"*60)
    if is_it_company and not is_food_company:
        print(" ✅ CORRECT: Agent recognizes AYN BEIRUT as IT company")
    elif is_food_company:
        print(" ❌ ERROR: Agent still thinks it's a food company!")
    else:
        print(" ⚠️  UNCLEAR: Response doesn't clearly identify industry")
    print("-"*60 + "\n")
    
except requests.exceptions.RequestException as e:
    print(f"❌ Error: {e}\n")
    print("Make sure server is running: python simple_api.py")
