"""Test HTML email generation feature in simple_api."""
import requests
import json

# Test configuration
API_URL = "http://localhost:8010/chat"
API_KEY = "your-secure-api-key-change-this-in-production"

headers = {
    "X-API-Key": API_KEY,
    "Content-Type": "application/json"
}

# Test 1: Regular text response (html_email=False)
print("\n" + "="*60)
print("TEST 1: Regular Text Response (html_email=False)")
print("="*60)

body_text = {
    "message": "What services does AynBeirut offer?",
    "html_email": False
}

try:
    response = requests.post(API_URL, headers=headers, json=body_text)
    response.raise_for_status()
    data = response.json()
    
    print(f"\n✅ Provider: {data['provider']}")
    print(f"✅ Model: {data['model']}")
    print(f"✅ Tokens: {data['tokens']}")
    print(f"\n📝 Response:\n{data['content'][:200]}...")
    print(f"\n🔍 Has HTML content: {'content_html' in data and data['content_html'] is not None}")
    
except Exception as e:
    print(f"\n❌ Error: {e}")

# Test 2: HTML email response (html_email=True)
print("\n" + "="*60)
print("TEST 2: HTML Email Response (html_email=True)")
print("="*60)

body_html = {
    "message": "Tell me about your AI automation services",
    "html_email": True
}

try:
    response = requests.post(API_URL, headers=headers, json=body_html)
    response.raise_for_status()
    data = response.json()
    
    print(f"\n✅ Provider: {data['provider']}")
    print(f"✅ Model: {data['model']}")
    print(f"✅ Tokens: {data['tokens']}")
    print(f"\n📝 Text Response:\n{data['content'][:200]}...")
    
    if 'content_html' in data and data['content_html']:
        print(f"\n✅ HTML Content Generated: {len(data['content_html'])} characters")
        print(f"\n🔍 HTML Preview (first 500 chars):")
        print("-" * 60)
        print(data['content_html'][:500])
        print("-" * 60)
        
        # Save HTML to file for inspection
        with open("test_email_output.html", "w", encoding="utf-8") as f:
            f.write(data['content_html'])
        print("\n💾 Full HTML saved to: test_email_output.html")
        print("   Open in browser to see branded email template!")
    else:
        print("\n❌ No HTML content in response")
    
except Exception as e:
    print(f"\n❌ Error: {e}")

print("\n" + "="*60)
print("Tests Complete!")
print("="*60 + "\n")
