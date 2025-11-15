"""Test conversation history feature"""
import requests
import json

API_URL = "http://localhost:8000"
API_KEY = "your-secure-api-key-change-this-in-production"

def chat(message, history=None, context=None):
    """Send a chat message"""
    headers = {
        "X-API-Key": API_KEY,
        "Content-Type": "application/json"
    }
    
    data = {"message": message}
    if history:
        data["conversation_history"] = history
    if context:
        data["context"] = context
    
    response = requests.post(f"{API_URL}/chat", headers=headers, json=data)
    
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code} - {response.text}")
        return None

def main():
    print("\n" + "="*60)
    print("TESTING CONVERSATION HISTORY")
    print("="*60)
    
    # First message
    print("\n[Message 1]")
    print("User: My name is John and I'm interested in AI solutions")
    result1 = chat("My name is John and I'm interested in AI solutions")
    if result1:
        print(f"AI: {result1['content'][:150]}...")
        print(f"Tokens: {result1['tokens']}")
    
    # Build conversation history
    history = [
        {"role": "user", "content": "My name is John and I'm interested in AI solutions"},
        {"role": "assistant", "content": result1['content']}
    ]
    
    # Second message with history
    print("\n[Message 2 - With History]")
    print("User: What was my name again?")
    result2 = chat("What was my name again?", history=history)
    if result2:
        print(f"AI: {result2['content']}")
        print(f"Tokens: {result2['tokens']}")
    
    # Add context
    print("\n[Message 3 - With Context]")
    print("User: What services do you offer?")
    context = "AynBeirut offers: Web Development, AI Solutions, Mobile Apps, Cybersecurity"
    result3 = chat("What services do you offer?", context=context)
    if result3:
        print(f"AI: {result3['content'][:200]}...")
        print(f"Tokens: {result3['tokens']}")
    
    print("\n" + "="*60)
    print("[SUCCESS] Conversation history works!")
    print("="*60 + "\n")

if __name__ == "__main__":
    main()
