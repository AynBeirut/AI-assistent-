"""Simple working API for AynBeirut AI Agent"""
from fastapi import FastAPI, HTTPException, Header, Response
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional, List
from pathlib import Path
import asyncio
from src.agent import AIAgent
from src.config import settings
from src.providers import Message
from src.utils.email_templates import build_quote_email

app = FastAPI(title="AynBeirut AI Agent - Simple API")

# Serve static files
static_path = Path(__file__).parent / "static"
static_path.mkdir(exist_ok=True)
app.mount("/static", StaticFiles(directory=str(static_path)), name="static")

# Serve brand assets (logo, palette)
assets_path = Path(__file__).parent / "assets"
assets_path.mkdir(exist_ok=True)
app.mount("/assets", StaticFiles(directory=str(assets_path)), name="assets")

# Initialize agent
agent = AIAgent()

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    message: str
    conversation_history: Optional[List[ChatMessage]] = None
    context: Optional[str] = None
    html_email: Optional[bool] = False
    lang: Optional[str] = "en"  # 'en' or 'ar'
    location: Optional[str] = None  # e.g., 'Lebanon', 'KSA', 'UAE'
    send_email: Optional[bool] = False
    to_email: Optional[str] = None

class ChatResponse(BaseModel):
    content: str
    model: str
    provider: str
    tokens: int
    content_html: Optional[str] = None
    subject: Optional[str] = None
    preheader: Optional[str] = None
    preview_snippet: Optional[str] = None
    location: Optional[str] = None
    sent: Optional[bool] = None
    send_error: Optional[str] = None

@app.get("/")
def root():
    """Redirect to chat widget"""
    return Response(
        content='<meta http-equiv="refresh" content="0;url=/static/chat-widget.html">',
        media_type="text/html"
    )

@app.get("/chat-widget")
def chat_widget():
    """Serve the client-facing chat widget"""
    return Response(
        content=open("static/chat-widget.html", encoding="utf-8").read(),
        media_type="text/html"
    )

@app.get("/health")
def health():
    return {
        "status": "healthy",
        "provider": agent.get_current_provider()
    }

@app.post("/generate-preview")
async def generate_preview(request: ChatRequest):
    """Internal endpoint for preview page - no auth required (local dev only)"""
    # Convert conversation history if provided
    history = None
    if request.conversation_history:
        history = [
            Message(role=msg.role, content=msg.content)
            for msg in request.conversation_history
        ]
    
    # Merge explicit location into context for agent reasoning
    merged_context = request.context or ""
    if request.location:
        suffix = f"\nCustomer location: {request.location}"
        merged_context = (merged_context + suffix) if merged_context else suffix.strip()

    # Call agent with history and context
    response = await agent.chat(
        user_message=request.message,
        conversation_history=history,
        context=merged_context
    )
    # Derive basic metadata
    raw_text = response.content.strip()
    subject = "AynBeirut – AI & Digital Services Overview"
    if "quote" in raw_text.lower():
        subject = "AynBeirut – Requested Service Details"
    preheader = raw_text.replace("\n", " ")[:140]
    preview_snippet = raw_text.replace("\n", " ")[:90]
    detected_location = request.location or "unspecified"

    # Optional HTML email rendering with language + location injection
    content_html = None
    if request.html_email:
        try:
            products: List[dict] = []  # Future: pass structured quotes
            # Build base template
            base_html = build_quote_email(
                products=products,
                customer_name="Customer",
                support_email=settings.support_email,
            )
            # Replace title and body placeholder
            base_html = base_html.replace(
                "Personalized Quote", "Message from AynBeirut"
            ).replace(
                "If you'd like to proceed with these items, simply reply to this email or contact our team.",
                raw_text,
            )
            # Inject location line after prepared date
            insert_marker = "</header>"
            loc_line = f"<div style='font-size:12px;color:#555;margin:-12px 0 12px 88px;'>Location: {detected_location}</div>"
            if insert_marker in base_html:
                base_html = base_html.replace(insert_marker, loc_line + insert_marker)
            # Language adaptation (basic)
            if request.lang == "ar":
                base_html = base_html.replace("lang='en'", "lang='ar'")
                base_html = base_html.replace("<body", "<body dir='rtl'")
                translations = {
                    "Message from AynBeirut": "رسالة من عين بيروت",
                    "Location": "الموقع",
                    "Support": "الدعم",
                    "Prepared for": "أُعدّ لـ",
                    "Personalized Quote": "عرض مخصص",
                }
                for en, ar in translations.items():
                    base_html = base_html.replace(en, ar)
            content_html = base_html
        except Exception as e:
            content_html = None

    # Optional sending
    sent = None
    send_error = None
    if request.send_email and request.to_email and content_html:
        from src.services.email_service import send_email
        sent, send_error = send_email(
            to_email=request.to_email,
            subject=subject,
            html_content=content_html,
            plain_fallback=preview_snippet,
        )

    return ChatResponse(
        content=raw_text,
        model=response.model,
        provider=agent.get_current_provider(),
        tokens=response.usage.get('total_tokens', 0),
        content_html=content_html,
        subject=subject,
        preheader=preheader,
        preview_snippet=preview_snippet,
        location=detected_location,
        sent=sent,
        send_error=send_error,
    )

