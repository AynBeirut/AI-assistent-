# Copilot Instructions — AynBeirut AI Agent

## Project Overview
This is a **multi-provider AI agent** for AynBeirut.com with support for OpenAI, Anthropic Claude, and DeepSeek. It provides a secure REST API for customer assistance, product recommendations, and quote generation.

## Architecture

**Core Components**:
- `src/config.py` — Centralized configuration management (Pydantic settings)
- `src/providers/` — Provider abstraction layer (OpenAI, Anthropic, DeepSeek)
- `src/agent.py` — Core AI agent logic with provider switching
- `src/api/server.py` — FastAPI REST API with auth and rate limiting

**Key Design Patterns**:
- **Factory pattern** (`src/providers/factory.py`) for provider instantiation
- **Strategy pattern** for swappable AI providers (all implement `BaseProvider`)
- **Environment-based configuration** (`.env` file, never committed)

## Quick Start

**Installation** (PowerShell):
```powershell
.\install.ps1
notepad .env  # Add your API keys
npm run dev
```

**Test the API**:
```powershell
Invoke-WebRequest -Uri http://localhost:8000/health
```

## Development Workflows

**Run dev server**:
```powershell
npm run dev  # Uses uvicorn with --reload
```

**Test agent directly** (without API server):
```powershell
python test_agent.py
```

**Format code**:
```powershell
black src/ tests/
ruff check src/ tests/
```

**Debug in VS Code**:
- Use "Python: FastAPI" launch configuration (`.vscode/launch.json`)
- Breakpoints work in `src/agent.py` and `src/api/server.py`

## Configuration

**Provider switching**:
- Edit `.env` → set `AI_PROVIDER=openai` (or `anthropic`, `deepseek`, `custom`)
- Runtime switching via `/switch-provider` API endpoint
- All provider configs in `src/config.py` (keys, models, base URLs)

**Security settings** (`.env`):
- `API_KEY` — Required for all `/chat` and `/switch-provider` requests
- `ALLOWED_ORIGINS` — CORS whitelist
- `RATE_LIMIT_REQUESTS` / `RATE_LIMIT_WINDOW` — Rate limiting

## Project-Specific Conventions

**Adding a new AI provider**:
1. Create `src/providers/new_provider.py` (inherit from `BaseProvider`)
2. Implement `chat()` and `validate_credentials()` methods
3. Register in `src/providers/factory.py` → `_providers` dict
4. Add config to `src/config.py` and `.env.example`

**Error handling**:
- Use Python's `logging` module: `logger = logging.getLogger(__name__)`
- API returns `HTTPException` with proper status codes
- Provider errors are caught and logged in `src/api/server.py`

**Prompts and templates**:
- System prompt defined in `src/agent.py` → `_build_system_prompt()`
- Example prompts in `agents/prompts/*.txt`
- Agent config reference in `agents/templates/agent_config.yaml`

## Integration Points

**External dependencies**:
- **OpenAI SDK** (`openai` package) — Used by OpenAI and DeepSeek providers
- **Anthropic SDK** (`anthropic` package) — Used by Claude provider
- **ChromaDB** (optional) — For RAG/vector search (not yet implemented)

**API Endpoints**:
- `GET /health` — No auth required, returns current provider
- `POST /chat` — Main chat endpoint (requires `X-API-Key` header)
- `POST /switch-provider` — Switch AI provider at runtime

**Environment variables** (see `.env.example` for full list):
- Provider keys: `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `DEEPSEEK_API_KEY`
- Models: `OPENAI_MODEL`, `ANTHROPIC_MODEL`, `DEEPSEEK_MODEL`
- Server: `API_PORT`, `API_HOST`, `API_KEY`

## Testing & Debugging

**Quick test**:
```powershell
python test_agent.py  # Tests agent initialization and basic chat
```

**API testing** (Swagger UI):
- Navigate to `http://localhost:8000/docs`
- Use "Authorize" button to add API key
- Try `/chat` endpoint with sample messages

**Common issues**:
- "Missing API key" → Check `.env` file has correct provider key
- "Provider not supported" → Verify `AI_PROVIDER` matches factory.py options
- Rate limit exceeded → Adjust `RATE_LIMIT_REQUESTS` in `.env`

## Files to Never Change

- `.env` (gitignored, user-specific secrets)
- `data/vectordb/` (gitignored, local vector DB)

## Client Demo

See `docs/demo-guide.md` for complete demo script including:
- Pre-demo setup checklist
- 10-15 minute demo flow with sample requests
- Common client questions & answers
- Integration requirements

## Next Steps for AI Agents

**When adding features**:
- Follow existing provider pattern (see `src/providers/openai_provider.py`)
- Add config to `src/config.py` with Pydantic validation
- Update `.env.example` with new variables
- Document in `README.md` and this file

**Branding integration**:
- Place logo at `assets/brand/logo-primary.png` (PNG) and optionally `logo-primary.svg`
- Run `python scripts/extract_palette.py` to auto-generate `assets/brand/palette.json` from the logo (falls back if missing)
- Manually refine hex values in `palette.json` (primary, primaryDark, accent, neutralLight, neutralDark)
- Update typography guidance in `assets/brand/typography.md`
- System prompt branding comes from `build_branded_system_suffix()` in `src/utils/email_templates.py`
- Request branded HTML output by sending `{ "html_email": true }` in `/chat` body; HTML returned in `content_html`

**When debugging**:
- Check logs (console output) — all providers log token usage
- Use VS Code debugger with "Python: FastAPI" configuration
- Test providers individually with `test_agent.py`

---

**Built for AynBeirut.com** | Multi-provider AI agent with OpenAI, Claude, and DeepSeek support
