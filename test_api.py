"""Minimal test API for debugging"""
from fastapi import FastAPI
from src.agent import AIAgent

app = FastAPI(title="Test API")

# Initialize agent
agent = AIAgent()

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "provider": agent.get_current_provider()
    }

if __name__ == "__main__":
    import uvicorn, os
    port = int(os.getenv("PORT", "8000"))
    host = os.getenv("HOST", "0.0.0.0")
    print("Starting test API...")
    print(f"Provider: {agent.get_current_provider()}")
    print(f"Listening on http://{host}:{port}")
    uvicorn.run(app, host=host, port=port)