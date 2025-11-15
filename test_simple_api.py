"""Test the working simple API"""
import requests
import json

API_URL = "http://localhost:8000"
API_KEY = "your-secure-api-key-change-this-in-production"

def test_simple_api():
    headers = {
        "X-API-Key": API_KEY,
        "Content-Type": "application/json"
    }
    
    data = {
        "message": "What AI services does AynBeirut offer?"
    }
    
    print("\n" + "="*60)
    print("TESTING SIMPLE API")
    print("="*60)
    
    response = requests.post(
        f"{API_URL}/chat",
        headers=headers,
        json=data
    )
    
    if response.status_code == 200:
        result = response.json()
        print("\n[SUCCESS]")
        print(f"Provider: {result['provider']}")
        print(f"Model: {result['model']}")
        print(f"Tokens: {result['tokens']}")
        print(f"\nResponse:\n{result['content']}")
    else:
        print(f"\n[ERROR] {response.status_code}")
        print(response.text)
    
    print("\n" + "="*60)

if __name__ == "__main__":
    test_simple_api()
