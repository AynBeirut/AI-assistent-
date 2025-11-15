"""Quick test script for the AynBeirut AI Agent API"""
import requests
import json

# Configuration
API_URL = "http://localhost:8000"
API_KEY = "your-secure-api-key-change-this-in-production"

def test_chat(message, html_email=False):
    """Test the chat endpoint"""
    headers = {
        "X-API-Key": API_KEY,
        "Content-Type": "application/json"
    }
    
    data = {
        "message": message,
        "html_email": html_email
    }
    
    print(f"\n=> Sending: {message}")
    print("="  * 60)
    
    try:
        response = requests.post(
            f"{API_URL}/chat",
            headers=headers,
            json=data
        )
        
        if response.status_code == 200:
            result = response.json()
            print(f"\n[SUCCESS]")
            print(f"Provider: {result['provider']}")
            print(f"Model: {result['model']}")
            print(f"\nResponse:")
            print(result['content'])
            print(f"\nTokens: {result['usage']['total_tokens']}")
            
            if html_email and result.get('content_html'):
                print(f"\nHTML email generated: {len(result['content_html'])} characters")
        else:
            print(f"\n[ERROR {response.status_code}]")
            print(f"Response: {response.text}")
            try:
                error_detail = response.json()
                print(f"Detail: {error_detail}")
            except:
                pass
            
    except Exception as e:
        print(f"\n[ERROR] {e}")
    
    print("=" * 60)

if __name__ == "__main__":
    print("\n==> AynBeirut AI Agent - Quick Test")
    
    # First check health
    try:
        health = requests.get(f"{API_URL}/health")
        print(f"\nHealth Check: {health.json()}")
    except Exception as e:
        print(f"\nHealth check failed: {e}")
    
    # Test 1: Simple question  
    test_chat("What AI services does AynBeirut offer?")
    
    # Test 2: With HTML email
    # test_chat("Provide a quote for web development services.", html_email=True)
