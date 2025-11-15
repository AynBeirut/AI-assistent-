"""FastAPI server with secure endpoints."""
from fastapi import FastAPI, HTTPException, Depends, Security, status, Request
from fastapi.security import APIKeyHeader
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
import logging

from ..config import settings
from ..agent import AIAgent
from ..providers import Message
from ..utils.email_templates import build_quote_email

# Configure logging
logging.basicConfig(
    level=getattr(logging, settings.log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="AynBeirut AI Agent API",
    description="Secure AI agent with multi-provider support",
    version="1.0.0"
)

# Rate limiting
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# CORS
allowed_origins = settings.allowed_origins.split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


async def verify_api_key(api_key: str = Security(api_key_header)):
    """Verify API key from request header."""
    if not api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing API key"
        )
    if api_key != settings.api_key:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid API key"
        )
    return api_key


# Initialize AI Agent
try:
    agent = AIAgent()
    logger.info(f"AI Agent initialized successfully with {agent.get_current_provider()}")
except Exception as init_error:
    logger.error(f"Failed to initialize AI Agent: {init_error}", exc_info=True)
    agent = None


# Request/Response models
class ChatRequest(BaseModel):
    """Chat request model."""
    message: str = Field(..., min_length=1, max_length=4000)
    conversation_history: Optional[List[Message]] = None
    context: Optional[str] = None
    temperature: Optional[float] = Field(None, ge=0.0, le=2.0)
    max_tokens: Optional[int] = Field(None, ge=100, le=8000)
    html_email: Optional[bool] = False  # If true, also return HTML-rendered content


class ChatResponseModel(BaseModel):
    """Chat response model."""
    content: str
    model: str
    provider: str
    usage: dict
    content_html: Optional[str] = None


class HealthResponse(BaseModel):
    """Health check response."""
    status: str
    provider: str
    version: str


class ProviderSwitchRequest(BaseModel):
    """Provider switch request."""
    provider: str = Field(..., pattern="^(openai|anthropic|deepseek|custom)$")


# Endpoints
@app.get("/", response_model=dict)
async def root():
    """Root endpoint."""
    return {
        "message": "AynBeirut AI Agent API",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Health check endpoint (no authentication required)."""
    return HealthResponse(
        status="healthy",
        provider=agent.get_current_provider(),
        version="1.0.0"
    )


@app.post("/chat", response_model=ChatResponseModel)
@limiter.limit(f"{settings.rate_limit_requests}/{settings.rate_limit_window}seconds")
async def chat(
    request: ChatRequest,
    http_request: Request,
    api_key: str = Depends(verify_api_key)
):
    """Chat endpoint with AI agent.
    
    Requires X-API-Key header for authentication.
    Rate limited based on settings.
    """
    if agent is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="AI Agent not initialized"
        )
    
    try:
        logger.info(f"Chat request received: {request.message[:50]}...")
        response = await agent.chat(
            user_message=request.message,
            conversation_history=request.conversation_history,
            context=request.context,
            temperature=request.temperature,
            max_tokens=request.max_tokens,
        )
        logger.info(f"Chat response generated: {len(response.content)} chars")
        
        content_html = None
        if request.html_email:
            try:
                logger.info("Generating HTML email...")
                # Minimal heuristic: wrap the LLM response into branded email HTML
                # For structured quotes, prefer a dedicated endpoint with product data
                products = []  # Could be parsed from response in future
                content_html = build_quote_email(
                    products=products,
                    customer_name="Customer",
                    support_email=settings.support_email,
                ).replace("Personalized Quote", "Message from AynBeirut")\
                 .replace("If you'd like to proceed with these items, simply reply to this email or contact our team.", response.content)
                logger.info("HTML email generated successfully")
            except Exception as html_error:
                logger.warning(f"HTML email generation failed: {html_error}")
                content_html = None

        result = ChatResponseModel(
            content=response.content,
            model=response.model,
            provider=agent.get_current_provider(),
            usage=response.usage,
            content_html=content_html,
        )
        logger.info("Returning chat response")
        return result
    except Exception as e:
        logger.error(f"Chat error: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Agent error: {str(e)}"
        )


@app.post("/switch-provider")
async def switch_provider(
    request: ProviderSwitchRequest,
    api_key: str = Depends(verify_api_key)
):
    """Switch AI provider (admin only).
    
    Requires X-API-Key header for authentication.
    """
    try:
        agent.switch_provider(request.provider)
        return {
            "message": f"Switched to {request.provider}",
            "current_provider": agent.get_current_provider()
        }
    except Exception as e:
        logger.error(f"Provider switch error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        app,
        host=settings.api_host,
        port=settings.api_port,
        log_level=settings.log_level.lower()
    )
