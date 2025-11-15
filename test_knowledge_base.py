"""Test the AI agent with AynBeirut knowledge base."""
import requests
import json

API_URL = "http://127.0.0.1:8000"
API_KEY = "your-secure-api-key-change-this-in-production"

headers = {
    "X-API-Key": API_KEY,
    "Content-Type": "application/json"
}

def test_knowledge(question: str):
    """Test a question against the knowledge base."""
    print(f"\n{'='*60}")
    print(f"Question: {question}")
    print(f"{'='*60}")
    
    data = {"message": question}
    
    try:
        response = requests.post(
            f"{API_URL}/chat",
            headers=headers,
            json=data,
            timeout=30
        )
        response.raise_for_status()
        result = response.json()
        
        print(f"\nAnswer:\n{result['content']}")
        if 'usage' in result:
            print(f"\nTokens used: {result['usage']['total_tokens']}")
        elif 'tokens' in result:
            print(f"\nTokens used: {result['tokens']}")
        
    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    print("\n AYN BEIRUT Knowledge Base Test\n")
    print("Make sure the server is running: python simple_api.py\n")
    
    # Test questions about AynBeirut services
    test_questions = [
        "What services does AYN BEIRUT offer?",
        "I need a website for my small business. What do you recommend?",
        "How much does an e-commerce website cost in Lebanon?",
        "I'm in Kuwait. How much would a business website cost me?",
        "What AI tools do you have for automating customer service?",
        "Can you tell me about the AI Receptionist?",
        "I want to improve my social media. What can you offer?",
    ]
    
    for question in test_questions:
        test_knowledge(question)
        input("\nPress Enter for next question...")