@app.get("/preview")
def preview_page():
    """Tiny in-browser preview tool to generate and view HTML emails without Postman."""
    html = """
<!doctype html>
<html lang=\"en\">
<head>
  <meta charset=\"utf-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
  <title>AynBeirut – Email Preview</title>
  <style>
    :root { --bg:#0f172a; --panel:#111827; --muted:#9ca3af; --accent:#A85D2D; --primary:#F5C542; --text:#e5e7eb; }
    html,body{height:100%}
    body{margin:0;background:var(--bg);color:var(--text);font:14px/1.4 system-ui,Segoe UI,Roboto,Arial}
    .wrap{display:grid;grid-template-columns:360px 1fr;gap:16px;min-height:100%}
    .left{background:var(--panel);padding:16px 14px;border-right:1px solid #1f2937}
    h1{margin:6px 0 12px;font-size:18px}
    label{display:block;margin:12px 0 6px;color:var(--muted)}
    input[type=text],input[type=email],input[type=password],textarea,select{
      width:100%;box-sizing:border-box;background:#0b1220;border:1px solid #233046;color:var(--text);
      padding:10px;border-radius:8px;outline:none
    }
    textarea{min-height:120px;resize:vertical}
    .row{display:flex;gap:8px}
    .btn{background:linear-gradient(90deg,var(--accent),#8F4520);border:none;color:white;padding:10px 14px;border-radius:8px;cursor:pointer}
    .btn:disabled{opacity:.6;cursor:progress}
    .muted{color:var(--muted);font-size:12px}
    .right{padding:16px}
    .tools{display:flex;gap:8px;align-items:center;margin-bottom:8px}
    iframe{width:100%;height:80vh;border:1px solid #222;border-radius:10px;background:white}
    code.meta{display:block;white-space:pre-wrap;background:#0b1220;border:1px solid #233046;color:#cbd5e1;padding:10px;border-radius:8px;margin:10px 0}
  </style>
  <script>
  async function generate(ev){
    ev.preventDefault();
    const btn = document.getElementById('genBtn');
    btn.disabled = true; btn.textContent = 'Generating…';
    const message = document.getElementById('message').value.trim();
    const lang = document.getElementById('lang').value;
    const location = document.getElementById('location').value.trim();
    try{
      const res = await fetch('/generate-preview',{
        method:'POST',
        headers:{'Content-Type':'application/json'},
        body: JSON.stringify({ message, html_email: true, lang, location })
      });
      if(!res.ok){ const t = await res.text(); throw new Error('HTTP '+res.status+' '+t) }
      const data = await res.json();
      document.getElementById('subject').textContent = data.subject || '(no subject)';
      document.getElementById('preheader').textContent = data.preheader || '';
      document.getElementById('locOut').textContent = data.location || '';
      document.getElementById('tokens').textContent = (data.tokens||0) + ' tokens';
      const html = data.content_html || '<p>No HTML generated.</p>';
      document.getElementById('htmlRaw').textContent = html;
      const iframe = document.getElementById('viewer');
      iframe.srcdoc = html;
      // store last for copy/download
      window.__lastHtml = html;
      window.__lastSubject = data.subject || 'AynBeirut – Message';
    }catch(err){
      alert('Failed: '+ err.message)
    }finally{
      btn.disabled=false; btn.textContent='Generate Preview';
    }
  }
  function copyHtml(){ if(!window.__lastHtml){return} navigator.clipboard.writeText(window.__lastHtml) }
  function downloadHtml(){ if(!window.__lastHtml){return}
    const blob = new Blob([window.__lastHtml], {type:'text/html'});
    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = (window.__lastSubject||'AynBeirut-Email') + '.html';
    document.body.appendChild(a); a.click(); a.remove();
  }
  </script>
  </head>
  <body>
  <div class=\"wrap\">
    <div class=\"left\">
      <h1>Email Preview</h1>
      <form onsubmit=\"generate(event)\">
        <label>Message</label>
        <textarea id=\"message\" placeholder=\"Describe what to include…\">Please draft a short welcome paragraph about AynBeirut services.</textarea>

        <div class=\"row\">
          <div style=\"flex:1\">
            <label>Language</label>
            <select id=\"lang\">
              <option value=\"en\" selected>English</option>
              <option value=\"ar\">Arabic (RTL)</option>
            </select>
          </div>
          <div style=\"flex:1\">
            <label>Location</label>
            <input id=\"location\" type=\"text\" placeholder=\"Lebanon, UAE, KSA…\" />
          </div>
        </div>

        <div style=\"margin-top:12px\">
          <button id=\"genBtn\" class=\"btn\" type=\"submit\">Generate Preview</button>
        </div>
      </form>

      <div style=\"margin-top:16px\">
        <label>Subject</label>
        <div><strong id=\"subject\">—</strong></div>
        <label style=\"margin-top:10px\">Preheader</label>
        <div class=\"muted\" id=\"preheader\"></div>
        <div class=\"muted\" style=\"margin-top:6px\">Location: <span id=\"locOut\"></span> • <span id=\"tokens\"></span></div>
      </div>
      <div style=\"margin-top:16px\">
        <div class=\"tools\">
          <button class=\"btn\" onclick=\"copyHtml()\">Copy HTML</button>
          <button class=\"btn\" onclick=\"downloadHtml()\">Download .html</button>
        </div>
        <label>HTML (raw)</label>
        <code class=\"meta\" id=\"htmlRaw\"></code>
      </div>
    </div>
    <div class=\"right\">
      <iframe id=\"viewer\" title=\"HTML Preview\"></iframe>
    </div>
  </div>
  </body>
  </html>
    """
    return Response(content=html, media_type="text/html")

