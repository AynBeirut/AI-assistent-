# AynBeirut AI Agent

Custom AI coding assistant with multi-provider support (OpenAI, Claude, DeepSeek) designed for AynBeirut.com to deliver best-in-class customer assistance with reasonable costs and easy provider switching.

## Features

✨ **Multi-Provider Support**
- OpenAI (GPT-4o-mini, GPT-4, etc.)
- Anthropic Claude (Claude 3.5 Sonnet, etc.)
- DeepSeek (cost-effective alternative)
- Custom providers (Azure OpenAI, local models)

🔒 **Enterprise Security**
- API key authentication
- Rate limiting
- CORS protection
- PII redaction support
- Secure environment variable management

⚡ **Production-Ready**
- FastAPI REST API
- Async/await for performance
- Comprehensive error handling
- Request/response validation
- Health check endpoints

🎯 **Easy Configuration**
- Switch providers with one environment variable
- No code changes required
- Centralized configuration
- Provider-specific settings

## Quick Start

### Windows (PowerShell)

```powershell
# 1. Install
.\install.ps1

# 2. Configure (edit .env and add your API keys)
notepad .env

# 3. Run development server
npm run dev

# 4. Test
Invoke-WebRequest -Uri http://localhost:8000/health
```

### Linux/Mac

```bash
# 1. Install
chmod +x install.sh && ./install.sh

# 2. Configure (edit .env and add your API keys)
nano .env

# 3. Run development server
npm run dev

# 4. Test
curl http://localhost:8000/health
```

## Configuration

Edit `.env` file:

```env
# Choose your provider (openai, anthropic, deepseek, or custom)
AI_PROVIDER=openai

# Add your API key for the chosen provider
OPENAI_API_KEY=sk-your-key-here
# ANTHROPIC_API_KEY=sk-ant-your-key-here
# DEEPSEEK_API_KEY=sk-your-key-here

# Set your secure API key for the server
API_KEY=your-secure-key-change-this

# Optional: Customize model settings
OPENAI_MODEL=gpt-4o-mini
TEMPERATURE=0.7
MAX_TOKENS=2000
```

## API Usage

### Authentication

All requests (except `/health`) require an API key:

```bash
curl -X POST http://localhost:8000/chat \
  -H "X-API-Key: your-secure-key" \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello, can you help me find a product?"}'
```

### Endpoints

- `GET /` - API information
- `GET /health` - Health check (no auth required)
- `POST /chat` - Send chat message
- `POST /switch-provider` - Switch AI provider (admin)

### Example: Chat Request

```json
{
  "message": "What gold bracelets do you recommend for a wedding gift under $200?",
  "context": "Product catalog excerpt...",
  "temperature": 0.7,
  "max_tokens": 1500
}
```

### Example: Chat Response

```json
{
  "content": "Based on our collection, I recommend...",
  "model": "gpt-4o-mini",
  "provider": "openai",
  "usage": {
    "prompt_tokens": 150,
    "completion_tokens": 85,
    "total_tokens": 235
  }
}
```

## Switching Providers

### Option 1: Environment Variable (Restart Required)

Edit `.env`:
```env
AI_PROVIDER=anthropic  # or openai, deepseek, custom
```

Restart the server.

### Option 2: API Call (Runtime Switching)

```bash
curl -X POST http://localhost:8000/switch-provider \
  -H "X-API-Key: your-secure-key" \
  -H "Content-Type: application/json" \
  -d '{"provider": "claude"}'
```

## Provider Comparison

| Provider | Cost | Quality | Speed | Best For |
|----------|------|---------|-------|----------|
| OpenAI GPT-4o-mini | $$ | Excellent | Fast | Production (recommended) |
| Anthropic Claude | $$$ | Excellent | Fast | Complex reasoning |
| DeepSeek | $ | Good | Fast | Cost-sensitive deployments |
| Custom/Local | Infrastructure | Varies | Varies | Full data control |

## Development

### Run Tests

```bash
npm run test
```

### Code Formatting

```bash
npm run format
```

### Linting

```bash
npm run lint
```

## Project Structure

```
.
├── assets/brand/            # Logo, color palette, typography (add your files here)
├── src/
│   ├── agent.py              # Core AI agent logic
│   ├── config.py             # Configuration management
│   ├── providers/            # AI provider implementations
│   │   ├── base.py           # Base provider interface
│   │   ├── openai_provider.py
│   │   ├── anthropic_provider.py
│   │   ├── deepseek_provider.py
│   │   └── factory.py        # Provider factory
│   └── api/
│       └── server.py         # FastAPI server
├── agents/                   # Agent config and prompts
├── docs/                     # Documentation
│   └── branding/             # Branding integration guide
├── data/                     # Data storage (gitignored)
├── .env.example              # Example configuration
├── requirements.txt          # Python dependencies
├── install.ps1              # Windows installer
└── install.sh               # Linux/Mac installer
```

## Security Best Practices

1. **Never commit `.env`** - It's in `.gitignore` by default
2. **Use strong API keys** - Change the default `API_KEY` in production
3. **Enable rate limiting** - Configure `RATE_LIMIT_REQUESTS` appropriately
4. **Restrict CORS** - Set `ALLOWED_ORIGINS` to your domain only
5. **Monitor usage** - Check provider usage dashboards regularly
6. **Rotate keys** - Periodically rotate API keys

## Client Demo Guide

Perfect for showcasing to clients - see `docs/demo-guide.md` for a complete script including:
- 10-15 minute demo flow
- Sample requests and responses
- Common questions & answers
- Integration requirements

## Branding Integration

Place your logo and brand assets in `assets/brand/`:
- `logo-primary.svg` (preferred) and/or `logo-primary.png`
- `palette.json` with your official hex colors
- `typography.md` documenting fonts

Brand colors are auto-loaded by the backend and can be applied to HTML emails.
You can request HTML-wrapped responses by sending `"html_email": true` in the `/chat` request.

Example PowerShell request:

```powershell
$headers = @{"X-API-Key"="your-secure-key";"Content-Type"="application/json"}
$body = '{"message":"Create a short product recommendation email for 2 bracelets.","html_email":true}'
Invoke-RestMethod -Uri "http://localhost:8000/chat" -Method POST -Headers $headers -Body $body
```

## Production Deployment

### Option 1: Docker (Recommended)

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "src.api.server:app", "--host", "0.0.0.0", "--port", "8000"]
```

```bash
docker build -t aynbeirut-agent .
docker run -p 8000:8000 --env-file .env aynbeirut-agent
```

### Option 2: Cloud Platforms

- **Heroku**: `git push heroku main`
- **Railway**: Connect repo and deploy
- **DigitalOcean App Platform**: Import from GitHub
- **AWS/Azure/GCP**: Use container services or serverless

## Support & Customization

For customization, integration, or support:
- Email: support@aynbeirut.com
- Documentation: See `docs/` folder

## License

MIT - See LICENSE file for details

---

**Built for AynBeirut.com** | Version 1.0.0
