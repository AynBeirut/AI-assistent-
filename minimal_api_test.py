"""Minimal test to isolate the FastAPI issue"""
from fastapi import FastAPI
from fastapi.responses import JSONResponse
import uvicorn

app = FastAPI()

@app.get("/test")
async def test():
    return {"status": "works"}

@app.post("/test-post")
async def test_post(data: dict):
    return {"received": data}

if __name__ == "__main__":
    print("Starting minimal test server...")
    uvicorn.run(app, host="127.0.0.1", port=8001)