@app.post("/chat", response_model=ChatResponse)
async def chat(
    request: ChatRequest,
    x_api_key: Optional[str] = Header(None)
):
    """Chat endpoint with conversation history support"""
    # API key check disabled for demo/prototype - enable in production
    # if x_api_key != settings.api_key:
    #     raise HTTPException(status_code=401, detail="Invalid API key")
    
    # Convert conversation history if provided
    history = None
    if request.conversation_history:
        history = [
            Message(role=msg.role, content=msg.content)
            for msg in request.conversation_history
        ]
    
    # Merge explicit location into context for agent reasoning
    merged_context = request.context or ""
    if request.location:
        suffix = f"\nCustomer location: {request.location}"
        merged_context = (merged_context + suffix) if merged_context else suffix.strip()

    # Call agent with history and context
    response = await agent.chat(
        user_message=request.message,
        conversation_history=history,
        context=merged_context
    )
    # Optional HTML email rendering
    content_html = None
    if request.html_email:
        try:
            # Wrap the response content inside a branded HTML email shell
            products = []  # Reserved for future structured quotes
            content_html = build_quote_email(
                products=products,
                customer_name="Customer",
                support_email=settings.support_email,
            ).replace("Personalized Quote", "Message from AynBeirut") \
             .replace(
                "If you'd like to proceed with these items, simply reply to this email or contact our team.",
                response.content,
            )
        except Exception as e:
            # Fail open: just skip html if template fails
            content_html = None

    return ChatResponse(
        content=response.content,
        model=response.model,
        provider=agent.get_current_provider(),
        tokens=response.usage.get('total_tokens', 0),
        content_html=content_html,
    )

if __name__ == "__main__":
  import uvicorn, os
  port = int(os.getenv("PORT", "8000"))
  host = os.getenv("HOST", "0.0.0.0")
  print("Starting AynBeirut AI Agent API...")
  print(f"Provider: {agent.get_current_provider()}")
  print(f"Listening on http://{host}:{port}")
  uvicorn.run(app, host=host, port=port)
